# Aplikasi Pemesanan Kantin
 
Tugas Besar UAS Pemrograman Terstruktur, **Kelompok 4**.
Aplikasi console (terminal) berbasis Python OOP untuk mencatat menu makanan/minuman
kantin kampus dan pesanan pelanggan. Dikembangkan secara kolaboratif menggunakan Git & GitHub.

## List Contributor
- Leader : Rasyad Fajar Pradana
- Developer 2 : Radya
- Developer 3 : Aliska 
- Developer 4 : Iyass
 
## Tujuan
 
Aplikasi ini membantu petugas kantin melakukan tiga tugas.
- Mencatat menu, harga dan stok.
- Membuat pesanan dan menghitung total harga.
- Mengurangi stok hanya jika pesanan valid.
 
## Fitur
 
| No | Fitur | Keterangan |
|----|-------|------------|
| 1 | Tambah menu | Kode, nama, harga, stok. Kode tidak boleh ganda, harga > 0, stok >= 0 |
| 2 | Tampilkan menu | Kode, nama, harga dan stok setiap menu |
| 3 | Cari menu | Berdasarkan kode atau sebagian nama (tidak peka huruf besar/kecil) |
| 4 | Ubah menu | Ubah harga dan/atau stok |
| 5 | Hapus menu | Dengan konfirmasi (y/n) |
| 6 | Buat pesanan | Satu atau lebih item, total dihitung otomatis, stok berkurang |
| 7 | Lihat pesanan | Daftar pesanan, total pendapatan, dan struk per pesanan |
| 8 | Validasi | Tolak input salah, stok kurang dan keranjang kosong |
 
Data disimpan dalam **dictionary** Python selama program berjalan (tanpa database).
 
## Struktur File
 
```
kantin-jptk/
├── README.md
├── .gitignore
├── main.py               # program utama + data contoh        (Leader)
├── menu_makanan.py       # class MenuMakanan                  (Developer 2)
├── pesanan.py            # class Pesanan                      (Developer 2)
├── manajemen_kantin.py   # class ManajemenKantin (CRUD + pesanan) (Developer 3)
├── menu.py               # class MenuAplikasi (antarmuka console) (Developer 4)
└── uji_aplikasi.py       # pengujian otomatis                 (Leader)
```
 
## Rancangan Class
 
```mermaid
classDiagram
    class MenuMakanan {
        +kode
        +nama
        +harga
        +stok
        +stok_cukup(jumlah)
        +kurangi_stok(jumlah)
        +tampilkan_info()
    }
    class Pesanan {
        +id_pesanan
        +nama_pelanggan
        +items : list
        +tambah_item(menu, jumlah)
        +jumlah_item()
        +hitung_total()
        +tampilkan_info()
        +tampilkan_struk()
    }
    class ManajemenKantin {
        +daftar_menu : dict
        +daftar_pesanan : dict
        +nomor_pesanan
        +tambah_menu(menu)
        +tampilkan_menu()
        +cari_kode(kode)
        +cari_menu(kata)
        +ubah_menu(kode, harga, stok)
        +hapus_menu(kode)
        +isi_keranjang(keranjang, kode, jumlah)
        +buat_pesanan(nama, keranjang)
        +lihat_pesanan()
        +cari_pesanan(id_pesanan)
        +total_pendapatan()
    }
    class MenuAplikasi {
        +kantin : ManajemenKantin
        +jalankan()
        +kelola_menu()
        +buat_pesanan()
        +lihat_pesanan()
        +cari_menu()
    }
    ManajemenKantin "1" o-- "*" MenuMakanan : daftar_menu
    ManajemenKantin "1" o-- "*" Pesanan : daftar_pesanan
    Pesanan ..> MenuMakanan : menyalin nama & harga
    MenuAplikasi --> ManajemenKantin : memanggil method
```
 
## Cara Menjalankan
 
Prasyarat: Python 3.8 atau lebih baru. Tidak perlu library tambahan.
 
```bash
git clone https://github.com/USERNAME-LEADER/kantin-jptk.git
cd kantin-jptk
python main.py          # menjalankan aplikasi
python uji_aplikasi.py  # menjalankan pengujian otomatis
```
 
Di Windows, jika perintah `python` tidak dikenali, gunakan `py`.
 
## Anggota dan Kontribusi
 
| Nama atau akun | Peran | File | Branch |
|---|---|---|---|
| ... | Leader | main.py, uji_aplikasi.py, README.md | main |
| ... | Dev 2 | menu_makanan.py, pesanan.py | feature/model |
| ... | Dev 3 | manajemen_kantin.py | feature/manajemen-data |
| ... | Dev 4 | menu.py | feature/menu |
 
## Ringkasan Pengujian
 
Hasil `python uji_aplikasi.py` dari 24 tes: ... lulus, ... gagal.
 
| Kelompok uji | Contoh skenario | Hasil |
|---|---|---|
| Tambah | Kode baru, kode ganda, harga nol, stok negatif | ... |
| Cari | Kode, sebagian nama dan menu yang tidak ada | ... |
| Ubah | Harga, stok dan penolakan stok negatif | ... |
| Hapus | Hapus menu yang ada dan yang tidak ada | ... |
| Pesanan | Total Rp42.000, stok berkurang, kode salah ditolak | ... |
 
Jalankan tiap modul class secara langsung untuk menguji bagian masing-masing.
 
## Alur Kolaborasi Git
 
1. Leader membuat repository, mengundang anggota, dan membuat kerangka `main.py`.
2. Dev 2, 3 dan 4 bekerja di branch masing-masing. Leader mengelola main.
3. Developer melakukan push lalu membuat Pull Request ke `main`. Leader melakukan code review dan merge.
4. Urutan merge: `feature/model`, lalu `feature/manajemen-data`, lalu `feature/menu`.
5. Simulasi merge conflict dilakukan di branch `latihan-konflik` agar `main` tetap aman.
6. Simulasi rollback menggunakan `git restore` dan `git restore --source=<commit-id>`.
