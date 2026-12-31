"""
Robot Fleet Management System - core logic.

This file contains only the OOP classes. The console app (main.py),
the Tkinter app (tkinter_app.py) and the Streamlit app
(streamlit_app.py) all import these classes, so the rules of the
system are written once and reused everywhere.

Classes:
    Robot          - a general robot (parent class)
    DeliveryRobot  - a Robot that carries packages (child class)
    Fleet          - a collection of robots; saves/loads JSON data
"""

import json


class Robot:
    """A general robot with a battery and at most one current task."""

    # A robot needs at least this much battery to start a task.
    MIN_BATTERY_FOR_TASK = 20
    # Every task uses this much battery.
    BATTERY_PER_TASK = 15

    def __init__(self, robot_id, name, battery=100):
        self.robot_id = robot_id
        self.name = name
        # Battery is always kept between 0 and 100.
        self.battery = max(0, min(100, battery))
        self.status = "Idle"          # Idle, Busy or Charging
        self.current_task = None

    def get_role(self):
        """What kind of robot this is. DeliveryRobot overrides this."""
        return "General Robot"

    def needs_charging(self):
        return self.battery < 30

    def assign_task(self, task):
        """Give the robot a task. Returns a message for the user."""
        if self.status == "Busy":
            return "Robot is already busy."
        if self.battery < self.MIN_BATTERY_FOR_TASK:
            return "Battery too low. Please recharge the robot first."
        self.current_task = task
        self.status = "Busy"
        self.battery -= self.BATTERY_PER_TASK
        return "Task assigned successfully."

    def complete_task(self):
        """Mark the current task as finished."""
        if self.status != "Busy":
            return "Robot has no task to complete."
        self.current_task = None
        self.status = "Idle"
        return "Task completed successfully."

    def recharge(self, amount=50):
        """Add battery, never going above 100."""
        if self.status == "Busy":
            return "Robot is busy. Complete the task before recharging."
        self.battery = min(100, self.battery + amount)
        self.status = "Idle" if self.battery == 100 else "Charging"
        return "Robot recharged successfully."

    def __str__(self):
        task = self.current_task if self.current_task else "No task"
        return (f"{self.robot_id} | {self.name} | {self.get_role()} | "
                f"Battery: {self.battery}% | {self.status} | {task}")

    def to_dict(self):
        """Convert the robot to a dictionary so it can be saved as JSON."""
        return {
            "type": "Robot",
            "robot_id": self.robot_id,
            "name": self.name,
            "battery": self.battery,
            "status": self.status,
            "current_task": self.current_task,
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a robot from a dictionary loaded from JSON."""
        robot = cls(data["robot_id"], data["name"], data["battery"])
        robot.status = data["status"]
        robot.current_task = data["current_task"]
        return robot


class DeliveryRobot(Robot):
    """A robot that delivers packages up to a maximum weight.

    It inherits battery, status and task handling from Robot and
    adds a carrying capacity - this is inheritance. It also
    overrides get_role() and complete_task() - this is polymorphism.
    """

    def __init__(self, robot_id, name, battery=100, capacity_kg=10):
        super().__init__(robot_id, name, battery)
        self.capacity_kg = capacity_kg
        self.deliveries_completed = 0

    def get_role(self):
        return "Delivery Robot"

    def assign_delivery(self, destination, weight_kg):
        """Assign a delivery, checking the package is not too heavy."""
        if weight_kg > self.capacity_kg:
            return "Package is too heavy for this robot."
        # Reuse the parent class logic for battery/status checks.
        return self.assign_task(f"Deliver {weight_kg} kg package to {destination}")

    def complete_task(self):
        message = super().complete_task()
        if message == "Task completed successfully.":
            self.deliveries_completed += 1
        return message

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "DeliveryRobot"
        data["capacity_kg"] = self.capacity_kg
        data["deliveries_completed"] = self.deliveries_completed
        return data

    @classmethod
    def from_dict(cls, data):
        robot = cls(data["robot_id"], data["name"], data["battery"],
                    data["capacity_kg"])
        robot.status = data["status"]
        robot.current_task = data["current_task"]
        robot.deliveries_completed = data["deliveries_completed"]
        return robot


class Fleet:
    """A fleet of robots, stored in a dictionary keyed by robot ID."""

    def __init__(self, name="Robot Fleet"):
        self.name = name
        self.robots = {}

    def add_robot(self, robot):
        if robot.robot_id in self.robots:
            return "Robot ID already exists."
        self.robots[robot.robot_id] = robot
        return "Robot added successfully."

    def find_robot(self, robot_id):
        return self.robots.get(robot_id)

    def assign_task(self, robot_id, task):
        robot = self.find_robot(robot_id)
        if robot is None:
            return "Robot not found."
        return robot.assign_task(task)

    def assign_delivery(self, robot_id, destination, weight_kg):
        robot = self.find_robot(robot_id)
        if robot is None:
            return "Robot not found."
        if not isinstance(robot, DeliveryRobot):
            return "Only a delivery robot can take a delivery."
        return robot.assign_delivery(destination, weight_kg)

    def complete_task(self, robot_id):
        robot = self.find_robot(robot_id)
        if robot is None:
            return "Robot not found."
        return robot.complete_task()

    def recharge_robot(self, robot_id, amount=50):
        robot = self.find_robot(robot_id)
        if robot is None:
            return "Robot not found."
        return robot.recharge(amount)

    def show_status(self):
        """Return one status line per robot (used by all three apps)."""
        if not self.robots:
            return ["No robots in the fleet yet."]
        return [str(robot) for robot in self.robots.values()]

    def summary(self):
        """Small counts used for the dashboard cards."""
        robots = list(self.robots.values())
        return {
            "total": len(robots),
            "idle": sum(1 for r in robots if r.status == "Idle"),
            "busy": sum(1 for r in robots if r.status == "Busy"),
            "charging": sum(1 for r in robots if r.status == "Charging"),
            "low_battery": sum(1 for r in robots if r.needs_charging()),
            "deliveries": sum(
                r.deliveries_completed for r in robots
                if isinstance(r, DeliveryRobot)
            ),
        }

    def save_to_file(self, filename="fleet_data.json"):
        data = {
            "name": self.name,
            "robots": [robot.to_dict() for robot in self.robots.values()],
        }
        with open(filename, "w") as file:
            json.dump(data, file, indent=2)

    @classmethod
    def load_from_file(cls, filename="fleet_data.json"):
        """Load a fleet from JSON. Returns an empty fleet if no file exists."""
        try:
            with open(filename) as file:
                data = json.load(file)
        except FileNotFoundError:
            return cls()
        fleet = cls(data["name"])
        for robot_data in data["robots"]:
            if robot_data["type"] == "DeliveryRobot":
                robot = DeliveryRobot.from_dict(robot_data)
            else:
                robot = Robot.from_dict(robot_data)
            fleet.robots[robot.robot_id] = robot
        return fleet
