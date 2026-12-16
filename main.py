from menu_makanan import MenuMakanan
from manajemen_kantin import ManajemenKantin
from menu import MenuAplikasi
 
 
def isi_data_contoh(kantin):
    kantin.tambah_menu(MenuMakanan("M01", "Nasi Goreng", 15000, 20))
    kantin.tambah_menu(MenuMakanan("M02", "Mie Ayam", 13000, 15))
    kantin.tambah_menu(MenuMakanan("M03", "Ayam Geprek", 17000, 10))
    kantin.tambah_menu(MenuMakanan("D01", "Es Teh Manis", 4000, 30))
    kantin.tambah_menu(MenuMakanan("D02", "Jus Alpukat", 10000, 8))
 
 
def main():
    kantin = ManajemenKantin()
    isi_data_contoh(kantin)
    aplikasi = MenuAplikasi(kantin)
    aplikasi.jalankan()

main()
