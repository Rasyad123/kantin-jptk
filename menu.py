from menu_makanan import MenuMakanan, format_rupiah


class MenuAplikasi:
    def __init__(self, kantin):
        self.kantin = kantin  # objek ManajemenKantin

    # BANTUAN INPUT 
    def input_angka(self, teks):
        """Meminta bilangan bulat. Jika salah ketik, input diminta ulang."""
        while True:
            data = input(teks).strip()
            try:
                return int(data)
            except ValueError:
                print("  [!] Input harus berupa angka bulat, coba lagi.")

    def input_teks(self, teks):
        """Meminta teks yang tidak boleh kosong."""
        while True:
            data = input(teks).strip()
            if data != "":
                return data
            print("  [!] Input tidak boleh kosong.")

    def tampilkan_hasil(self, berhasil, pesan):
        if berhasil:
            print("  [OK]", pesan)
        else:
            print("  [!]", pesan)

    # MENU UTAMA 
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
                print("  [!] Pilihan tidak valid.")

    # KELOLA MENU 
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
                print("  [!] Pilihan tidak valid.")

    def tampilkan_daftar_menu(self):
        daftar = self.kantin.tampilkan_menu()
        if len(daftar) == 0:
            print("  Belum ada menu.")
            return
        print()
        print(f"{'KODE':<5} | {'NAMA':<20} | {'HARGA':>10} | STOK")
        print("-" * 52)
        for menu in daftar:
            print(menu.tampilkan_info())

    def tambah_menu(self):
        kode = self.input_teks("Kode menu   : ")
        nama = self.input_teks("Nama menu   : ")
        harga = self.input_angka("Harga (Rp)  : ")
        stok = self.input_angka("Stok awal   : ")
        menu_baru = MenuMakanan(kode, nama, harga, stok)
        berhasil, pesan = self.kantin.tambah_menu(menu_baru)
        self.tampilkan_hasil(berhasil, pesan)

    def ubah_menu(self):
        kode = self.input_teks("Kode menu yang diubah: ")
        menu = self.kantin.cari_kode(kode)
        if menu is None:
            print("  [!] Kode menu tidak ditemukan.")
            return
        print("  Data saat ini:", menu.tampilkan_info())
        print("  1. Ubah harga   2. Ubah stok   3. Ubah keduanya")
        pilihan = input("  Pilih: ").strip()
        if pilihan not in ("1", "2", "3"):
            print("  [!] Pilihan tidak valid.")
            return
        harga_baru = None
        stok_baru = None
        if pilihan in ("1", "3"):
            harga_baru = self.input_angka("  Harga baru : ")
        if pilihan in ("2", "3"):
            stok_baru = self.input_angka("  Stok baru  : ")
        berhasil, pesan = self.kantin.ubah_menu(kode, harga_baru, stok_baru)
        self.tampilkan_hasil(berhasil, pesan)

    def hapus_menu(self):
        kode = self.input_teks("Kode menu yang dihapus: ")
        menu = self.kantin.cari_kode(kode)
        if menu is None:
            print("  [!] Kode menu tidak ditemukan.")
            return
        yakin = input(f"  Yakin hapus {menu.nama}? (y/n): ").strip().lower()
        if yakin != "y":
            print("  Penghapusan dibatalkan.")
            return
        berhasil, pesan = self.kantin.hapus_menu(kode)
        self.tampilkan_hasil(berhasil, pesan)

    # PESANAN 
    def buat_pesanan(self):
        if len(self.kantin.tampilkan_menu()) == 0:
            print("  [!] Belum ada menu. Tambahkan menu terlebih dahulu.")
            return
        self.tampilkan_daftar_menu()
        print()
        nama = self.input_teks("Nama pelanggan: ")
        keranjang = {}  # kode menu -> jumlah
        print("Masukkan item pesanan. Kosongkan kode + Enter jika selesai.")
        while True:
            kode = input("  Kode menu : ").strip().upper()
            if kode == "":
                break
            jumlah = self.input_angka("  Jumlah    : ")
            berhasil, pesan = self.kantin.validasi_item(kode, jumlah, keranjang)
            if berhasil:
                keranjang[kode] = keranjang.get(kode, 0) + jumlah
                menu = self.kantin.cari_kode(kode)
                print(f"  + {jumlah} x {menu.nama} masuk keranjang.")
            else:
                print("  [!]", pesan)

        if len(keranjang) == 0:
            print("  Pesanan dibatalkan karena keranjang kosong.")
            return

        berhasil, hasil = self.kantin.buat_pesanan(nama, keranjang)
        if berhasil:
            print()
            print(hasil.tampilkan_struk())
        else:
            print("  [!]", hasil)

    def lihat_pesanan(self):
        daftar = self.kantin.lihat_pesanan()
        if len(daftar) == 0:
            print("  Belum ada pesanan.")
            return
        print()
        print("--- DAFTAR PESANAN ---")
        for pesanan in daftar:
            print(pesanan.tampilkan_info())
        print("-" * 46)
        print("Total pendapatan:", format_rupiah(self.kantin.total_pendapatan()))

        id_pesanan = input("ID pesanan untuk lihat struk (Enter = kembali): ").strip()
        if id_pesanan == "":
            return
        pesanan = self.kantin.cari_pesanan(id_pesanan)
        if pesanan is None:
            print("  [!] ID pesanan tidak ditemukan.")
        else:
            print(pesanan.tampilkan_struk())

    def cari_menu(self):
        kata_kunci = self.input_teks("Masukkan kode atau nama menu: ")
        hasil = self.kantin.cari_menu(kata_kunci)
        if len(hasil) == 0:
            print("  Menu tidak ditemukan.")
            return
        print(f"  Ditemukan {len(hasil)} menu:")
        for menu in hasil:
            print("  " + menu.tampilkan_info())


if __name__ == "__main__":
    # Pengujian mandiri. Jalankan dengan: python menu.py
    # (butuh manajemen_kantin.py, jadi jalankan setelah sinkron dengan main)
    from manajemen_kantin import ManajemenKantin

    kantin = ManajemenKantin()
    kantin.tambah_menu(MenuMakanan("M01", "Nasi Goreng", 15000, 5))
    MenuAplikasi(kantin).jalankan()