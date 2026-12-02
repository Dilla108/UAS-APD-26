import time
from prettytable import PrettyTable
from booking import (tampilkan_semua_booking, tambah_booking,
                     ubah_booking, hapus_booking)
from utils import (bersihkan_layar, tampilkan_judul, sukses, jeda,
                   input_pilihan)


def tampilkan_menu(daftar):
    """Cetak menu dalam bentuk tabel. daftar = list pasangan (nomor, teks)."""
    tabel = PrettyTable()
    tabel.field_names = ["No", "Menu"]
    tabel.align["Menu"] = "l"
    for nomor, teks in daftar:
        tabel.add_row([nomor, teks])
    print(tabel)


def menu_awal():
    bersihkan_layar()
    tampilkan_judul("SISTEM BOOKING LAPANGAN FUTSAL")
    tampilkan_menu([("1", "Login"), ("2", "Registrasi"), ("3", "Keluar")])
    return input_pilihan("Pilih menu (1-3): ", ("1", "2", "3"))


def menu_admin():
    while True:
        bersihkan_layar()
        tampilkan_judul("MENU ADMIN")
        tampilkan_menu([
            ("1", "Lihat Data Booking"),
            ("2", "Tambah Booking"),
            ("3", "Ubah Data Booking"),
            ("4", "Hapus Data Booking"),
            ("5", "Logout"),
        ])
        pilihan = input_pilihan("Pilih menu (1-5): ", ("1", "2", "3", "4", "5"))

        if pilihan == "5":
            sukses("Logout berhasil!")
            time.sleep(1)
            break

        bersihkan_layar()
        if pilihan == "1":
            tampilkan_semua_booking()
        elif pilihan == "2":
            tambah_booking()
        elif pilihan == "3":
            ubah_booking()
        elif pilihan == "4":
            hapus_booking()
        jeda()


def menu_user():
    while True:
        bersihkan_layar()
        tampilkan_judul("MENU PENGGUNA")
        tampilkan_menu([
            ("1", "Lihat Data Booking"),
            ("2", "Booking Lapangan"),
            ("3", "Logout"),
        ])
        pilihan = input_pilihan("Pilih menu (1-3): ", ("1", "2", "3"))

        if pilihan == "3":
            sukses("Logout berhasil!")
            time.sleep(1)
            break

        bersihkan_layar()
        if pilihan == "1":
            tampilkan_semua_booking()
        elif pilihan == "2":
            tambah_booking()
        jeda()