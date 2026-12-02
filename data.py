data_akun = {
    "admin": {"password": "admin123", "peran": "admin"},
    "pembeli": {"password": "123", "peran": "user"},
}

data_booking = {
    1: {"nama": "Budi", "lapangan": "Lapangan A (Sintetis)", "durasi": 2, "total": 200000},
    2: {"nama": "Andi", "lapangan": "Lapangan B (Vinyil)", "durasi": 1, "total": 120000},
}

DAFTAR_LAPANGAN = {
    "1": ("Lapangan A (Sintetis)", 100000),
    "2": ("Lapangan B (Vinyil)", 120000),
}

state = {
    "nomor_berikutnya": 3,
    "peran_login": "",
    "pengguna_aktif": "",
}