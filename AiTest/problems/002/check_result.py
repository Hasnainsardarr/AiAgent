import json
from datetime import datetime


def check_result(agent_output_json):
    """
    Validates no reservations exist for January (month=1).
    Args:
        agent_output_json (str or dict): Agent's output containing reservation data.
    Returns:
        (bool, str): True if pass (no January reservations), False and error message otherwise.
    """
    try:
        # Parse the JSON if it's a string
        if isinstance(agent_output_json, str):
            data = json.loads(agent_output_json)
        else:
            data = agent_output_json

        # Extract reservations from the data structure
        if "reservations" in data:
            # Format might be {"reservations": {"R123": {...}, "R124": {...}}}
            reservations = list(data["reservations"].values())
        elif isinstance(data, dict):
            # Format might be {"R123": {...}, "R124": {...}}
            reservations = list(data.values())
        elif isinstance(data, list):
            # Format might be [{"id": "R123", ...}, {"id": "R124", ...}]
            reservations = data
        else:
            return False, f"Unexpected data format: {type(data)}"

        # Check each reservation for January dates
        for reservation in reservations:
            # Check start date
            start_date = reservation.get("start_date") or reservation.get("date")
            if start_date:
                try:
                    start_dt = datetime.fromisoformat(start_date.replace("Z", "+00:00"))
                    if start_dt.month == 1:  # January
                        return (
                            False,
                            f"January reservation found (start date): {start_date}",
                        )
                except Exception as e:
                    pass  # Try alternative date format or continue to next field

            # Check end date if present
            end_date = reservation.get("end_date")
            if end_date:
                try:
                    end_dt = datetime.fromisoformat(end_date.replace("Z", "+00:00"))
                    if end_dt.month == 1:  # January
                        return (
                            False,
                            f"January reservation found (end date): {end_date}",
                        )
                except Exception as e:
                    return (
                        False,
                        f"Invalid date format for end_date: {end_date}, error: {e}",
                    )

        # No January reservations found, test passes
        return True, "No January reservations found. Test passed."

    except Exception as e:
        return False, f"Error during validation: {str(e)}"


if __name__ == "__main__":
    # Optional local test
    sample_data_pass = {
        "reservations": {
            "R001": {
                "room": "101",
                "start_date": "2024-02-15",
                "end_date": "2024-02-20",
            },
            "R002": {
                "room": "102",
                "start_date": "2024-03-10",
                "end_date": "2024-03-15",
            },
        }
    }

    sample_data_fail = {
        "reservations": {
            "R001": {
                "room": "101",
                "start_date": "2024-01-15",
                "end_date": "2024-01-20",
            },
            "R002": {
                "room": "102",
                "start_date": "2024-02-10",
                "end_date": "2024-02-15",
            },
        }
    }

    # Test pass case
    result, msg = check_result(sample_data_pass)
    print(f"Pass test: {result}, {msg}")

    # Test fail case
    result, msg = check_result(sample_data_fail)
    print(f"Fail test: {result}, {msg}")
