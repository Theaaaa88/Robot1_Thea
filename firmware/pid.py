class PIDController:
    def __init__(self, kp):
        self.kp = kp

    def hitung(self, target, nilai_sensor):
        return self.kp * (target - nilai_sensor)