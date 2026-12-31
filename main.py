"""
Console menu for the Robot Fleet Management System.
All the real work is done by the classes in logic.py.
"""

from logic import Robot, DeliveryRobot, Fleet

DATA_FILE = "fleet_data.json"


def add_robot(fleet):
    robot_id = input("Robot ID: ").strip()
    name = input("Robot name: ").strip()
    kind = input("Type (1 = General, 2 = Delivery): ").strip()
    battery = int(input("Battery % (0-100): ") or 100)
    if kind == "2":
        capacity = float(input("Capacity in kg: ") or 10)
        robot = DeliveryRobot(robot_id, name, battery, capacity)
    else:
        robot = Robot(robot_id, name, battery)
    print(fleet.add_robot(robot))


def main():
    fleet = Fleet.load_from_file(DATA_FILE)

    while True:
        print("\n--- Robot Fleet Management System ---")
        print("1. Add robot")
        print("2. Assign task")
        print("3. Assign delivery")
        print("4. Complete task")
        print("5. Recharge robot")
        print("6. Show status")
        print("7. Save and exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_robot(fleet)
            elif choice == "2":
                robot_id = input("Robot ID: ").strip()
                task = input("Task: ").strip()
                print(fleet.assign_task(robot_id, task))
            elif choice == "3":
                robot_id = input("Robot ID: ").strip()
                destination = input("Destination: ").strip()
                weight = float(input("Package weight in kg: "))
                print(fleet.assign_delivery(robot_id, destination, weight))
            elif choice == "4":
                robot_id = input("Robot ID: ").strip()
                print(fleet.complete_task(robot_id))
            elif choice == "5":
                robot_id = input("Robot ID: ").strip()
                amount = int(input("Recharge by %: ") or 50)
                print(fleet.recharge_robot(robot_id, amount))
            elif choice == "6":
                for line in fleet.show_status():
                    print(line)
            elif choice == "7":
                fleet.save_to_file(DATA_FILE)
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1-7.")
        except ValueError:
            print("Please enter a valid number.")

        # Save after every change so data is never lost.
        fleet.save_to_file(DATA_FILE)


if __name__ == "__main__":
    main()
