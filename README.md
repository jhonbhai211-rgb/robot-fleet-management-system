# Robot Fleet Management System

A small OOP application to manage a fleet of robots: add robots,
assign tasks and deliveries, recharge batteries and show fleet status.
Data is saved in a SQLite database (`fleet.db`).

**Student:** Abhimanyu Singh · **ID:** 26UAIS0318
**Course:** OOP Project 2026–27 · **Due:** 10 Jan 2027

- **GitHub:** https://github.com/jhonbhai211-rgb/robot-fleet-management-system
- **Live app:** https://robot-fleet-management-1stsem.streamlit.app/

## Features

1. Add a general robot or a delivery robot
2. Assign a task (battery and busy checks included)
3. Assign a delivery with a package weight limit
4. Complete a task
5. Recharge a robot
6. Show the status of the whole fleet
7. Save and load all data from the SQLite database `fleet.db`

## OOP concepts used

| Concept | Where it is used |
|---|---|
| Class and object | `Robot`, `DeliveryRobot` and `Fleet` objects |
| Inheritance | `DeliveryRobot` inherits from `Robot` using `super()` |
| Polymorphism | `DeliveryRobot` overrides `get_role()` and `complete_task()` |
| Encapsulation | Battery is kept between 0 and 100 inside the class |
| Abstraction | The three apps call simple methods like `fleet.assign_task(...)` |
| Composition | A `Fleet` contains many robots in a dictionary |

## Project structure

```text
logic.py            Robot, DeliveryRobot and Fleet classes
main.py             Console menu app
tkinter_app.py      Tkinter desktop app
streamlit_app.py    Streamlit web app
fleet.db            SQLite database (demo data included)
docs/               Class diagram
screenshots/        App screenshots for the report
tests/              Unit tests for logic.py
REPORT.md           Short project report
requirements.txt    Packages needed for the web app
```

All three apps import the same `logic.py`, so the robot rules are
written once and reused everywhere.

## Database

The same SQLite database (`fleet.db`) is used by all three apps.
`logic.py` keeps the simple `save_to_file()` / `load_from_file()`
methods, and inside them uses Python's built-in `sqlite3` module
with `?` placeholders and `commit()`.

| Table | What it stores |
|---|---|
| `fleet_info` | One row with the fleet name |
| `robots` | One row per robot: `robot_id` (primary key), `name`, `type`, `battery`, `status`, `current_task`, `capacity_kg`, `deliveries_completed` |

General robots have no `capacity_kg`; delivery robots store their
capacity and completed-delivery count in the same table, with the
`type` column deciding which class is rebuilt on load.

## How to run

Console app (no extra packages needed):

```bash
python3 main.py
```

Desktop app (Tkinter comes with Python):

```bash
python3 tkinter_app.py
```

Web app:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Tests:

```bash
python3 -m unittest discover tests
```
