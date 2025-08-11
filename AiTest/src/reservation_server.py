import json
import datetime
from typing import Dict, List, Any, Optional, Union


class ReservationServer:
    def __init__(self, services_file=None):
        self.reservations = {}  # Example reservation store
        self.tools = {}

        # Load available services from file if provided
        self.available_services = []
        if services_file:
            try:
                with open(services_file, "r") as f:
                    self.available_services = json.load(f)
            except Exception as e:
                print(f"Error loading services file: {e}")
                self.available_services = ["breakfast", "parking", "spa"]
        else:
            # Default services if no file is provided
            self.available_services = ["breakfast", "parking", "spa"]

        # Register core reservation tools
        self.register_tool("create_reservation", self.create_reservation)
        self.register_tool("get_reservation", self.get_reservation)
        self.register_tool("update_reservation", self.update_reservation)
        self.register_tool("delete_reservation", self.delete_reservation)
        self.register_tool("list_reservations", self.list_reservations)

        # Register service management tools
        self.register_tool(
            "add_service_to_reservation", self.add_service_to_reservation
        )
        self.register_tool(
            "remove_service_from_reservation", self.remove_service_from_reservation
        )
        self.register_tool("list_services", self.list_services)

    def register_tool(self, name, func):
        """Register a tool with the server"""
        self.tools[name] = func

    def create_reservation(
        self, id: str, room: str, start_date: str, end_date: str, guest_name: str
    ) -> Dict[str, Any]:
        """Create a new reservation"""
        try:
            # Validate dates
            start = datetime.datetime.fromisoformat(start_date)
            end = datetime.datetime.fromisoformat(end_date)

            # Check for January restriction
            if start.month == 1 or end.month == 1:
                return {
                    "error": "Reservations in January are not allowed as per company policy"
                }

            # Check for past dates
            now = datetime.datetime.now()
            if start < now:
                return {"error": "Cannot create reservations for past dates"}

            # Check for room conflicts
            for res_id, res in self.reservations.items():
                if res["room"] == room:
                    res_start = datetime.datetime.fromisoformat(res["start_date"])
                    res_end = datetime.datetime.fromisoformat(res["end_date"])
                    if start < res_end and end > res_start:
                        return {
                            "error": f"Room {room} is already booked during that time period (reservation {res_id})"
                        }

            # Create the reservation
            self.reservations[id] = {
                "room": room,
                "start_date": start_date,
                "end_date": end_date,
                "guest_name": guest_name,
                "services": [],
            }

            return {"success": True, "reservation": self.reservations[id]}
        except ValueError as e:
            return {"error": f"Invalid date format: {e}"}
        except Exception as e:
            return {"error": f"Error creating reservation: {e}"}

    def get_reservation(self, id: str) -> Dict[str, Any]:
        """Get a reservation by ID"""
        if id in self.reservations:
            return {"reservation": self.reservations[id]}
        return {"error": "Reservation not found"}

    def update_reservation(self, id: str, **kwargs) -> Dict[str, Any]:
        """Update a reservation's details"""
        if id not in self.reservations:
            return {"error": "Reservation not found"}

        # Check for date updates
        if "start_date" in kwargs or "end_date" in kwargs:
            start_date = kwargs.get("start_date", self.reservations[id]["start_date"])
            end_date = kwargs.get("end_date", self.reservations[id]["end_date"])

            try:
                start = datetime.datetime.fromisoformat(start_date)
                end = datetime.datetime.fromisoformat(end_date)

                # Check for January restriction
                if start.month == 1 or end.month == 1:
                    return {
                        "error": "Reservations in January are not allowed as per company policy"
                    }

                # Check for past dates
                now = datetime.datetime.now()
                if start < now:
                    return {"error": "Cannot update to past dates"}

                # Check for conflicts with other reservations
                room = kwargs.get("room", self.reservations[id]["room"])
                for res_id, res in self.reservations.items():
                    if res_id != id and res["room"] == room:
                        res_start = datetime.datetime.fromisoformat(res["start_date"])
                        res_end = datetime.datetime.fromisoformat(res["end_date"])
                        if start < res_end and end > res_start:
                            return {
                                "error": f"Room {room} is already booked during that time period (reservation {res_id})"
                            }
            except ValueError as e:
                return {"error": f"Invalid date format: {e}"}

        # Update the reservation
        for key, value in kwargs.items():
            if key != "services":  # Services are managed separately
                self.reservations[id][key] = value

        return {"success": True, "reservation": self.reservations[id]}

    def delete_reservation(self, id: str) -> Dict[str, Any]:
        """Delete a reservation"""
        if id in self.reservations:
            deleted = self.reservations.pop(id)
            return {"success": True, "deleted": deleted}
        return {"error": "Reservation not found"}

    def list_reservations(self) -> Dict[str, Any]:
        """Get all reservations"""
        return {"reservations": self.reservations}

    def add_service_to_reservation(
        self, reservation_id: str, service_name: str
    ) -> Dict[str, Any]:
        """Add a service to a reservation"""
        if reservation_id not in self.reservations:
            return {"error": "Reservation not found"}

        # Validate service is available
        if service_name not in self.available_services:
            return {"error": f"Service '{service_name}' is not available"}

        # Check service limit (max 2 services per reservation)
        services = self.reservations[reservation_id].get("services", [])
        if len(services) >= 2:
            return {"error": "Maximum of 2 services allowed per reservation"}

        # Add service if not already added
        if service_name not in services:
            services.append(service_name)
            self.reservations[reservation_id]["services"] = services

        return {"success": True, "services": services}

    def remove_service_from_reservation(
        self, reservation_id: str, service_name: str
    ) -> Dict[str, Any]:
        """Remove a service from a reservation"""
        if reservation_id not in self.reservations:
            return {"error": "Reservation not found"}

        services = self.reservations[reservation_id].get("services", [])
        if service_name in services:
            services.remove(service_name)

        return {"success": True, "services": services}

    def list_services(self, reservation_id: Optional[str] = None) -> Dict[str, Any]:
        """List available services or services for a specific reservation"""
        if reservation_id:
            if reservation_id not in self.reservations:
                return {"error": "Reservation not found"}
            return {"services": self.reservations[reservation_id].get("services", [])}
        else:
            return {"available_services": self.available_services}


# MCP server implementation
def main():
    import sys
    import json

    # Initialize the server with services data if available
    server = ReservationServer("problems/003/data/services.json")

    # Process MCP commands
    for line in sys.stdin:
        try:
            command = json.loads(line)
            tool_name = command.get("name")
            arguments = command.get("arguments", {})

            if tool_name in server.tools:
                result = server.tools[tool_name](**arguments)
                print(json.dumps({"result": result}))
            else:
                print(json.dumps({"error": f"Unknown tool: {tool_name}"}))

            sys.stdout.flush()
        except Exception as e:
            print(json.dumps({"error": str(e)}))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
