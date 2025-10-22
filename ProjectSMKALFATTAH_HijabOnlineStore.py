import os
import sys

DAFTAR_PRODUK = [
    {"id": 1, "nama": "Paris Jadul", "harga": 17000},
    {"id": 2, "nama": "Paris Jadul Premium", "harga": 20000},
    {"id": 3, "nama": "Pashmina Jersey", "harga": 30000},
    {"id": 4, "nama": "Pashmina Instan", "harga": 28000},
    {"id": 5, "nama": "Pashmina Oval", "harga": 30000},
    {"id": 6, "nama": "Bella Square", "harga": 16000},
    {"id": 7, "nama": "Hijab Sport", "harga": 24000},
    {"id": 8, "nama": "Pashmina Shawl", "harga": 26000},
    {"id": 9, "nama": "Pashmina Ceruty", "harga": 25000},
    {"id": 10, "nama": "Pashmina Crinkle", "harga": 17000}
]

keranjang_belanja = []


def bersihkan_layar():
    """Membersihkan tampilan konsol (untuk tampilan yang lebih rapi)."""
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_produk():
    """Menampilkan daftar produk yang tersedia."""
    print("=========================================")
    print("            PINA STORE           ")
    print("=========================================")
    print("| ID | Nama Produk      | Harga (Rp)   |")
    print("-----------------------------------------")
    for produk in DAFTAR_PRODUK:
        print(f"| {produk['id']:<2} | {produk['nama']:<16} | {produk['harga']:<11,} |")
    print("-----------------------------------------")

def tambah_ke_keranjang():
    """Meminta input ID produk dan menambahkannya ke keranjang."""
    tampilkan_produk()
    
    while True:
        try:
            id_produk = input("\nMasukkan ID produk yang ingin dibeli (atau 'batal' untuk kembali): ").strip().lower()
            
            if id_produk == 'batal':
                return 

            id_produk = int(id_produk)
            
            produk_ditemukan = None
            for produk in DAFTAR_PRODUK:
                if produk['id'] == id_produk:
                    produk_ditemukan = produk
                    break
            
            if produk_ditemukan:
                keranjang_belanja.append(produk_ditemukan)
                print(f"Produk '{produk_ditemukan['nama']}' berhasil ditambahkan ke keranjang!")
                break
            else:
                print("ID produk tidak valid. Silakan coba lagi.")
        except ValueError:
            print("Input tidak valid. Masukkan angka untuk ID atau 'batal'.")

def tampilkan_keranjang():
    """Menampilkan isi keranjang belanja dan total harga."""
    bersihkan_layar()
    print("=========================================")
    print("            KERANJANG BELANJA            ")
    print("=========================================")
    
    if not keranjang_belanja:
        print("\nKeranjang Anda kosong. Mari berbelanja!")
        print("=========================================")
        return

    total_harga = 0
    
    for i, item in enumerate(keranjang_belanja):
        harga = item['harga']
        total_harga += harga
        print(f"| {i+1:<2}. | {item['nama']:<16} | Rp {harga:<10,} |")

    print("-----------------------------------------")
    print(f"| TOTAL HARGA KESELURUHAN: Rp {total_harga:<8,} |")
    print("=========================================")

def proses_checkout():
    """Menyelesaikan proses pembelian dan mereset keranjang."""
    bersihkan_layar()
    tampilkan_keranjang()
    
    if not keranjang_belanja:
        input("\nTekan ENTER untuk kembali ke menu utama...")
        return

    total_akhir = sum(item['harga'] for item in keranjang_belanja)
    print("\n--- PROSES CHECKOUT ---")
    print(f"Total yang harus dibayar: Rp {total_akhir:,}")
    
    konfirmasi = input("Apakah Anda yakin untuk melanjutkan pembayaran? (ya/tidak): ").strip().lower()

    if konfirmasi == 'ya':
        keranjang_belanja.clear()
        print("\nPembayaran berhasil! Terima kasih telah berbelanja.")
        print("Keranjang Anda telah dikosongkan.")
    else:
        print("\nPembayaran dibatalkan. Anda dapat melanjutkan belanja.")
        
    input("\nTekan ENTER untuk kembali ke menu utama...")

def tampilkan_menu():
    """Menampilkan opsi menu utama."""
    bersihkan_layar()
    print("=========================================")
    print("      SELAMAT DATANG DI PINA STORE      ")
    print("=========================================")
    print("1. Lihat Produk")
    print("2. Tambah ke Keranjang")
    print("3. Lihat Keranjang & Total")
    print("4. Checkout & Bayar")
    print("5. Keluar")
    print("=========================================")
    

def main():
    """Fungsi utama untuk menjalankan loop program toko online."""
    while True:
        tampilkan_menu()
        
        pilihan = input("Masukkan pilihan Anda (1-5): ").strip()
        
        if pilihan == '1':
            bersihkan_layar()
            tampilkan_produk()
            input("\nTekan ENTER untuk kembali ke menu utama...")
        elif pilihan == '2':
            bersihkan_layar()
            tambah_ke_keranjang()
        elif pilihan == '3':
            tampilkan_keranjang()
            input("\nTekan ENTER untuk kembali ke menu utama...")
        elif pilihan == '4':
            proses_checkout()
        elif pilihan == '5':
            print("\nTerima kasih telah berkunjung! Sampai jumpa.")
            sys.exit()
        else:
            print(" Pilihan tidak valid. Silakan masukkan angka 1 sampai 5.")
            input("\nTekan ENTER untuk melanjutkan...")

if __name__ == "__main__":
    main()