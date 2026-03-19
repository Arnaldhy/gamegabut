import random
import sys

def number_guessing_game():
    """
    Fungsi utama untuk menjalankan permainan tebak angka.
    """
    print("---------------------------------------")
    print("👋 Selamat datang di Permainan Tebak Angka! 👋")
    print("---------------------------------------")
    print("Aturan main: Saya akan memilih angka rahasia antara 1 sampai 100.")
    print("Tugas Anda adalah menebak angka itu dalam maksimal 7 kali percobaan.")
    
    # 1. Menentukan angka rahasia
    try:
        angka_rahasia = random.randint(1, 100)
    except ValueError as e:
        print(f"Terjadi kesalahan saat memilih angka rahasia: {e}")
        sys.exit()

    percobaan_maksimal = 7
    percobaan_saat_ini = 0
    
    # 2. Perulangan utama permainan
    while percobaan_saat_ini < percobaan_maksimal:
        percobaan_saat_ini += 1
        
        # Memberikan informasi sisa percobaan
        sisa_percobaan = percobaan_maksimal - percobaan_saat_ini
        print(f"\n--- Percobaan ke-{percobaan_saat_ini} (Sisa: {sisa_percobaan}) ---")

        # 3. Menerima tebakan dari pemain
        try:
            tebakan = int(input("Masukkan tebakan Anda (antara 1 dan 100): "))
        except ValueError:
            print("❌ Input tidak valid. Harap masukkan bilangan bulat.")
            continue # Lanjut ke iterasi berikutnya tanpa menghitung percobaan
        
        # Memastikan tebakan dalam batas yang valid
        if not (1 <= tebakan <= 100):
            print("❗ Angka harus antara 1 dan 100. Coba lagi.")
            continue # Lanjut ke iterasi berikutnya tanpa menghitung percobaan
            
        # 4. Memeriksa tebakan
        if tebakan < angka_rahasia:
            print("⬆️ Terlalu rendah! Coba angka yang lebih besar.")
        elif tebakan > angka_rahasia:
            print("⬇️ Terlalu tinggi! Coba angka yang lebih kecil.")
        else:
            # 5. Jika tebakan benar (menang)
            print("-----------------------------------------------------")
            print(f"🥳 SELAMAT! Anda berhasil menebak angka rahasia ({angka_rahasia}) dalam {percobaan_saat_ini} kali percobaan!")
            print("-----------------------------------------------------")
            return # Mengakhiri fungsi/permainan

    # 6. Jika percobaan habis (kalah)
    print("-----------------------------------------------------")
    print(f"😭 MAAF, Anda kehabisan {percobaan_maksimal} kali percobaan.")
    print(f"Angka rahasia sebenarnya adalah: {angka_rahasia}.")
    print("-----------------------------------------------------")

# Menjalankan permainan
if __name__ == "__main__":
    number_guessing_game()