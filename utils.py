import os
from colorama import Fore, Style, init

init(autoreset=True)


def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_judul(judul):
    print(Fore.CYAN + Style.BRIGHT + "=" * 45)
    print(Fore.CYAN + Style.BRIGHT + judul.center(45))
    print(Fore.CYAN + Style.BRIGHT + "=" * 45)


def sukses(pesan):
    print(Fore.GREEN + pesan)


def gagal(pesan):
    print(Fore.RED + pesan)


def info(pesan):
    print(Fore.YELLOW + pesan)


def jeda(pesan="\nTekan Enter untuk kembali..."):
    input(pesan)


def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            gagal("Input harus berupa angka!")


def input_pilihan(pesan, pilihan_valid):
    while True:
        pilihan = input(pesan).strip()
        if pilihan in pilihan_valid:
            return pilihan
        gagal("Pilihan tidak valid!")