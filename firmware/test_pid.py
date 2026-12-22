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


def test_antiwindup_integral_tidak_menumpuk():
    pid = PIDController(kp=0, ki=1.0, kd=0)
    for _ in range(100):
        pid.hitung(target=10, nilai_sensor=0, dt=0.1)
    assert pid.ki * pid.akumulasi_error <= pid.batas_atas


def test_antiwindup_cepat_pulih_saat_error_berbalik():
    pid = PIDController(kp=0, ki=1.0, kd=0)
    for _ in range(100):
        pid.hitung(target=10, nilai_sensor=0, dt=0.1)
    keluaran = pid.hitung(target=0, nilai_sensor=10, dt=0.1)
    assert keluaran == pytest.approx(0.0, abs=1e-9)