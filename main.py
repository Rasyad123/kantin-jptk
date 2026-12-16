# Ambil data class dari file lain
from menu_makanan import MenuMakanan
from manajemen_kantin import ManajemenKantin
from menu import MenuAplikasi
 
# Fungsi untuk mengisi data contoh
def isi_data_contoh(kantin):
    kantin.tambah_menu(MenuMakanan("M01", "Nasi Goreng", 15000, 20))
    kantin.tambah_menu(MenuMakanan("M02", "Mie Ayam", 13000, 15))
    kantin.tambah_menu(MenuMakanan("M03", "Ayam Geprek", 17000, 10))
    kantin.tambah_menu(MenuMakanan("D01", "Es Teh Manis", 4000, 30))
    kantin.tambah_menu(MenuMakanan("D02", "Jus Alpukat", 10000, 8))
 
# Fungsi utama untuk menjalankan aplikasi
def main():
    #membuat variabel ManajemenKantin 
    kantin = ManajemenKantin()
    #mengisi data contoh ke dalam kantin
    isi_data_contoh(kantin)
    #membuat variabel MenuAplikasi dengan kantin sebagai parameter
    aplikasi = MenuAplikasi(kantin)
    # menjalankan aplikasi
    aplikasi.jalankan()

# memangil fungsi main() untuk menjalankan aplikasi
main()
