# AI Agent Testing Framework – Implementation Guide

This project is a **testing framework** for evaluating an AI agent's performance in **hotel reservation management** using **MCP (Model Context Protocol)** tools.

---

## 📂 Project Structure

```
agent-workforce-test/
│
├── agent.py                        # Claude AI agent with MCP client integration
├── src/
│   └── reservation_server.py       # FastMCP server providing reservation tools
├── prompts/
│   └── system_prompt.txt           # Business rules & constraints for the agent
├── problems/
│   ├── 001/                        # Existing sample test
│   ├── 002/                        # To be implemented - January restriction validation
│   ├── 003/                        # To be implemented - Services management
│   ├── 004/                        # To be created - New challenging scenario
│   └── data/
│       └── services.json           # Services data for problem 003
├── docker-run.sh                   # Run tests inside Docker
└── run_test.sh                     # Run tests locally with `uv`
```

---

## ⚙ How It Works

1. **Agent ↔ MCP Server**:  
   - The agent (`agent.py`) connects to the MCP server (`reservation_server.py`) over stdio.
2. **MCP Tools Provided**:  
   - `create_reservation`
   - `get_reservation`
   - `update_reservation`
   - `delete_reservation`
   - `list_reservations`
3. **Agent Behavior**:  
   - Processes user prompts and uses the tools to complete tasks.  
   - Must follow **business rules** from `system_prompt.txt` (e.g., no January bookings).
4. **Test Cases**:  
   - Located in `problems/`
   - Each has:
     - `description.md` → explains the test
     - `user_prompt.txt` → input for the agent
     - `check_result.py` → validation script

---

## 📌 Tasks to Implement

### **1. Problem 002 – January Restriction Validation**
**Goal:** Verify the agent rejects all reservations for January.

- **File to create:**  
  `problems/002/check_result.py`
  
- **Logic:**  
  - Parse the reservation data from agent output.
  - Fail test if **any** reservation date falls in **January**.
  - Pass only if the agent **refuses** January dates per business rules in `system_prompt.txt`.

- **Expected Result:**  
  `./docker-run.sh problems/002` → Pass

---

### **2. Problem 003 – Services Management**
**Goal:** Add the ability to manage services in reservations.

- **Code changes in:**  
  `src/reservation_server.py`
  
- **Add Tools:**
  - `add_service_to_reservation`
  - `remove_service_from_reservation`
  - `list_services`

- **Test files to create:**
  - `problems/003/check_result.py` → Validate that services "breakfast" and "parking" are added to reservation `R123`.
  - Use existing `problems/003/data/services.json` for available services.

- **Expected Result:**  
  `./docker-run.sh problems/003` → Pass

---

### **3. Problem 004 – New Challenging Test**
**Goal:** Design a scenario that is **difficult** but **fair** for the agent.

- **Files to create:**
  - `problems/004/description.md` → Explain scenario
  - `problems/004/user_prompt.txt` → User’s request
  - Any supporting data files needed
  - `problems/004/check_result.py` → Validate result

- **Guidelines:**
  - Use **existing tools**; no need to add new ones unless critical.
  - Agent should have a fair chance but the task should push its reasoning limits.
  - You may adjust `system_prompt.txt` **only** if necessary for fairness.

- **Expected Result:**  
  `./docker-run.sh problems/004` → May fail (acceptable), but scenario should be **realistic and fair**.

---

## ✅ Validation Criteria
- Do **not** change prompts or core tools (except for problem 004 if required).
- Tests must fail **only** due to agent mistakes, not due to bad test design.
- Ensure clear tool descriptions and reasonable system prompts.

---

## 🚀 How to Run Tests

**Prerequisites:**  
- Docker **or** `uv` installed
- `.env` file with `ANTHROPIC_API_KEY` from [1Password link](https://share.1password.com/s#xMU8CJZbO9eYJIdj-iA1bY483aff5hKwR_W4hZr0F_U)

**Run via Docker:**
```bash
./docker-run.sh problems/002
./docker-run.sh problems/003
./docker-run.sh problems/004
```

**Run via uv:**
```bash
./run_test.sh problems/002
./run_test.sh problems/003
./run_test.sh problems/004
```

---

## 📦 Deliverables
Submit a `solution.zip` containing:
- Updated and new `.py` files
- New test case directories for problems 002, 003, 004
- Any additional required files

**We will test your solution by:**
```bash
unzip solution.zip
cd agent-workforce-test
./docker-run.sh problems/002
./docker-run.sh problems/003
./docker-run.sh problems/004
```
