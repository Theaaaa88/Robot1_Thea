class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.akumulasi_error = 0.0
        self.error_sebelumnya = 0.0

    def hitung(self, target, nilai_sensor, dt):
        error = target - nilai_sensor
        self.akumulasi_error += error * dt
        turunan = (error - self.error_sebelumnya) / dt
        self.error_sebelumnya = error
        return (self.kp * error
                + self.ki * self.akumulasi_error
                + self.kd * turunan)