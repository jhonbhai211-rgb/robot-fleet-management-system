"""Tests for logic.py. Run with: python3 -m unittest discover tests"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from logic import Robot, DeliveryRobot, Fleet


class TestRobotFleet(unittest.TestCase):
    def setUp(self):
        self.fleet = Fleet()
        self.fleet.add_robot(Robot("R001", "Atlas", 90))
        self.fleet.add_robot(DeliveryRobot("R002", "Bolt", 80, 10))

    def test_add_robot_and_duplicate_id(self):
        self.assertEqual(
            self.fleet.add_robot(Robot("R003", "Nova")),
            "Robot added successfully.")
        self.assertEqual(
            self.fleet.add_robot(Robot("R003", "Copy")),
            "Robot ID already exists.")

    def test_assign_task_uses_battery(self):
        message = self.fleet.assign_task("R001", "Inspect Warehouse A")
        robot = self.fleet.find_robot("R001")
        self.assertEqual(message, "Task assigned successfully.")
        self.assertEqual(robot.status, "Busy")
        self.assertEqual(robot.battery, 75)
        # A busy robot cannot take a second task.
        self.assertEqual(
            self.fleet.assign_task("R001", "Another task"),
            "Robot is already busy.")

    def test_low_battery_robot_cannot_work(self):
        self.fleet.add_robot(Robot("R004", "Tired", 10))
        self.assertEqual(
            self.fleet.assign_task("R004", "Patrol"),
            "Battery too low. Please recharge the robot first.")

    def test_delivery_weight_limit_and_count(self):
        self.assertEqual(
            self.fleet.assign_delivery("R002", "Block C", 25),
            "Package is too heavy for this robot.")
        self.assertEqual(
            self.fleet.assign_delivery("R002", "Block C", 3),
            "Task assigned successfully.")
        self.fleet.complete_task("R002")
        robot = self.fleet.find_robot("R002")
        self.assertEqual(robot.deliveries_completed, 1)
        self.assertEqual(robot.status, "Idle")
        # A general robot cannot take a delivery.
        self.assertEqual(
            self.fleet.assign_delivery("R001", "Block C", 1),
            "Only a delivery robot can take a delivery.")

    def test_recharge_caps_at_100(self):
        self.fleet.add_robot(Robot("R005", "Nova", 70))
        self.fleet.recharge_robot("R005", 50)
        robot = self.fleet.find_robot("R005")
        self.assertEqual(robot.battery, 100)
        self.assertEqual(robot.status, "Idle")

    def test_unknown_robot(self):
        self.assertEqual(
            self.fleet.assign_task("R999", "Patrol"), "Robot not found.")

    def test_save_and_load_json(self):
        self.fleet.assign_delivery("R002", "Library", 2)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "fleet_data.json")
            self.fleet.save_to_file(path)
            loaded = Fleet.load_from_file(path)
        self.assertEqual(len(loaded.robots), 2)
        bolt = loaded.find_robot("R002")
        self.assertIsInstance(bolt, DeliveryRobot)
        self.assertEqual(bolt.capacity_kg, 10)
        self.assertEqual(bolt.status, "Busy")

    def test_load_missing_file_gives_empty_fleet(self):
        loaded = Fleet.load_from_file("does_not_exist.json")
        self.assertEqual(loaded.robots, {})


if __name__ == "__main__":
    unittest.main()
