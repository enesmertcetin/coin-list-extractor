import os

# Input dosyasının adı
input_file = 'input.txt'

# Verileri coin isimlerine göre gruplamak için bir sözlük oluşturuyoruz
coin_data = {}

# input.txt dosyasını okuma
with open(input_file, 'r', encoding='utf-8') as file:
    lines = file.readlines()
    
    # Her bir satırı işliyoruz
    for line in lines:
        # Coin ismini tespit etme (tarih ve saatten sonra ilk kelime)
        coin_name = line.split(' - ')[1].split(' | ')[0]
        
        # Eğer bu coin zaten sözlükte varsa, mevcut listeye ekle
        if coin_name in coin_data:
            coin_data[coin_name].append(line)
        else:
            # Eğer coin daha önce eklenmemişse, yeni bir liste oluştur
            coin_data[coin_name] = [line]

# Her bir coin için ayrı txt dosyaları oluşturma ve yazma
for coin_name, transactions in coin_data.items():
    # Dosya adı coin adı ile aynı olacak şekilde belirleniyor
    output_file = f'{coin_name}.txt'
    
    # Dosyayı yazma modunda açıyoruz (varsa üzerine yazar)
    with open(output_file, 'w', encoding='utf-8') as file:
        for transaction in transactions:
            file.write(transaction)

print("İşlem tamamlandı!")
