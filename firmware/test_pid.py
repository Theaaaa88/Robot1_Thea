import pytest
from pid import PIDController


def test_kontrol_proporsional():
    pid = PIDController(kp=0.1, ki=0, kd=0)
    assert pid.hitung(target=8, nilai_sensor=3, dt=0.1) == pytest.approx(0.5)


def test_keluaran_dibatasi_atas_dan_bawah():
    pid = PIDController(kp=5, ki=0, kd=0)
    assert pid.hitung(4, 0, 0.1) == 1.0
    pid2 = PIDController(kp=5, ki=0, kd=0)
    assert pid2.hitung(0, 4, 0.1) == -1.0


def test_error_nol_keluaran_nol():
    pid = PIDController(kp=1, ki=0, kd=0)
    assert pid.hitung(5, 5, 0.1) == 0.0


def test_dt_nol_ditolak():
    pid = PIDController(kp=1, ki=0, kd=0)
    with pytest.raises(ValueError):
        pid.hitung(1, 0, 0)