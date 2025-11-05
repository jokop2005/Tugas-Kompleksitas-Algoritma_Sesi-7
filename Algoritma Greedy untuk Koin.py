def hitung_koin_greedy(amount, coin_denominations):
    """
    Menghitung kombinasi koin minimum untuk suatu jumlah uang menggunakan 
    algoritma Greedy.

    Args:
        amount (int): Jumlah uang yang harus dibayar.
        coin_denominations (list): Daftar nilai koin.
        
    Returns:
        tuple: Sebuah tuple berisi (kombinasi_koin, total_koin)
    """

    coin_denominations.sort(reverse=True)
    
    sisa_amount = amount
    kombinasi_koin = {}
    total_koin = 0
    
    print(f"\nProses Pengambilan Koin:")
    
    for coin in coin_denominations:
        jumlah_koin = sisa_amount // coin
        
        if jumlah_koin > 0:
            kombinasi_koin[coin] = jumlah_koin
            
            sisa_amount -= jumlah_koin * coin
            
            total_koin += jumlah_koin
            
            print(f"  - Mengambil {jumlah_koin} koin senilai {coin}")
            
        if sisa_amount == 0:
            break

    if sisa_amount == 0:
        return kombinasi_koin, total_koin
    else:

        print(f"\n⚠️ PERINGATAN: Tidak dapat mencapai jumlah target secara tepat. Sisa: {sisa_amount}")
        return kombinasi_koin, total_koin

try:
   
    amount_input = int(input("Masukkan jumlah uang (Amount): "))
    
   
    koin_str = input("Masukkan daftar nilai koin (dipisahkan spasi, misal: 1000 500 200 100 50): ")
    

    coin_list = [int(k) for k in koin_str.split()]

except ValueError:
    print("\nInput tidak valid. Pastikan Anda memasukkan angka untuk jumlah uang dan daftar koin.")
    exit()

hasil_kombinasi, hasil_total = hitung_koin_greedy(amount_input, coin_list)

print("\n" + "="*40)
print("HASIL ALGORITMA GREEDY")
print("="*40)
print(f"1. Kombinasi Koin yang Digunakan:")
if hasil_kombinasi:
    for coin, count in hasil_kombinasi.items():
        print(f"   - Koin {coin}: {count} buah")
else:
    print("   - Tidak ada koin yang digunakan (Jumlah uang = 0 atau tidak dapat dipenuhi).")
    
print("-" * 40)
print(f"2. Jumlah Total Koin: {hasil_total} buah")
print("="*40)