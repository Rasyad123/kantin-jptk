# Developer 3
from pesanan import Pesanan
 
 
class ManajemenKantin:
    def __init__(self):
        self.daftar_menu = {}
        self.daftar_pesanan = {}
        self.nomor_pesanan = 1
 
    def tambah_menu(self, menu):
        if menu.kode == "" or menu.nama == "":
            return False
        if menu.kode in self.daftar_menu:
            return False
        if menu.harga <= 0 or menu.stok < 0:
            return False
        self.daftar_menu[menu.kode] = menu
        return True
 
    def tampilkan_menu(self):
        return list(self.daftar_menu.values())
 
    def cari_kode(self, kode):
        kode = kode.strip().upper()
        return self.daftar_menu.get(kode)
 
    def cari_menu(self, kata):
        kata = kata.strip().lower()
        hasil = []
        for menu in self.daftar_menu.values():
            if kata == menu.kode.lower() or kata in menu.nama.lower():
                hasil.append(menu)
        return hasil
 
    def ubah_menu(self, kode, harga, stok):
        menu = self.cari_kode(kode)
        if menu is None:
            return False
        if harga <= 0 or stok < 0:
            return False
        menu.harga = harga
        menu.stok = stok
        return True
    
    def hapus_menu(self, kode):
            kode = kode.strip().upper()
            if kode in self.daftar_menu:
                del self.daftar_menu[kode]
                return True
            return False
    


    # Bagian 2. Tambah pilihan tanpa mengurangi stok.
    def isi_keranjang(self, keranjang, kode, jumlah):
        kode = kode.strip().upper()
        menu = self.cari_kode(kode)
        if menu is None:
            return "Kode menu tidak tersedia."
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0."
 
        # Jika M01 sudah ada, jumlahkan dengan pilihan sebelumnya.
        if kode in keranjang:
            jumlah = keranjang[kode] + jumlah
        if not menu.stok_cukup(jumlah):
            return "Stok tidak cukup."
 
        keranjang[kode] = jumlah
        return "OK"
 
    def buat_pesanan(self, nama, keranjang):
        if nama.strip() == "" or len(keranjang) == 0:
            return None
 
        # Cek seluruh isi sebelum mengubah stok satu pun.
        pilihan = {}
        for kode, jumlah in keranjang.items():
            hasil = self.isi_keranjang(pilihan, kode, jumlah)
            if hasil != "OK":
                return None
 
        # zfill(3) mengubah teks "1" menjadi "001".
        nomor = str(self.nomor_pesanan).zfill(3)
        id_pesanan = "P" + nomor
        pesanan = Pesanan(id_pesanan, nama.strip())
 
        for kode, jumlah in pilihan.items():
            menu = self.daftar_menu[kode]
            pesanan.tambah_item(menu, jumlah)
            menu.kurangi_stok(jumlah)
 
        self.daftar_pesanan[id_pesanan] = pesanan
        self.nomor_pesanan = self.nomor_pesanan + 1
        return pesanan
 
    def lihat_pesanan(self):
        return list(self.daftar_pesanan.values())
 
    def cari_pesanan(self, id_pesanan):
        return self.daftar_pesanan.get(id_pesanan.strip().upper())
 
    def total_pendapatan(self):
        total = 0
        for pesanan in self.daftar_pesanan.values():
            total = total + pesanan.hitung_total()
        return total
 
 
if __name__ == "__main__":
    from menu_makanan import MenuMakanan
 
    kantin = ManajemenKantin()
    nasi = MenuMakanan("M01", "Nasi Goreng", 15000, 10)
    teh = MenuMakanan("D01", "Es Teh Manis", 4000, 20)
    print("Tambah M01:", kantin.tambah_menu(nasi))
    print("Tambah D01:", kantin.tambah_menu(teh))
    print("Tambah M01 lagi:", kantin.tambah_menu(nasi))
    print("Cari soto:", kantin.cari_menu("soto"))
    print("Ubah stok -5:", kantin.ubah_menu("M01", 15000, -5))
 
    keranjang = {"M01": 2, "D01": 3}
    pesanan = kantin.buat_pesanan("Budi", keranjang)
    print("Total:", pesanan.hitung_total())
    print("Stok M01:", nasi.stok)
    print("Pesan 100 teh:", kantin.buat_pesanan("Ani", {"D01": 100}))
    print("Kode salah:", kantin.buat_pesanan("Ani", {"X99": 1}))
    print("Hapus D01:", kantin.hapus_menu("D01"))


 
   