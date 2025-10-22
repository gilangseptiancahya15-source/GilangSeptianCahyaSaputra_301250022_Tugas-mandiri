# Program Simulasi Login
username_benar = "admin"
password_benar = "python"
maks_percobaan = 3

for percobaan in range(maks_percobaan):
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")
    
    if username == username_benar and password == password_benar:
        print("Login berhasil!")
        break
    else:
        print(f"Login gagal. Percobaan tersisa: {maks_percobaan - percobaan - 1}")
        if percobaan == maks_percobaan - 1:
            print("Anda telah mencapai batas maksimal percobaan. Akses ditolak.")
