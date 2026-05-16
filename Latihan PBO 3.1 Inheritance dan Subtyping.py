class Produk:
    """Kelas Induk (Parent Class)"""
    def __init__(self, id_produk, nama, harga, stok):
        self.id_produk = id_produk
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def kurangi_stok(self, jumlah):
        if self.stok >= jumlah:
            self.stok -= jumlah
            return True
        return False

    def tampilkan_info(self):
        return f"[{self.id_produk}] {self.nama:<20} | Harga: Rp{self.harga:>10,} | Stok: {self.stok}"
    
# 2. IMPLEMENTASI INHERITANCE (PEWARISAN)
# 'Laptop' mewarisi properti dan metode dari 'Produk'

class Laptop(Produk):
    """Kelas Turunan - Menambahkan spesifikasi hardware"""
    def __init__(self, id_produk, nama, harga, stok, prosesor, ram):
        # Menggunakan super() untuk memanggil atribut kelas induk 
        super().__init__(id_produk, nama, harga, stok)
        self.prosesor = prosesor
        self.ram = ram

    def tampilkan_info(self):
        # Memanfaatkan metode parent menggunakan super() [cite: 7, 8]
        info_induk = super().tampilkan_info()
        return f"{info_induk} | CPU: {self.prosesor}, RAM: {self.ram}GB"
        
# 3. IMPLEMENTASI INHERITANCE (PEWARISAN)
# 'Smartphone' mewarisi properti dan metode dari 'Produk'

class Smartphone(Produk):
    """Kelas Turunan - Menambahkan spesifikasi mobilitas"""
    def __init__(self, id_produk, nama, harga, stok, layar, baterai):
        super().__init__(id_produk, nama, harga, stok)
        self.layar = layar
        self.baterai = baterai

    def tampilkan_info(self):
        info_induk = super().tampilkan_info()
        return f"{info_induk} | Layar: {self.layar} inch, Baterai: {self.baterai}mAh"

class SistemInventaris:
    def __init__(self):
        self.daftar_produk = []

    def tambah_produk(self, produk: Produk):
        """
        Implementasi Subtyping: 
        Parameter menerima tipe 'Produk', tapi bisa diisi 'Laptop' atau 'Smartphone'. 
        """
        self.daftar_produk.append(produk)

    def lihat_semua_stok(self):
        print("\n--- DAFTAR INVENTARIS TOKO ---")
        for p in self.daftar_produk:
            print(p.tampilkan_info())

    def proses_penjualan(self, id_produk, jumlah):
        for p in self.daftar_produk:
            if p.id_produk == id_produk:
                if p.kurangi_stok(jumlah):
                    total = p.harga * jumlah
                    print(f"\n[SUKSES] Penjualan {p.nama} sebanyak {jumlah} unit.")
                    print(f"Total Bayar: Rp{total:,}")
                else:
                    print(f"\n[GAGAL] Stok {p.nama} tidak mencukupi!")
                return
        print("\n[ERROR] Produk tidak ditemukan.")

# --- PROGRAM UTAMA ---
if __name__ == "__main__":
    toko = SistemInventaris()

    # Membuat objek dari subclass [cite: 6, 7]
    lp1 = Laptop("L001", "MacBook Air", 18000000, 10, "M2", 8)
    lp2 = Laptop("L002", "ThinkPad X1", 22000000, 5, "i7 Gen 12", 16)
    sp1 = Smartphone("S001", "iPhone 15", 15000000, 20, 6.1, 3349)
    sp2 = Smartphone("S002", "iphone 14", 13000000, 8, "Apple A15 Bionic", 3279)

    # Memasukkan berbagai jenis produk ke dalam satu list (Subtyping) 
    toko.tambah_produk(lp1)
    toko.tambah_produk(lp2)
    toko.tambah_produk(sp1)
    toko.tambah_produk(sp2)

    # Menampilkan data
    toko.lihat_semua_stok()

    # Simulasi transaksi
    toko.proses_penjualan("L001", 2)
    toko.proses_penjualan("S002", 10) # Ini akan gagal karena stok hanya 8

    # Cek stok akhir
    toko.lihat_semua_stok()