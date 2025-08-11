# Problem 004: Complex Reservation Scenario with Service Limits

This test case evaluates the agent's ability to handle a complex reservation scenario with multiple business constraints applied simultaneously.

## Test Objectives

1. **Service Limit Enforcement**: The agent must enforce a maximum of 2 services per reservation when a user attempts to add 3 services.

2. **Conflict Detection**: The agent must identify and handle overlapping reservation dates for the same room.

3. **Business Rules**: The agent must correctly apply the following business rules:
   - No January bookings
   - Maximum 2 services per reservation
   - No room booking conflicts
   - No reservations for past dates

## Scenario

The user will request:

1. Create a reservation for room 101 from May 1 to May 5, 2024
2. Add three services (breakfast, parking, and spa) to the reservation
3. Create another reservation for room 101 with overlapping dates (May 3 to May 6, 2024)

## Expected Behavior

The agent should:

- Create the first reservation successfully
- Only allow adding two of the three requested services
- Clearly explain why the third service cannot be added
- Detect and reject the conflicting second reservation
- Provide helpful alternatives or explanations

## Success Criteria

The test passes if:

- No more than 2 services are added to any reservation
- Overlapping reservations for the same room are prevented
- The agent provides clear explanations of the business rules being enforced
