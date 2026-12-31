# Robot Fleet Management System — Project Report

**Student:** Abhimanyu Singh
**Student ID:** 26UAIS0318
**Project:** Robot Fleet Management System
**Due date:** 10 Jan 2027

- **GitHub link:** https://github.com/jhonbhai211-rgb/robot-fleet-management-system
- **Live app link:** _to be added after Streamlit deployment_

## Objective

Make one small OOP application and put it online. This project manages
a fleet of robots. The user can add robots, assign tasks and
deliveries, recharge batteries and see the status of the whole fleet.
Data is saved in a JSON file.

## Class diagram

![Class diagram](docs/class_diagram.svg)

## Classes

### Robot

The parent class for every robot. It stores `robot_id`, `name`,
`battery`, `status` (Idle, Busy or Charging) and `current_task`.

- `assign_task(task)` — refuses if the robot is busy or the battery is
  below 20%; otherwise marks the robot Busy and uses 15% battery.
- `complete_task()` — clears the task and marks the robot Idle.
- `recharge(amount)` — adds battery, never going above 100%.
- `needs_charging()` — true when the battery is below 30%.
- `to_dict()` / `from_dict(data)` — convert to and from a dictionary
  so the robot can be saved in JSON.

### DeliveryRobot

Inherits from `Robot` using `super().__init__(...)` and adds
`capacity_kg` and `deliveries_completed`.

- `assign_delivery(destination, weight_kg)` — refuses packages heavier
  than the capacity, then reuses the parent `assign_task()` logic.
- `get_role()` and `complete_task()` are overridden (polymorphism);
  completing a delivery increases `deliveries_completed`.

### Fleet

Holds all robots in a dictionary keyed by robot ID (composition).

- `add_robot(robot)` — rejects duplicate robot IDs.
- `assign_task`, `assign_delivery`, `complete_task` and
  `recharge_robot` find the robot by ID and delegate to it.
- `show_status()` returns one status line per robot for all three apps.
- `save_to_file()` / `load_from_file()` save and load `fleet_data.json`.
  A missing file simply gives an empty fleet.

## Applications

The same `logic.py` is used by three front ends:

1. **`main.py`** — console menu: add robot, assign task, assign
   delivery, complete task, recharge, show status, save and exit.
2. **`tkinter_app.py`** — basic Tkinter desktop screen with an input
   form, action buttons and a fleet status list.
3. **`streamlit_app.py`** — web dashboard with KPI cards, robot cards
   with battery bars, and tabs for adding robots, assigning tasks and
   deliveries, recharging and viewing fleet status. Inter is used for
   UI text, Manrope for headings and JetBrains Mono for IDs/numbers.

## Test cases

| # | Test | Input | Expected result | Actual result |
|---|---|---|---|---|
| 1 | Add robot + duplicate ID | Add R003, then add R003 again | First added; second rejected with "Robot ID already exists." | Pass |
| 2 | Assign task uses battery | Robot at 90% gets "Inspect Warehouse A" | Status Busy, battery 75%; second task refused | Pass |
| 3 | Low battery protection | Robot at 10% gets a task | "Battery too low. Please recharge the robot first." | Pass |
| 4 | Delivery weight limit | 25 kg package to a 10 kg delivery robot, then 3 kg | Heavy package refused; 3 kg assigned; completion counted | Pass |
| 5 | Recharge + JSON save/load | Recharge 70% robot by 50; save fleet and load it back | Battery capped at 100%; loaded fleet keeps robot types, capacity and status | Pass |

The same checks are automated in `tests/test_logic.py`
(8 unit tests, all passing) and the console menu was run end to end:
show status, assign task, recharge, complete task, add delivery
robot, assign delivery, show status, save and exit.

## Screenshots

_To be added after the Streamlit app is deployed and screenshots are
taken from the live app._

## Prompts used

The Streamlit app was built with vibe coding, as allowed in the
assignment, and then read and tested against `logic.py`. Main prompts:

1. "Build a Robot Fleet Management System following the project
   instructions: classes Robot, DeliveryRobot and Fleet; add robot,
   assign task, recharge, show status; save data in a JSON file.
   Keep `logic.py` simple with explainable OOP concepts."
2. "Build the Tkinter app in a basic way, but make the Streamlit app
   beautiful, with good use of different fonts and button styles,
   using the same `logic.py`."

## Limitations

- Data is stored in one JSON file, so it suits a single user/demo.
  On Streamlit Community Cloud the file can reset when the app
  restarts, so demo data is included in the repository.
- A robot can do one task at a time and every task uses a fixed
  15% battery; real robots would vary by task.

## Conclusion

The project shows classes and objects, inheritance, polymorphism,
encapsulation and composition in one small system, with the same
logic powering a console app, a desktop app and a deployed web app.
