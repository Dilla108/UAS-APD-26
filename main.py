from data import state
from auth import login, registrasi
from menu import menu_awal, menu_admin, menu_user
from utils import bersihkan_layar, jeda, sukses


def main():
    while True:
        pilihan = menu_awal()

        if pilihan == "1":
            bersihkan_layar()
            if login():
                if state["peran_login"] == "admin":
                    menu_admin()
                elif state["peran_login"] == "user":
                    menu_user()
                state["pengguna_aktif"] = ""
                state["peran_login"] = ""

        elif pilihan == "2":
            bersihkan_layar()
            registrasi()
            jeda()

        elif pilihan == "3":
            sukses("Terima kasih telah menggunakan program!")
            break


if __name__ == "__main__":
    main()