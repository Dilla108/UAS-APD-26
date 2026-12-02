import getpass
from data import data_akun, state
from utils import tampilkan_judul, sukses, gagal, jeda


def login():
    tampilkan_judul("LOGIN")

    username = input("Masukkan username: ").strip()
    password = input("Masukkan password: ")

    if username not in data_akun:
        gagal("Username tidak ditemukan!")
        jeda("Enter untuk kembali...")
        return False

    if data_akun[username]["password"] != password:
        gagal("Password salah!")
        jeda("Enter untuk kembali...")
        return False

    state["pengguna_aktif"] = username
    state["peran_login"] = data_akun[username]["peran"]
    sukses(f"Login berhasil! Selamat datang, {username}.")
    jeda("Tekan Enter untuk melanjutkan...")
    return True


def registrasi():
    tampilkan_judul("REGISTRASI")

    username = input("Buat username: ").strip()
    if username == "":
        gagal("Username tidak boleh kosong!")
        return
    if username in data_akun:
        gagal("Username sudah digunakan!")
        return

    password = input("Buat password: ")
    if password == "":
        gagal("Password tidak boleh kosong!")
        return

    data_akun[username] = {"password": password, "peran": "user"}
    sukses("Registrasi berhasil!")