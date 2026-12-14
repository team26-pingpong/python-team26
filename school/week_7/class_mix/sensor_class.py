class sensor:
    def __init__(self, sensor_id, location):
        self.sensor_id = sensor_id
        self.location = location
        self.readings = []
    def add_reading(self, data):
        if not isinstance(data, (float, int)):
            raise UnrelevantDataErr("Non-number data.")
        self.readings.append(float(data))
    def average(self):
        if len(self.readings) == 0:
            raise ListIsEmptyErr("List has not any data.")
        return sum(self.readings) / len(self.readings)
    def peak_range(self):
        if self.readings == []:
            return 0
        return max(self.readings) - min(self.readings)
    def __str__():
        return "Sensor {}{}".format()


class UnrelevantDataErr(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class ListIsEmptyErr(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)