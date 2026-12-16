# Developer 3
# File ini mengatur menu, pesanan pelanggan, dan pendapatan kantin.
from pesanan import Pesanan
from menu_makanan import MenuMakanan
 
# Setiap objek ManajemenKantin menyimpan daftar menu dan daftar pesanan.
class ManajemenKantin:
    # Menyiapkan tempat untuk menyimpan menu dan pesanan saat kantin dibuat.
    def __init__(self):
        # Tanda {} membuat dictionary kosong. Kode seperti "M01" menjadi kunci untuk mencari menu.
        self.daftar_menu = {}
        # Pesanan disimpan berdasarkan ID, misalnya "P001" untuk pesanan pertama.
        self.daftar_pesanan = {}
        self.nomor_pesanan = 1
 
    # Menambahkan menu baru. Hasilnya True jika berhasil dan False jika ditolak.
    def tambah_menu(self, menu):
        if menu.kode == "" or menu.nama == "":
            return False
        # Dua menu tidak boleh memakai kode yang sama.
        if menu.kode in self.daftar_menu:
            return False
        # Harga harus lebih dari nol. Stok boleh nol jika menu sedang habis.
        if menu.harga <= 0 or menu.stok < 0:
            return False
        self.daftar_menu[menu.kode] = menu
        return True
 
    # Mengambil semua menu dalam bentuk list agar bisa ditampilkan satu per satu.
    def tampilkan_menu(self):
        return list(self.daftar_menu.values())
 
    # Mencari satu menu berdasarkan kode. Jika kode tidak ditemukan, hasilnya None.
    def cari_kode(self, kode):
        kode = kode.strip().upper()
        return self.daftar_menu.get(kode)
 
    # Mencari menu berdasarkan kode lengkap atau sebagian nama menu.
    def cari_menu(self, kata):
        # lower() mengubah huruf menjadi kecil agar "TEH" dan "teh" dianggap sama.
        kata = kata.strip().lower()
        hasil = []
        for menu in self.daftar_menu.values():
            if kata == menu.kode.lower() or kata in menu.nama.lower():
                # Tambahkan setiap menu yang cocok ke daftar hasil pencarian.
                hasil.append(menu)
        return hasil
 
    # Mengubah harga dan stok setelah kode menu dan kedua nilai baru diperiksa.
    def ubah_menu(self, kode, harga, stok):
        menu = self.cari_kode(kode)
        if menu is None:
            return False
        if harga <= 0 or stok < 0:
            return False
        menu.harga = harga
        menu.stok = stok
        return True
    
    # Menghapus menu berdasarkan kode. Jika kodenya tidak ada, hasilnya False.
    def hapus_menu(self, kode):
            kode = kode.strip().upper()
            if kode in self.daftar_menu:
                del self.daftar_menu[kode]
                return True
            return False
    


    # Memasukkan pilihan pelanggan ke keranjang tanpa mengurangi stok kantin.
    def isi_keranjang(self, keranjang, kode, jumlah):
        kode = kode.strip().upper()
        menu = self.cari_kode(kode)
        if menu is None:
            return "Kode menu tidak tersedia."
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0."
 
        
        # Jika sudah ada 2 nasi dan pelanggan menambah 3, cek stok untuk 5 nasi.
        if kode in keranjang:
            jumlah = keranjang[kode] + jumlah
        if not menu.stok_cukup(jumlah):
            return "Stok tidak cukup."
 
        # Jumlah baru hanya disimpan jika stok cukup. Jika gagal, jumlah lama tetap.
        keranjang[kode] = jumlah
        return "OK"
 
    # Mengubah isi keranjang menjadi pesanan. Jika pesanan gagal, hasilnya None.
    def buat_pesanan(self, nama, keranjang):
        if nama.strip() == "" or len(keranjang) == 0:
            return None
 
        # Cek seluruh isi sebelum mengubah stok satu pun.
        pilihan = {}
        # items() memberi pasangan kode dan jumlah, misalnya "M01" dan 2.
        for kode, jumlah in keranjang.items():
            hasil = self.isi_keranjang(pilihan, kode, jumlah)
            # Jika satu pilihan saja salah, batalkan seluruh pesanan.
            if hasil != "OK":
                return None
 
        # zfill(3) mengubah teks "1" menjadi "001".
        nomor = str(self.nomor_pesanan).zfill(3)
        id_pesanan = "P" + nomor
        pesanan = Pesanan(id_pesanan, nama.strip())
 
        # Semua pilihan sudah diperiksa. Sekarang catat tiap menu dan kurangi stoknya.
        for kode, jumlah in pilihan.items():
            menu = self.daftar_menu[kode]
            pesanan.tambah_item(menu, jumlah)
            menu.kurangi_stok(jumlah)
 
        self.daftar_pesanan[id_pesanan] = pesanan
        # Naikkan nomor setelah pesanan tersimpan agar pesanan berikutnya mendapat ID baru.
        self.nomor_pesanan = self.nomor_pesanan + 1
        return pesanan
 
    # Mengambil daftar semua pesanan yang berhasil disimpan.
    def lihat_pesanan(self):
        return list(self.daftar_pesanan.values())
 
    # Mencari pesanan berdasarkan ID. Misalnya, " p001 " akan dicari sebagai "P001".
    def cari_pesanan(self, id_pesanan):
        return self.daftar_pesanan.get(id_pesanan.strip().upper())
 
    # Menjumlahkan total belanja dari semua pesanan untuk menghitung pendapatan kantin.
    def total_pendapatan(self):
        total = 0
        for pesanan in self.daftar_pesanan.values():
            total = total + pesanan.hitung_total()
        return total