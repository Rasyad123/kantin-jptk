from menu_makanan import MenuMakanan, format_rupiah
 
 #ppppp
class MenuAplikasi:
    def __init__(self, kantin):
        self.kantin = kantin   # objek ManajemenKantin
 
    # ===================== BANTUAN INPUT =====================
 
    def input_angka(self, teks):
        # Ulangi sampai input bisa diubah menjadi bilangan bulat.
        while True:
            data = input(teks).strip()
            try:
                return int(data)
            except ValueError:
                print("Masukkan bilangan bulat.")
 
    def input_teks(self, teks):
        while True:
            data = input(teks).strip()
            if data != "":
                return data
            print("Input tidak boleh kosong.")
 
    def jalankan(self):
        while True:
            print()
            print("=== APLIKASI PEMESANAN KANTIN ===")
            print("1. Kelola Menu")
            print("2. Buat Pesanan")
            print("3. Lihat Pesanan")
            print("4. Cari Menu")
            print("0. Keluar")
            pilihan = input("Pilih menu: ").strip()
 
            if pilihan == "1":
                self.kelola_menu()
            elif pilihan == "2":
                self.buat_pesanan()
            elif pilihan == "3":
                self.lihat_pesanan()
            elif pilihan == "4":
                self.cari_menu()
            elif pilihan == "0":
                print("Terima kasih, program selesai.")
                break
            else:
                print("Pilihan tidak valid.")
 
    # ======================= KELOLA MENU =======================
 
    def kelola_menu(self):
        while True:
            print()
            print("--- KELOLA MENU ---")
            print("1. Tambah Menu")
            print("2. Tampilkan Daftar Menu")
            print("3. Ubah Harga / Stok")
            print("4. Hapus Menu")
            print("0. Kembali")
            pilihan = input("Pilih: ").strip()
 
            if pilihan == "1":
                self.tambah_menu()
            elif pilihan == "2":
                self.tampilkan_daftar_menu()
            elif pilihan == "3":
                self.ubah_menu()
            elif pilihan == "4":
                self.hapus_menu()
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid.")
 
    def tampilkan_daftar_menu(self):
        daftar = self.kantin.tampilkan_menu()
        if len(daftar) == 0:
            print("Belum ada menu.")
        for menu in daftar:
            print(menu.tampilkan_info())
 
    def tambah_menu(self):
        kode = self.input_teks("Kode menu: ")
        nama = self.input_teks("Nama menu: ")
        harga = self.input_angka("Harga: ")
        stok = self.input_angka("Stok: ")
        menu = MenuMakanan(kode, nama, harga, stok)
        if self.kantin.tambah_menu(menu):
            print("Menu berhasil ditambahkan.")
        elif self.kantin.cari_kode(kode) is not None:
            print("Kode sudah terdaftar.")
        else:
            print("Harga harus positif dan stok tidak boleh negatif.")
 
    def ubah_menu(self):
        kode = self.input_teks("Kode menu: ")
        menu = self.kantin.cari_kode(kode)
        if menu is None:
            print("Menu tidak ditemukan.")
            return
 
        # Nilai yang tidak diedit tetap memakai data lama.
        print(menu.tampilkan_info())
        harga = menu.harga
        stok = menu.stok
        pilihan = input("1. Harga  2. Stok  3. Keduanya: ")
        if pilihan == "1":
            harga = self.input_angka("Harga baru: ")
        elif pilihan == "2":
            stok = self.input_angka("Stok baru: ")
        elif pilihan == "3":
            harga = self.input_angka("Harga baru: ")
            stok = self.input_angka("Stok baru: ")
        else:
            print("Pilihan tidak valid.")
            return
 
        if self.kantin.ubah_menu(kode, harga, stok):
            print("Menu berhasil diubah.")
        else:
            print("Harga harus positif dan stok tidak boleh negatif.")
 
    def hapus_menu(self):
        kode = self.input_teks("Kode menu: ")
        menu = self.kantin.cari_kode(kode)
        if menu is None:
            print("Menu tidak ditemukan.")
            return
        print(menu.tampilkan_info())
        yakin = input("Hapus menu ini? (y/n): ")
        if yakin.lower() == "y":
            self.kantin.hapus_menu(kode)
            print("Menu berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")




    def buat_pesanan(self):
        if len(self.kantin.tampilkan_menu()) == 0:
            print("Belum ada menu.")
            return
        self.tampilkan_daftar_menu()
        nama = self.input_teks("Nama pelanggan: ")
        keranjang = {}
 
        while True:
            kode = input("Kode menu (Enter untuk selesai): ").strip()
            if kode == "":
                break
            jumlah = self.input_angka("Jumlah: ")
            hasil = self.kantin.isi_keranjang(keranjang, kode, jumlah)
            if hasil == "OK":
                print("Item masuk keranjang.")
            else:
                print(hasil)
 
        if len(keranjang) == 0:
            print("Keranjang kosong. Pesanan dibatalkan.")
            return
 
        pesanan = self.kantin.buat_pesanan(nama, keranjang)
        if pesanan is None:
            print("Pesanan gagal. Periksa stok dan kode menu.")
        else:
            pesanan.tampilkan_struk()
 
    def lihat_pesanan(self):
        daftar = self.kantin.lihat_pesanan()
        if len(daftar) == 0:
            print("Belum ada pesanan.")
            return
        for pesanan in daftar:
            print(pesanan.tampilkan_info())
        total = self.kantin.total_pendapatan()
        print("Total pendapatan:", format_rupiah(total))
 
        nomor = input("ID untuk lihat struk (Enter untuk kembali): ")
        if nomor == "":
            return
        pesanan = self.kantin.cari_pesanan(nomor)
        if pesanan is None:
            print("ID pesanan tidak ditemukan.")
        else:
            pesanan.tampilkan_struk()
 
    def cari_menu(self):
        kata = self.input_teks("Kode atau nama: ")
        hasil = self.kantin.cari_menu(kata)
        if len(hasil) == 0:
            print("Menu tidak ditemukan.")
        for menu in hasil:
            print(menu.tampilkan_info())
 
 
if __name__ == "__main__":
    from manajemen_kantin import ManajemenKantin
 
    kantin = ManajemenKantin()
    kantin.tambah_menu(MenuMakanan("M01", "Nasi Goreng", 15000, 5))
    aplikasi = MenuAplikasi(kantin)
    aplikasi.jalankan()
