## Pengendali PID

Program ada di `firmware/pid.py` (class `PIDController`).

Parameter: `kp`, `ki`, `kd` (penguat P, I, D), serta `batas_bawah` dan `batas_atas` untuk membatasi keluaran.

### Menjalankan pengujian
pip install pytest
python -m pytest firmware -v# Robot1_Thea