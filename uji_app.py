from menu_makanan import MenuMakanan
from manajemen_kantin import ManajemenKantin
 
hasil = []
 
 
def cek(nama, benar):
    hasil.append(benar)
    if benar:
        print("[LULUS]", nama)
    else:
        print("[GAGAL]", nama)
 
 
#Tambah dan tampilkan
kantin = ManajemenKantin()
nasi = MenuMakanan("M01", "Nasi Goreng", 15000, 10)
teh = MenuMakanan("D01", "Es Teh Manis", 4000, 20)
kantin.tambah_menu(nasi)
kantin.tambah_menu(teh)
cek("U01 Dua menu tersimpan", len(kantin.tampilkan_menu()) == 2)
ganda = MenuMakanan("m01", "Nasi Uduk", 12000, 5)
cek("U02 Kode ganda ditolak", not kantin.tambah_menu(ganda))
gratis = MenuMakanan("X01", "Roti", 0, 5)
cek("U03 Harga nol ditolak", not kantin.tambah_menu(gratis))
minus = MenuMakanan("X02", "Susu", 5000, -1)
cek("U04 Stok negatif ditolak", not kantin.tambah_menu(minus))
 
#Cari, ubah, dan hapus
cek("U05 Cari kode", kantin.cari_menu("m01") == [nasi])
cek("U06 Cari nama", kantin.cari_menu("TEH") == [teh])
cek("U07 Menu tidak ada", kantin.cari_menu("soto") == [])
kantin.ubah_menu("M01", 16000, 10)
cek("U08 Ubah harga", nasi.harga == 16000)
kantin.ubah_menu("M01", 16000, 25)
cek("U09 Ubah stok", nasi.stok == 25)
ubah = kantin.ubah_menu("M01", 16000, -3)
cek("U10 Stok tetap", not ubah and nasi.stok == 25)
cek("U11 Kode salah", not kantin.ubah_menu("Z99", 1000, 1))
kantin.tambah_menu(MenuMakanan("D02", "Jus", 10000, 8))
kantin.hapus_menu("D02")
cek("U12 Hapus menu", kantin.cari_kode("D02") is None)
cek("U13 Hapus dua kali", not kantin.hapus_menu("D02"))
 
#Kembalikan harga dan stok nasi sebelum menguji pesanan.
kantin.ubah_menu("M01", 15000, 10)
budi = kantin.buat_pesanan("Budi", {"M01": 2, "D01": 3})
cek("U14 Total Budi", budi is not None and budi.hitung_total() == 42000)
cek("U15 Stok berkurang", nasi.stok == 8 and teh.stok == 17)
tes = kantin.buat_pesanan("Ani", {"M01": 9})
cek("U16 Stok kurang", tes is None and nasi.stok == 8)
tes = kantin.buat_pesanan("Ani", {"X99": 1})
cek("U17 Kode salah", tes is None)
tes = kantin.buat_pesanan("Ani", {"M01": 1, "X99": 1})
cek("U18 Semua batal", tes is None and nasi.stok == 8)
cek("U19 Kosong", kantin.buat_pesanan("Ani", {}) is None)
cek("U20 Nol", kantin.buat_pesanan("Ani", {"M01": 0}) is None)
tas = {"M01": 5}
pesan = kantin.isi_keranjang(tas, "m01", 4)
cek("U21 Stok gabungan", pesan != "OK" and tas["M01"] == 5)
 
#Periksa riwayat dan pendapatan.
kantin.tambah_menu(MenuMakanan("M02", "Mie Ayam", 13000, 5))
citra = kantin.buat_pesanan("Citra", {"M02": 1})
cek("U22 ID kedua", citra is not None and citra.id_pesanan == "P002")
kantin.ubah_menu("M01", 20000, 8)
lama = kantin.cari_pesanan("P001")
cek("U23 Harga lama", lama is not None and lama.hitung_total() == 42000)
cek("U24 Pendapatan", kantin.total_pendapatan() == 55000)
 
lulus = hasil.count(True)
gagal = hasil.count(False)
print(f"Hasil: {lulus} lulus, {gagal} gagal dari {len(hasil)} pengujian.")
