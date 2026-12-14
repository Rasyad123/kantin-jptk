import unittest
from model import MenuMakanan, Pesanan


class TesModel(unittest.TestCase):
    def test_kode_nama_dan_stok_nol(self):
        produk = MenuMakanan(" m01 ", " Nasi Goreng ", 12000, 0)
        hasil = (produk.kode, produk.nama, produk.stok)
        self.assertEqual(hasil, ("M01", "Nasi Goreng", 0))

    def test_input_tidak_valid(self):
        for masukan in [("", "Nasi", 100, 1), ("K", "", 100, 1),
                        ("K", "Nasi", 0, 1), ("K", "Nasi", 100, -1)]:
            with self.subTest(masukan=masukan), self.assertRaises(ValueError):
                MenuMakanan(*masukan)

    def test_total_dan_harga_saat_dipesan(self):
        nasi = MenuMakanan("M01", "Nasi Goreng", 12000, 5)
        teh = MenuMakanan("D01", "Es Teh", 4000, 3)
        pesan = Pesanan("P001")
        pesan.tambah_item(nasi, 2)
        pesan.tambah_item(teh, 1)
        nasi.ubah(15000, 5)
        self.assertEqual(pesan.total(), 28000)