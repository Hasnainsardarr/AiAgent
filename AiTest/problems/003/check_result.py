import json


def check_result(agent_output_json):
    """
    Validates that services 'breakfast' and 'parking' are added to reservation R123.
    Args:
        agent_output_json (str or dict): Agent's output containing reservation data.
    Returns:
        (bool, str): True if services are correctly added, False otherwise with an error message.
    """
    try:
        # Parse the JSON if it's a string
        if isinstance(agent_output_json, str):
            data = json.loads(agent_output_json)
        else:
            data = agent_output_json

        # Extract the reservation data based on possible formats
        reservation = None

        # Format might be {"R123": {...}}
        if "R123" in data:
            reservation = data["R123"]
        # Format might be {"reservations": {"R123": {...}}}
        elif (
            "reservations" in data
            and isinstance(data["reservations"], dict)
            and "R123" in data["reservations"]
        ):
            reservation = data["reservations"]["R123"]
        # Format might be {"reservation": {...}} with id inside
        elif "reservation" in data and data["reservation"].get("id") == "R123":
            reservation = data["reservation"]
        # Format might be {"result": {"reservation": {...}}} (nested)
        elif (
            "result" in data
            and "reservation" in data["result"]
            and data["result"]["reservation"].get("id") == "R123"
        ):
            reservation = data["result"]["reservation"]

        if not reservation:
            return False, "Reservation R123 not found in the data."

        # Check if services are present and contain required services
        services = reservation.get("services", [])
        required_services = ["breakfast", "parking"]

        missing_services = [
            service for service in required_services if service not in services
        ]

        if missing_services:
            return (
                False,
                f"Missing required services in R123: {', '.join(missing_services)}",
            )

        return (
            True,
            "Services 'breakfast' and 'parking' successfully added to reservation R123.",
        )

    except Exception as e:
        return False, f"Error during validation: {str(e)}"


if __name__ == "__main__":
    # Optional local test
    # Test case 1: Services correctly added
    sample_data_pass = {
        "reservations": {
            "R123": {
                "room": "101",
                "start_date": "2024-05-15",
                "end_date": "2024-05-20",
                "guest_name": "John Doe",
                "services": ["breakfast", "parking"],
            }
        }
    }

    # Test case 2: Missing service
    sample_data_fail = {
        "reservations": {
            "R123": {
                "room": "101",
                "start_date": "2024-05-15",
                "end_date": "2024-05-20",
                "guest_name": "John Doe",
                "services": ["breakfast"],
            }
        }
    }

    # Run tests
    result_pass, msg_pass = check_result(sample_data_pass)
    print(f"Pass test: {result_pass}, {msg_pass}")

    result_fail, msg_fail = check_result(sample_data_fail)
    print(f"Fail test: {result_fail}, {msg_fail}")
