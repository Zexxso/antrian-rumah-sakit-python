# Daftar poli yang tersedia
daftar_poli = ["Umum", "Gigi", "Anak", "Penyakit Dalam"]

# Membuat dictionary berisi antrean terpisah untuk masing-masing poli
# Formatnya nanti akan menjadi: {"Umum": [], "Gigi": [], "Anak": [], ...}
antrean_poli = {}
for poli in daftar_poli:
    antrean_poli[poli] = []

print("Selamat datang di Sistem Antrean RS Sehat Selalu!")

while True:
    print("\n" + "="*35)
    print("📋 MENU ANTREAN RUMAH SAKIT")
    print("="*35)
    print("1. Daftar Pasien Baru")
    print("2. Panggil Pasien")
    print("3. Cek Status Antrean per Poli")
    print("4. Keluar Program")
    print("="*35)
    
    pilihan = input("Pilih menu (1/2/3/4): ")
    
    # ---------------------------------------------------------
    # MENU 1: PENDAFTARAN PASIEN
    # ---------------------------------------------------------
    if pilihan == '1':
        print("\n--- PENDAFTARAN ---")
        
        while True:
            nama_input = input("Masukkan Nama Pasien : ").strip()
            if nama_input == "":
                print("⚠️ Peringatan: Nama pasien tidak boleh kosong!")
            else:
                break
                
        print("\n--- PILIHAN POLI ---")
        for i, poli in enumerate(daftar_poli, 1):
            print(f"{i}. Poli {poli}")
            
        while True:
            pilihan_poli = input(f"Pilih Nomor Poli (1-{len(daftar_poli)}): ").strip()
            if pilihan_poli.isdigit() and 1 <= int(pilihan_poli) <= len(daftar_poli):
                poli_input = daftar_poli[int(pilihan_poli) - 1]
                break
            else:
                print(f"⚠️ Peringatan: Masukkan angka 1 sampai {len(daftar_poli)}.")
        
        # Memasukkan nama pasien langsung ke dalam laci (list) poli yang dipilih
        antrean_poli[poli_input].append(nama_input)
        print(f"\n✅ Berhasil! Pasien '{nama_input}' masuk ke antrean Poli {poli_input}.")
        
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    # ---------------------------------------------------------
    # MENU 2: PANGGILAN PASIEN (HARUS MILIH POLI MANA YG MANGGIL)
    # ---------------------------------------------------------
    elif pilihan == '2':
        print("\n--- PANGGILAN PASIEN ---")
        print("Pilih Poli yang akan memanggil pasien:")
        for i, poli in enumerate(daftar_poli, 1):
            print(f"{i}. Poli {poli}")
            
        while True:
            pilih_panggil = input(f"Pilih Nomor Poli (1-{len(daftar_poli)}): ").strip()
            if pilih_panggil.isdigit() and 1 <= int(pilih_panggil) <= len(daftar_poli):
                poli_panggil = daftar_poli[int(pilih_panggil) - 1]
                break
            else:
                print("⚠️ Pilihan tidak valid!")
        
        # Mengecek apakah ada orang di dalam list poli yang dipilih
        if len(antrean_poli[poli_panggil]) > 0:
            pasien_dipanggil = antrean_poli[poli_panggil].pop(0)
            print(f"\n📢 PANGGILAN: Harap pasien a.n. **{pasien_dipanggil}** segera menuju Poli {poli_panggil}.")
        else:
            print(f"\n⚠️ Saat ini tidak ada pasien yang menunggu di Poli {poli_panggil}.")
            
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    # ---------------------------------------------------------
    # MENU 3: STATUS ANTREAN (DITAMPILKAN PER POLI)
    # ---------------------------------------------------------
    elif pilihan == '3':
        print("\n--- STATUS ANTREAN PER POLI ---")
        total_semua = 0
        
        # Looping untuk membuka dan mengecek isi setiap poli satu per satu
        for poli in daftar_poli:
            jumlah_pasien = len(antrean_poli[poli])
            total_semua += jumlah_pasien
            
            print(f"\n🏥 Poli {poli} (Sisa: {jumlah_pasien} orang)")
            
            if jumlah_pasien > 0:
                for urutan, nama in enumerate(antrean_poli[poli], 1):
                    print(f"   {urutan}. {nama}")
            else:
                print("   - Kosong -")
                
        print(f"\n👥 Total seluruh pasien menunggu: {total_semua} orang")
            
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    # ---------------------------------------------------------
    # MENU 4: KELUAR
    # ---------------------------------------------------------
    elif pilihan == '4':
        print("\nTerima kasih telah menggunakan sistem antrean. Program ditutup! 👋")
        break

    else:
        print("\n❌ Pilihan tidak valid! Silakan ketik angka 1, 2, 3, atau 4.")
        input("\n[Tekan Enter untuk mencoba lagi...]")
