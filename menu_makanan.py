# Developer 2
def format_rupiah(angka):
    teks = f"{angka:,}"
    return "Rp" + teks.replace(",", ".")


class MenuMakanan:
    def __init__(self, kode, nama, harga, stok):
        self.kode = kode.strip().upper()
        self.nama = nama.strip()
        self.harga = harga
        self.stok = stok

    def stok_cukup(self, jumlah):
        if jumlah <= 0 or jumlah > self.stok:
            return False
        return True

    def kurangi_stok(self, jumlah):
        if not self.stok_cukup(jumlah):
            return False
        self.stok = self.stok - jumlah
        return True

    def tampilkan_info(self):
        harga = format_rupiah(self.harga)
        return f"{self.kode} | {self.nama} | {harga} | stok: {self.stok}"


# Uji satu menu tanpa menjalankan aplikasi lengkap.
if __name__ == "__main__":
    nasi = MenuMakanan("m01", "Nasi Goreng", 15000, 10)
    print(nasi.tampilkan_info())
    print("Cukup untuk 5?", nasi.stok_cukup(5))
    print("Kurangi 3:", nasi.kurangi_stok(3))
    print("Stok sekarang:", nasi.stok)
    print("Kurangi 20:", nasi.kurangi_stok(20))
    print("Stok akhir:", nasi.stok)
