class Car:
    resource_name = "fuel"

    def __init__(self, make: str, model: str, year: int, fuel_level: float = 100.0):
        self.make = make
        self.model = model
        self.year = year
        self.fuel_level = max(0.0, min(100.0, fuel_level))
        self.odometer = 0
        self.is_running = False

    def start(self) -> str:
        if self.fuel_level <= 0:
            return f"Cannot start {self.make} {self.model}: out of {self.resource_name}."
        self.is_running = True
        return f"{self.year} {self.make} {self.model} started."

    def drive(self, miles: float) -> str:
        if miles <= 0:
            return "Distance must be greater than zero."
        if not self.is_running:
            return "Start the car before driving."

        fuel_needed = miles * 0.05  # 20 miles per 1% fuel
        if fuel_needed > self.fuel_level:
            max_miles = self.fuel_level / 0.05
            self.odometer += max_miles
            self.fuel_level = 0.0
            self.is_running = False
            return f"Drove {max_miles:.1f} miles and ran out of fuel."

        self.odometer += miles
        self.fuel_level -= fuel_needed
        return f"Drove {miles:.1f} miles. Fuel left: {self.fuel_level:.1f}%."

    def refuel(self, amount: float) -> str:
        if amount <= 0:
            return "Refuel amount must be positive."
        self.fuel_level = min(100.0, self.fuel_level + amount)
        return f"Refueled. Current fuel level: {self.fuel_level:.1f}%."


class ElectricCar(Car):
    resource_name = "battery"
    def __init__(self, make: str, model: str, year: int, battery_level: float = 100.0):
        super().__init__(make, model, year, fuel_level=battery_level)

    def drive(self, miles: float) -> str:
        if miles <= 0:
            return "Distance must be greater than zero."
        if not self.is_running:
            return "Power on the electric car before driving."

        energy_needed = miles * 0.25  # 4 miles per 1% battery
        if energy_needed > self.fuel_level:
            max_miles = self.fuel_level / 0.25
            self.odometer += max_miles
            self.fuel_level = 0.0
            self.is_running = False
            return f"Drove {max_miles:.1f} miles and depleted the battery."

        self.odometer += miles
        self.fuel_level -= energy_needed
        return f"Drove {miles:.1f} miles. Battery left: {self.fuel_level:.1f}%."


# Example usage
sedan = Car("Toyota", "Camry", 2024)
print(sedan.start())
print(sedan.drive(120))
print(sedan.refuel(15))

ev = ElectricCar("Rivian", "R1S", 2025, battery_level=80.0)
print(ev.start())
print(ev.drive(100))

