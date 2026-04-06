# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Membuat Variabel Fuzzy
barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1000), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 10000), 'profit')
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

# Himpunan fuzzy untuk barang_terjual
barang_terjual['rendah'] = fuzz.trimf(barang_terjual.universe, [0, 0, 40])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['tinggi'] = fuzz.trimf(barang_terjual.universe, [60, 100, 100])

# Himpunan fuzzy untuk permintaan
permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [0, 200, 300])

# Himpunan fuzzy untuk harga
harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 40000])
harga['sedang'] = fuzz.trimf(harga.universe, [0, 30000, 80000])
harga['mahal'] = fuzz.trimf(harga.universe, [60000, 100000, 100000])

# Himpunan fuzzy untuk profit
profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

# Himpunan fuzzy untuk stok
stok['sedang'] = fuzz.trimf(stok.universe, [100, 500, 900])
stok['banyak'] = fuzz.trimf(stok.universe, [600, 1000, 1000])

# Membuat aturan fuzzy
rule1 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# Membuat inference engine dan sistem fuzzy
engine= ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system= ctrl.ControlSystemSimulation(engine)
system.input['barang_terjual'] = 80
system.input['permintaan'] = 255
system.input['harga'] = 25000
system.input['profit'] = 3500000

# Proses perhitungan fuzzy
system.compute()

# Menampilkan output dan grafik
hasil_stok=system.output['stok']
stok.view(sim=system)
print(f"barang_terjual = 80")
print(f"permintaan = 255")
print(f"harga = 25000")
print(f"profit = 3500000")
print(f"Hasil stok makanan adalah: {stok:}")
input("Tekan ENTER untuk lanjut...")