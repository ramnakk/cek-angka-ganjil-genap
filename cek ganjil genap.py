while True:
    print("\n=============================")
    print("      MENU UTAMA PROGRAM     ")
    print("=============================")
    print("1. Cek Angka Ganjil / Genap")
    print("2. Kalkulator (Penjumlahan & Pengurangan)")
    print("3. Tentang Program")
    print("4. Keluar dari Aplikasi (Exit)")
    print("=============================")
    
    pilihan = input("Pilih menu (1/2/3/4): ")

    if pilihan == '1':
        while True:
            print("\n--- Fitur Cek Ganjil Genap ---")
            user_input = input("Masukkan angka (atau ketik 'kembali' untuk ke menu utama): ")
            
            if user_input.lower() == 'kembali':
                print("Kembali ke menu utama...")
                break
                
            try:
                angka = int(user_input)
                if angka % 2 == 0:
                    print(f"Hasil: Angka {angka} adalah bilangan GENAP.")
                else:
                    print(f"Hasil: Angka {angka} adalah bilangan GANJIL.")
            except ValueError:
                print("Error: Harap masukkan angka bulat atau ketik 'kembali'.")

    elif pilihan == '2':
        while True:
            print("\n--- Fitur Penjumlahan & Pengurangan ---")
            print("Pilih operasi:")
            print("a. Penjumlahan (+)")
            print("b. Pengurangan (-)")
            print("c. Kembali ke Menu Utama")
            
            opsi = input("Pilih operasi (a/b/c): ").lower()
            
            if opsi == 'c':
                print("Kembali ke menu utama...")
                break
                
            if opsi in ['a', 'b']:
                try:
                    angka1 = float(input("Masukkan angka pertama: "))
                    angka2 = float(input("Masukkan angka kedua: "))
                    
                    if opsi == 'a':
                        hasil = angka1 + angka2
                        print(f"Hasil: {angka1} + {angka2} = {hasil}")
                    elif opsi == 'b':
                        hasil = angka1 - angka2
                        print(f"Hasil: {angka1} - {angka2} = {hasil}")
                        
                except ValueError:
                    print("Error: Input harus berupa angka numerik!")
            else:
                print("Pilihan operasi tidak valid!")

    elif pilihan == '3':
        print("\n--- Tentang Program ---")
        print("Program ini mendukung multi-fitur interaktif.")
        print("Setiap sub-menu memiliki sistem kontrol keluar-masuk mandiri.")

    elif pilihan == '4':
        print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
        break

    else:
        print("\nPilihan tidak valid! Silakan pilih menu 1, 2, 3, atau 4.")
