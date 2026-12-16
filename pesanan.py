# File ini mencatat pesanan pelanggan, menghitung total belanja, dan mencetak struk.

from menu_makanan import MenuMakanan
from menu_makanan import format_rupiah


# Setiap objek Pesanan mewakili satu transaksi pelanggan.
class Pesanan:
    # Menyimpan ID pesanan dan nama pelanggan saat pesanan dibuat.
    def __init__(self, id_pesanan, nama_pelanggan):
        self.id_pesanan = id_pesanan
        self.nama_pelanggan = nama_pelanggan
        # Setiap pesanan dimulai dengan daftar belanja kosong.
        self.items = []

    # Menambahkan satu jenis makanan atau minuman ke daftar belanja.
    def tambah_item(self, menu, jumlah):
        # Dictionary ini menyimpan nama, harga, dan jumlah untuk satu jenis menu.
        item = {}
        item["nama"] = menu.nama
        # Salin harga saat pembelian agar total struk lama tetap sama jika harga menu berubah.
        item["harga"] = menu.harga
        item["jumlah"] = jumlah
        # append() menambahkan catatan ini ke akhir daftar belanja.
        self.items.append(item)

    # Menghitung jumlah semua item. Misalnya, 2 nasi dan 3 teh dihitung sebagai 5 item.
    def jumlah_item(self):
        banyak = 0
        for item in self.items:
            banyak = banyak + item["jumlah"]
        return banyak

    # Menghitung total yang harus dibayar pelanggan.
    def hitung_total(self):
        total = 0
        for item in self.items:
            # Subtotal adalah biaya satu jenis menu. Contohnya, 2 nasi x Rp15.000 = Rp30.000.
            subtotal = item["harga"] * item["jumlah"]
            # Tambahkan biaya setiap jenis menu ke total belanja.
            total = total + subtotal
        return total

    # Mengembalikan satu baris teks berisi ID pesanan, nama pelanggan, dan total belanja.
    def tampilkan_info(self):
        total = format_rupiah(self.hitung_total())
        return f"{self.id_pesanan} | {self.nama_pelanggan} | {total}"

    # Mencetak rincian pesanan, jumlah item, dan total pembayaran di terminal.
    def tampilkan_struk(self):
        print("=== STRUK PESANAN KANTIN ===")
        print("ID:", self.id_pesanan)
        print("Pelanggan:", self.nama_pelanggan)
        # Cetak satu baris untuk setiap jenis menu yang dipesan.
        for item in self.items:
            harga = item["harga"]
            jumlah = item["jumlah"]
            subtotal = harga * jumlah
            print(item["nama"], jumlah, "x", format_rupiah(harga),
                  "=", format_rupiah(subtotal))
        print("Jumlah item:", self.jumlah_item())
        print("TOTAL:", format_rupiah(self.hitung_total()))
