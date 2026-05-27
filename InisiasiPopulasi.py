import random

# Fungsi untuk inisialisasi populasi
def inisialisasi_populasi(jumlah_individu, jumlah_gen):
    populasi = []
    for i in range (jumlah_populasi):
        # Membuat kromosom dengan biner secara acak
        kromosom = [random.randint(0, 1) for _ in range (jumlah_gen)]
        populasi.append(kromosom)
    return populasi

# Contoh Penggunaan
jumlah_populasi = 10 # Jumlah Individu dalam pupulasi
jumlah_gen = 5 # Jumlah barang (gen) dalam kromosom

populasi_awal = inisialisasi_populasi(jumlah_populasi, jumlah_gen)

# Menampilkan Populasi awal
print ("Populasi awal: ")
for idx, individu in enumerate(populasi_awal):
    print (f"Individu {idx+1} : {individu}")