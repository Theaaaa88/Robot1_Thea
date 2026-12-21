class PIDController:
    def __init__(self, kp, ki, kd, batas_bawah=-1.0, batas_atas=1.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.batas_bawah = batas_bawah
        self.batas_atas = batas_atas
        self.akumulasi_error = 0.0
        self.error_sebelumnya = 0.0

    def hitung(self, target, nilai_sensor, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")
        error = target - nilai_sensor
        self.akumulasi_error += error * dt
        turunan = (error - self.error_sebelumnya) / dt
        self.error_sebelumnya = error
        keluaran = (self.kp * error
                    + self.ki * self.akumulasi_error
                    + self.kd * turunan)
        return max(self.batas_bawah, min(self.batas_atas, keluaran))