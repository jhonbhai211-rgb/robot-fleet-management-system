# Class Diagram — Robot Fleet Management System

![Class diagram](class_diagram.svg)

```mermaid
classDiagram
    class Robot {
        +robot_id
        +name
        +battery
        +status
        +current_task
        +get_role()
        +needs_charging()
        +assign_task(task)
        +complete_task()
        +recharge(amount)
        +to_dict()
        +from_dict(data)
    }
    class DeliveryRobot {
        +capacity_kg
        +deliveries_completed
        +get_role()
        +assign_delivery(destination, weight_kg)
        +complete_task()
    }
    class Fleet {
        +name
        +robots
        +add_robot(robot)
        +find_robot(robot_id)
        +assign_task(robot_id, task)
        +assign_delivery(robot_id, destination, weight_kg)
        +complete_task(robot_id)
        +recharge_robot(robot_id, amount)
        +show_status()
        +summary()
        +save_to_file(filename)
        +load_from_file(filename)
    }
    Robot <|-- DeliveryRobot : inherits
    Fleet o-- Robot : contains many
```
