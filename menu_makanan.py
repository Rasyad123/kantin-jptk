# Developer 2
# File ini menyimpan informasi makanan dan minuman serta mengatur stoknya.


# Mengubah angka menjadi teks rupiah, misalnya 15000 menjadi Rp15.000.
def format_rupiah(angka):
    # Python memakai koma sebagai pemisah ribuan, lalu kita ganti dengan titik.
    teks = f"{angka:,}"
    return "Rp" + teks.replace(",", ".")


# Setiap objek MenuMakanan mewakili satu jenis makanan atau minuman.
class MenuMakanan:
    # Mengisi kode, nama, harga, dan stok awal saat menu dibuat.
    def __init__(self, kode, nama, harga, stok):
        # strip() menghapus spasi di kedua ujung dan upper() mengubah huruf
        # menjadi kapital. Contohnya, " m01 " menjadi "M01".
        self.kode = kode.strip().upper()

        # Hapus spasi di awal dan akhir nama tanpa mengubah hurufnya.
        self.nama = nama.strip()

        # Simpan harga per porsi dan jumlah stok yang tersedia.
        self.harga = harga
        self.stok = stok

    # Mengecek apakah jumlah pesanan lebih dari nol dan tidak melebihi stok.
    # Hasilnya True jika pesanan bisa dipenuhi dan False jika tidak.
    def stok_cukup(self, jumlah):
        if jumlah <= 0 or jumlah > self.stok:
            return False
        return True

    # Mengurangi stok sesuai jumlah pesanan hanya jika pengecekan berhasil.
    def kurangi_stok(self, jumlah):
        if not self.stok_cukup(jumlah):
            return False
        self.stok = self.stok - jumlah
        return True

    # Membuat satu baris teks berisi kode, nama, harga, dan stok menu.
    def tampilkan_info(self):
        harga = format_rupiah(self.harga)
        return f"{self.kode} | {self.nama} | {harga} | stok: {self.stok}"


# Uji stok dengan 10 porsi nasi. Setelah 3 porsi diambil, tersisa 7.
# Permintaan 20 porsi ditolak, jadi stok akhir tetap 7.
nasi = MenuMakanan("m01", "Nasi Goreng", 15000, 10)
print(nasi.tampilkan_info())
print("Cukup untuk 5?", nasi.stok_cukup(5))
print("Kurangi 3:", nasi.kurangi_stok(3))
print("Stok sekarang:", nasi.stok)
print("Kurangi 20:", nasi.kurangi_stok(20))
print("Stok akhir:", nasi.stok)
