def validasi_bilangan_bulat(nilai, batas_bawah, pesan_error):
    if not isinstance(nilai, int) or isinstance(nilai, bool) or nilai < batas_bawah:
        raise ValueError(pesan_error)


class MenuMakanan:
    def __init__(self, kode, nama, harga, stok):
        self.kode = kode.strip().upper()
        self.nama = nama.strip()
        if not self.kode or not self.nama:
            raise ValueError("Kode dan nama wajib diisi.")
        self.ubah(harga, stok)

    def ubah(self, harga, stok):
        validasi_bilangan_bulat(harga, 1, "Harga harus berupa rupiah bulat di atas nol.")
        validasi_bilangan_bulat(stok, 0, "Stok harus berupa bilangan bulat minimal nol.")
        self.harga = harga
        self.stok = stok


class Pesanan:
    def __init__(self, nomor):
        self.nomor = nomor
        self.item = {}

    def tambah_item(self, produk, jumlah):
        validasi_bilangan_bulat(jumlah, 1, "Jumlah harus bilangan bulat di atas nol.")
        entri = self.item.setdefault(
            produk.kode,
            {
                "nama": produk.nama,
                "harga": produk.harga,
                "jumlah": 0,
            },
        )
        entri["jumlah"] += jumlah

    def total(self):
        total_bayar = 0
        for baris in self.item.values():
            total_bayar += baris["harga"] * baris["jumlah"]
        return total_bayar


if __name__ == "__main__":
    nasi = MenuMakanan("M01", "Nasi Goreng", 12000, 5)
    teh = MenuMakanan("D01", "Es Teh", 4000, 3)
    pesan = Pesanan("P001")
    pesan.tambah_item(nasi, 2)
    pesan.tambah_item(teh, 1)
    print("Kode menu:", nasi.kode)
    print("Total awal:", pesan.total())
    nasi.ubah(15000, 5)
    print("Total pesanan lama:", pesan.total())