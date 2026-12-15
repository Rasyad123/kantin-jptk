# Developer 2
from menu_makanan import format_rupiah


class Pesanan:
    def __init__(self, id_pesanan, nama_pelanggan):
        self.id_pesanan = id_pesanan
        self.nama_pelanggan = nama_pelanggan
        self.items = []

    def tambah_item(self, menu, jumlah):
        # Salin harga saat pembelian agar struk lama tetap sama.
        item = {}
        item["nama"] = menu.nama
        item["harga"] = menu.harga
        item["jumlah"] = jumlah
        self.items.append(item)

    def jumlah_item(self):
        banyak = 0
        for item in self.items:
            banyak = banyak + item["jumlah"]
        return banyak

    def hitung_total(self):
        total = 0
        for item in self.items:
            subtotal = item["harga"] * item["jumlah"]
            total = total + subtotal
        return total

    def tampilkan_info(self):
        total = format_rupiah(self.hitung_total())
        return f"{self.id_pesanan} | {self.nama_pelanggan} | {total}"

    def tampilkan_struk(self):
        print("=== STRUK PESANAN KANTIN ===")
        print("ID:", self.id_pesanan)
        print("Pelanggan:", self.nama_pelanggan)
        for item in self.items:
            harga = item["harga"]
            jumlah = item["jumlah"]
            subtotal = harga * jumlah
            print(item["nama"], jumlah, "x", format_rupiah(harga),
                  "=", format_rupiah(subtotal))
        print("Jumlah item:", self.jumlah_item())
        print("TOTAL:", format_rupiah(self.hitung_total()))


if __name__ == "__main__":
    from menu_makanan import MenuMakanan

    nasi = MenuMakanan("M01", "Nasi Goreng", 15000, 10)
    teh = MenuMakanan("D01", "Es Teh Manis", 4000, 20)
    pesanan = Pesanan("P001", "Budi")
    pesanan.tambah_item(nasi, 2)
    pesanan.tambah_item(teh, 3)
    pesanan.tampilkan_struk()
