# Data barang (nama, harga, bobot)
from InisiasiPopulasi import populasi_awal
barang = [
    ("barang1", 60, 10),
    ("barang2", 100, 20),
    ("barang3", 120, 30),
    ("barang4", 90, 25),
    ("barang5", 70, 15)
]

kapasitas_tas = 50 # Kapasitas maksimum tas

def hitung_fitness(kromosom, barang, kapasitas_tas):
    total_harga = 0
    total_bobot = 0

    for i in range (len(kromosom)):
        if kromosom[i] == 1:
            total_harga += barang [i][1]
            total_bobot += barang[i][2]
    if total_bobot > kapasitas_tas:
        return 0 #Penalti jika melebihi kapasitas
    else:
        return total_harga

# Definisi contoh populasi awal
populasi_awal = [
    [1, 0, 1, 0, 1],
    [0, 1, 0, 1, 0],
    [1, 1, 0, 0, 1],
]

# Contoh Penggunaan
fitness_populasi = [hitung_fitness(individu, barang, kapasitas_tas) for individu in populasi_awal]

print("\nNilai Fitnes: ")
for idx, fitness in enumerate(fitness_populasi):
    print(f"Individu {idx+1}: {fitness}")
