from prettytable import PrettyTable
from data import data_booking, DAFTAR_LAPANGAN, state
from utils import (tampilkan_judul, sukses, gagal, info, input_angka, input_pilihan)


def buat_tabel(kolom, rata_kiri=()):
    tabel = PrettyTable()
    tabel.field_names = kolom
    for k in kolom:
        tabel.align[k] = "l" if k in rata_kiri else "c"
    return tabel


def tampilkan_semua_booking():
    tampilkan_judul("DATA BOOKING LAPANGAN FUTSAL")

    if not data_booking:
        info("Belum ada data booking.")
        return

    tabel = buat_tabel(["No", "Nama", "Lapangan", "Durasi", "Total"],
                       rata_kiri=("Nama", "Lapangan"))
    for nomor, b in data_booking.items():
        tabel.add_row([nomor, b["nama"], b["lapangan"],
                       f"{b['durasi']} jam", f"Rp{b['total']:,}"])
    print(tabel)


def pilih_lapangan():
    tabel = buat_tabel(["No", "Lapangan", "Harga/jam"], rata_kiri=("Lapangan",))
    for kode, (nama, harga) in DAFTAR_LAPANGAN.items():
        tabel.add_row([kode, nama, f"Rp{harga:,}"])
    print("\nPilihan Lapangan:")
    print(tabel)

    kode = input_pilihan("Pilih lapangan (1-2): ", DAFTAR_LAPANGAN)
    return DAFTAR_LAPANGAN[kode]


def tambah_booking():
    tampilkan_judul("TAMBAH DATA BOOKING")

    nama = input("Masukkan nama penyewa: ").strip()
    if nama == "":
        gagal("Nama penyewa tidak boleh kosong!")
        return

    lapangan, harga = pilih_lapangan()
    durasi = input_angka("Masukkan durasi sewa (jam): ")
    if durasi <= 0:
        gagal("Durasi harus lebih dari 0 jam!")
        return

    nomor = state["nomor_berikutnya"]
    total = harga * durasi
    data_booking[nomor] = {"nama": nama, "lapangan": lapangan,
                           "durasi": durasi, "total": total}
    state["nomor_berikutnya"] += 1

    sukses("\nBooking berhasil ditambahkan!")
    print(f"Nomor Booking: {nomor}")
    print(f"Total biaya  : Rp{total:,}")


def ubah_booking():
    tampilkan_judul("UBAH DATA BOOKING")

    if not data_booking:
        info("Tidak ada data untuk diubah.")
        return

    tampilkan_semua_booking()
    nomor = input_angka("\nMasukkan nomor booking yang ingin diubah: ")
    if nomor not in data_booking:
        gagal("Nomor booking tidak ditemukan.")
        return

    print("\nMasukkan data booking yang baru.")
    nama = input("Nama penyewa baru: ").strip()
    if nama == "":
        gagal("Nama penyewa tidak boleh kosong!")
        return

    lapangan, harga = pilih_lapangan()
    durasi = input_angka("Durasi sewa baru (jam): ")
    if durasi <= 0:
        gagal("Durasi harus lebih dari 0 jam!")
        return

    data_booking[nomor].update({"nama": nama, "lapangan": lapangan,
                                "durasi": durasi, "total": harga * durasi})
    sukses("Data booking berhasil diubah!")


def hapus_booking():
    tampilkan_judul("HAPUS DATA BOOKING")

    if not data_booking:
        info("Tidak ada data untuk dihapus.")
        return

    tampilkan_semua_booking()
    nomor = input_angka("\nMasukkan nomor booking yang ingin dihapus: ")
    if nomor not in data_booking:
        gagal("Nomor booking tidak ditemukan.")
        return

    del data_booking[nomor]
    sukses("Data booking berhasil dihapus!")