antrean_pasien = []

# Kita bisa menambahkan atau mengurangi daftar poli di sini
daftar_poli = ["Umum", "Gigi", "Anak", "Penyakit Dalam"]

print("Selamat datang di Sistem Antrean RS Sehat Selalu!")

while True:
    print("\n" + "="*35)
    print("📋 MENU ANTREAN RUMAH SAKIT")
    print("="*35)
    print("1. Daftar Pasien Baru (Enqueue)")
    print("2. Panggil Pasien Terdepan (Dequeue)")
    print("3. Cek Status Antrean (Size & Peek)")
    print("4. Keluar Program")
    print("="*35)
    
    pilihan = input("Pilih menu (1/2/3/4): ")
    
    if pilihan == '1':
        print("\n--- PENDAFTARAN ---")
        
        # Validasi Input Nama
        while True:
            nama_input = input("Masukkan Nama Pasien : ").strip()
            if nama_input == "":
                print("⚠️ Peringatan: Nama pasien tidak boleh kosong! Silakan isi kembali.")
            else:
                break
                
        # Validasi Input Poli (Pilihan Ganda)
        print("\n--- PILIHAN POLI ---")
        for i, poli in enumerate(daftar_poli, 1):
            print(f"{i}. Poli {poli}")
            
        while True:
            pilihan_poli = input(f"Pilih Nomor Poli (1-{len(daftar_poli)}): ").strip()
            
            # Mengecek apakah input berupa angka dan ada di dalam rentang pilihan
            if pilihan_poli.isdigit() and 1 <= int(pilihan_poli) <= len(daftar_poli):
                # Mengambil nama poli dari daftar (indeks dikurangi 1 karena list dimulai dari 0)
                poli_input = daftar_poli[int(pilihan_poli) - 1]
                break
            else:
                print(f"⚠️ Peringatan: Pilihan tidak valid! Silakan masukkan angka 1 sampai {len(daftar_poli)}.")
        
        antrean_pasien.append({"nama": nama_input, "poli": poli_input})
        print(f"\n✅ Berhasil! Pasien '{nama_input}' masuk ke dalam antrean Poli {poli_input}.")
        
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    elif pilihan == '2':
        print("\n--- PANGGILAN ---")
        if len(antrean_pasien) > 0:
            pasien_dipanggil = antrean_pasien.pop(0)
            print(f"📢 PANGGILAN: Harap pasien a.n. **{pasien_dipanggil['nama']}** segera menuju Poli {pasien_dipanggil['poli']}.")
        else:
            print("⚠️ Gagal memanggil: Saat ini tidak ada pasien di ruang tunggu.")
            
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    elif pilihan == '3':
        print("\n--- STATUS ANTREAN ---")
        jumlah = len(antrean_pasien)
        print(f"👥 Sisa pasien menunggu: {jumlah} orang")
        
        if jumlah > 0:
            pasien_depan = antrean_pasien[0]
            print(f"Pasien berikutnya yang akan dipanggil: {pasien_depan['nama']}")
            
            print("\nDaftar Urutan:")
            urutan = 1
            for pasien in antrean_pasien:
                print(f"  {urutan}. {pasien['nama']} - Poli {pasien['poli']}")
                urutan += 1
        else:
            print("Ruang tunggu kosong.")
            
        input("\n[Tekan Enter untuk kembali ke menu utama...]")

    elif pilihan == '4':
        print("\nTerima kasih telah menggunakan sistem antrean. Program ditutup! 👋")
        break

    else:
        print("\n❌ Pilihan tidak valid! Silakan ketik angka 1, 2, 3, atau 4.")
        input("\n[Tekan Enter untuk mencoba lagi...]")