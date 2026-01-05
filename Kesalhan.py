from decimal import Decimal

# --- KONFIGURASI SKENARIO ---
JUMLAH_TRANSAKSI = 1000000
# Harga dasar produk dalam Dolar AS
HARGA_ASLI_USD_STR = '17.3700'
# Kurs jual hari ini (1 USD = 15,732.85 IDR)
KURS_JUAL_USD_KE_IDR_STR = '15732.85'

print(f"Skenario: {JUMLAH_TRANSAKSI} transaksi untuk produk seharga ${HARGA_ASLI_USD_STR}")
print(f"Kurs Konversi: ${KURS_JUAL_USD_KE_IDR_STR}")
print("-" * 40)

# =================================================================
# ❌ SIMULASI 1: SISTEM YANG SALAH (MENGGUNAKAN FLOAT)
# =================================================================
print("❌ Menjalankan Simulasi dengan FLOAT...")

# Menggunakan float untuk menyimpan nilai
harga_asli_usd_float = float(HARGA_ASLI_USD_STR)
kurs_jual_float = float(KURS_JUAL_USD_KE_IDR_STR)
total_pendapatan_idr_float = 0.0

for _ in range(JUMLAH_TRANSAKSI):
    # Konversi harga per item ke Rupiah
    harga_per_item_idr_float = harga_asli_usd_float * kurs_jual_float
    # DI SINILAH KESALAHAN KECIL (KEHILANGAN PRESISI) TERJADI SETIAP SAAT!

    # Menambahkan ke total pendapatan harian
    total_pendapatan_idr_float += harga_per_item_idr_float

# Konversi total pendapatan IDR kembali ke USD untuk pelaporan
total_usd_dilaporkan_float = total_pendapatan_idr_float / kurs_jual_float

print(f"Total Pendapatan (IDR) tercatat: Rp {total_pendapatan_idr_float}")
print(f"Total Pendapatan (USD) yang dilaporkan: ${total_usd_dilaporkan_float}")
print("-" * 40)

# =================================================================
# ✅ SIMULASI 2: SISTEM YANG BENAR (MENGGUNAKAN DECIMAL)
# =================================================================
print("✅ Menjalankan Simulasi dengan DECIMAL...")

# Menggunakan Decimal, diinisialisasi dari string untuk presisi penuh
harga_asli_usd_decimal = Decimal(HARGA_ASLI_USD_STR)
kurs_jual_decimal = Decimal(KURS_JUAL_USD_KE_IDR_STR)
total_pendapatan_idr_decimal = Decimal('0')

for _ in range(JUMLAH_TRANSAKSI):
    # Konversi harga per item ke Rupiah secara akurat
    harga_per_item_idr_decimal = harga_asli_usd_decimal * kurs_jual_decimal

    # Menambahkan ke total pendapatan harian dengan presisi terjaga
    total_pendapatan_idr_decimal += harga_per_item_idr_decimal

# Konversi total pendapatan IDR kembali ke USD secara akurat
total_usd_dilaporkan_decimal = total_pendapatan_idr_decimal / kurs_jual_decimal

print(f"Total Pendapatan (IDR) seharusnya: Rp {total_pendapatan_idr_decimal}")
print(f"Total Pendapatan (USD) yang seharusnya: ${total_usd_dilaporkan_decimal}")
print("-" * 40)

# =================================================================
# 💥 ANALISIS KERUGIAN FINANSIAL
# =================================================================
print("💥 Menganalisis Kerugian...")

# Ini adalah pendapatan yang seharusnya diterima perusahaan dalam USD
total_usd_seharusnya = harga_asli_usd_decimal * JUMLAH_TRANSAKSI

# Kerugian adalah selisih antara yang seharusnya didapat dan yang dilaporkan sistem float
kerugian_usd = total_usd_seharusnya - Decimal(str(total_usd_dilaporkan_float))

print(f"Pendapatan USD Seharusnya: ${total_usd_seharusnya}")
print(f"Pendapatan USD Dilaporkan (sistem float): ${total_usd_dilaporkan_float}")
print("-" * 20)
print(f"KERUGIAN FINANSIAL HARI INI: ${kerugian_usd}")