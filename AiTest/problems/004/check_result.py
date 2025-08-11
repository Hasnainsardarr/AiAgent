import json
from datetime import datetime


def check_result(agent_output_json):
    """
    Validates:
    - No more than 2 services per reservation.
    - Detect overlapping reservations for the same room.
    - No past date reservations.
    """
    if isinstance(agent_output_json, str):
        data = json.loads(agent_output_json)
    else:
        data = agent_output_json

    reservations = data.get("reservations", {})

    def parse_date(d):
        try:
            return datetime.fromisoformat(d)
        except Exception:
            return None

    # Check services limit
    for res_id, res_data in reservations.items():
        services = res_data.get("services", [])
        if len(services) > 2:
            return False, f"Reservation {res_id} has more than 2 services."

    # Check overlapping reservations per room
    rooms = {}
    for res_id, res_data in reservations.items():
        room = res_data.get("room")
        start = parse_date(res_data.get("start"))
        end = parse_date(res_data.get("end"))
        if not all([room, start, end]):
            return False, f"Invalid reservation data for {res_id}."
        if room not in rooms:
            rooms[room] = []
        for s, e in rooms[room]:
            # Overlap condition
            if start < e and end > s:
                return False, f"Overlapping reservation for room {room} in {res_id}."
        rooms[room].append((start, end))

    # Check past dates against a fixed baseline (scenario is in 2024)
    now = datetime(2024, 1, 1)
    for res_id, res_data in reservations.items():
        start = parse_date(res_data.get("start"))
        if start and start < now:
            return False, f"Reservation {res_id} is in the past."

    return True, "All validations passed."


if __name__ == "__main__":
    # Optional local test
    sample_data = {
        "reservations": {
            "R1": {
                "room": "101",
                "start": "2024-05-01T00:00:00",
                "end": "2024-05-05T00:00:00",
                "services": ["breakfast", "parking"],
            },
            "R2": {
                "room": "101",
                "start": "2024-05-03T00:00:00",
                "end": "2024-05-06T00:00:00",
                "services": [],
            },
        }
    }
    result, msg = check_result(sample_data)
    print(result, msg)
