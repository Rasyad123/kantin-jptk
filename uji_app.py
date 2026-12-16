# Pengujian aplikasi kantin
# Jalankan dengan perintah python uji_app.py

from menu_makanan import MenuMakanan
from manajemen_kantin import ManajemenKantin

# Setiap tes menyimpan True jika lulus atau False jika gagal.
hasil = []

# Catat hasil tes dan tampilkan statusnya di terminal.
def cek(nama, benar):
    hasil.append(benar)

    if benar:
        print("[LULUS]", nama)
    else:
        print("[GAGAL]", nama)


# === U01-U04  Menambah menu ===============================

kantin = ManajemenKantin()
nasi = MenuMakanan("M01", "Nasi Goreng", 15000, 10)
teh = MenuMakanan("D01", "Es Teh Manis", 4000, 20)

kantin.tambah_menu(nasi)
kantin.tambah_menu(teh)
cek("U01 Dua menu tersimpan", len(kantin.tampilkan_menu()) == 2)

# Kode "m01" sudah dipakai. Tes lulus jika kantin menolaknya.
ganda = MenuMakanan("m01", "Nasi Uduk", 12000, 5)
cek("U02 Kode ganda ditolak", not kantin.tambah_menu(ganda))

gratis = MenuMakanan("X01", "Roti", 0, 5)
cek("U03 Harga nol ditolak", not kantin.tambah_menu(gratis))

minus = MenuMakanan("X02", "Susu", 5000, -1)
cek("U04 Stok negatif ditolak", not kantin.tambah_menu(minus))


# === U05-U07  Mencari menu ================================

# Huruf besar dan kecil dianggap sama saat mencari menu.
cek("U05 Cari kode", kantin.cari_menu("m01") == [nasi])
cek("U06 Cari nama", kantin.cari_menu("TEH") == [teh])

# Jika menu tidak ditemukan, hasilnya berupa daftar kosong.
cek("U07 Menu tidak ada", kantin.cari_menu("soto") == [])


# === U08-U11  Mengubah harga dan stok =====================

kantin.ubah_menu("M01", 16000, 10)
cek("U08 Ubah harga", nasi.harga == 16000)

kantin.ubah_menu("M01", 16000, 25)
cek("U09 Ubah stok", nasi.stok == 25)

# Stok negatif harus ditolak. Stok lama tetap 25.
ubah = kantin.ubah_menu("M01", 16000, -3)
cek("U10 Stok tetap", not ubah and nasi.stok == 25)

cek("U11 Kode salah", not kantin.ubah_menu("Z99", 1000, 1))


# === U12-U13  Menghapus menu ==============================

kantin.tambah_menu(MenuMakanan("D02", "Jus", 10000, 8))
kantin.hapus_menu("D02")

# Setelah dihapus, menu tidak bisa ditemukan atau dihapus lagi.
cek("U12 Hapus menu", kantin.cari_kode("D02") is None)
cek("U13 Hapus dua kali", not kantin.hapus_menu("D02"))


# === U14-U15  Pesanan Budi ================================

# Kembalikan harga dan stok nasi ke nilai awal.
kantin.ubah_menu("M01", 15000, 10)

# Budi membeli 2 nasi (Rp30.000) dan 3 teh (Rp12.000).
budi = kantin.buat_pesanan("Budi", {"M01": 2, "D01": 3})
cek("U14 Total Budi", budi is not None and budi.hitung_total() == 42000)
cek("U15 Stok berkurang", nasi.stok == 8 and teh.stok == 17)


# === U16-U20  Pesanan Ani yang harus ditolak ==============

# Ani meminta 9 nasi, padahal stok tinggal 8.
tes = kantin.buat_pesanan("Ani", {"M01": 9})
cek("U16 Stok kurang", tes is None and nasi.stok == 8)

# Kode X99 tidak terdaftar.
tes = kantin.buat_pesanan("Ani", {"X99": 1})
cek("U17 Kode salah", tes is None)

# Satu kode salah membatalkan seluruh pesanan, termasuk M01.
tes = kantin.buat_pesanan("Ani", {"M01": 1, "X99": 1})
cek("U18 Semua batal", tes is None and nasi.stok == 8)

# Keranjang kosong dan jumlah nol juga harus ditolak.
cek("U19 Kosong", kantin.buat_pesanan("Ani", {}) is None)
cek("U20 Nol", kantin.buat_pesanan("Ani", {"M01": 0}) is None)


# === U21  Menambah isi keranjang ==========================

# Stok hanya 8. Jika tambahan 4 ditolak, isi keranjang tetap 5.
tas = {"M01": 5}
pesan = kantin.isi_keranjang(tas, "m01", 4)
cek("U21 Stok gabungan", pesan != "OK" and tas["M01"] == 5)


# === U22-U24  Riwayat pesanan dan pendapatan ==============

# Pesanan Ani gagal, jadi Citra mendapat nomor kedua setelah Budi.
kantin.tambah_menu(MenuMakanan("M02", "Mie Ayam", 13000, 5))
citra = kantin.buat_pesanan("Citra", {"M02": 1})
cek("U22 ID kedua", citra is not None and citra.id_pesanan == "P002")

# Harga nasi naik, tetapi total struk lama Budi harus tetap sama.
kantin.ubah_menu("M01", 20000, 8)
lama = kantin.cari_pesanan("P001")
cek("U23 Harga lama", lama is not None and lama.hitung_total() == 42000)

# Budi membayar Rp42.000 dan Citra membayar Rp13.000.
cek("U24 Pendapatan", kantin.total_pendapatan() == 55000)


# === Ringkasan hasil pengujian ============================

# count() menghitung tes yang lulus dan yang gagal secara terpisah.
lulus = hasil.count(True)
gagal = hasil.count(False)

print(f"Hasil: {lulus} lulus, {gagal} gagal dari {len(hasil)} pengujian.")
