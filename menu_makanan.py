def format_rupiah(angka):
    """Mengubah angka 15000 menjadi teks 'Rp15.000'."""
    return "Rp" + f"{angka:,}".replace(",", ".")


class MenuMakanan:
    def __init__(self, kode, nama, harga, stok):
        self.kode = kode.strip().upper()   # kode selalu huruf besar, mis. "M01"
        self.nama = nama.strip()
        self.harga = harga
        self.stok = stok

    def stok_cukup(self, jumlah):
        """Mengembalikan True jika stok masih cukup untuk jumlah yang dipesan."""
        return jumlah <= self.stok


    def kurangi_stok(self, jumlah):
        """Mengurangi stok. False jika jumlah tidak valid atau stok kurang."""
        if jumlah <= 0 or not self.stok_cukup(jumlah):
            return False
        self.stok -= jumlah
        return True


    def tampilkan_info(self):
        return (f"{self.kode:<5} | {self.nama:<20} | "
                f"{format_rupiah(self.harga):>10} | stok: {self.stok}")



if __name__ == "__main__":
    # Pengujian mandiri. Jalankan dengan:  python menu_makanan.py
    menu = MenuMakanan("m01", "Nasi Goreng", 15000, 10)
    print(menu.kode)
    print(menu.tampilkan_info())
    print("Stok cukup untuk 5? ", menu.stok_cukup(5))
    print("Stok cukup untuk 50?", menu.stok_cukup(50))
    print("Kurangi 3 :", menu.kurangi_stok(3), "-> stok sekarang", menu.stok)
    print("Kurangi 20:", menu.kurangi_stok(20), "-> stok tetap", menu.stok)
    print(format_rupiah(1250000))