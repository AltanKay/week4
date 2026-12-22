class Vehicle:
    def __init__(self, make: str, model: str, year: int):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self) -> None:
        print(f"Vehicle: {self.year} {self.make} {self.model}")


class OffRoadVehicle(Vehicle):
    def __init__(self, make: str, model: str, year: int, four_wheel_drive: bool):
        super().__init__(make, model, year)
        self.four_wheel_drive = four_wheel_drive

    def display_info(self) -> None:
        print(
            f"Off-Road Vehicle: {self.year} {self.make} {self.model} "
            f"| 4WD: {self.four_wheel_drive}"
        )


class SportsCar(Vehicle):
    def __init__(self, make: str, model: str, year: int, max_speed: int):
        super().__init__(make, model, year)
        self.max_speed = max_speed

    def display_info(self) -> None:
        print(
            f"Sports Car: {self.year} {self.make} {self.model} "
            f"| Max Speed: {self.max_speed} km/h"
        )


# Example usage
base_vehicle = Vehicle("Toyota", "Corolla", 2022)
offroad = OffRoadVehicle("Jeep", "Wrangler", 2024, True)
sports_car = SportsCar("Porsche", "911", 2025, 312)

base_vehicle.display_info()
offroad.display_info()
sports_car.display_info()