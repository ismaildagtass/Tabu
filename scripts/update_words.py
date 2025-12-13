import json
import os

# Define the new words
new_words = [
    # General Knowledge (History, Science, Art, etc.)
    {"id": "gen_1", "word": "Atatürk", "forbidden": ["Türkiye", "Kurucu", "Cumhuriyet", "Mustafa", "Kemal"], "category": "general", "difficulty": "easy"},
    {"id": "gen_2", "word": "Einstein", "forbidden": ["Fizik", "İzafiyet", "Bilim", "Atom", "Zeka"], "category": "general", "difficulty": "easy"},
    {"id": "gen_3", "word": "Mona Lisa", "forbidden": ["Tablo", "Leonardo", "Da Vinci", "Gülümseme", "Müze"], "category": "general", "difficulty": "medium"},
    {"id": "gen_4", "word": "Piramit", "forbidden": ["Mısır", "Firavun", "Üçgen", "Mezar", "Mumya"], "category": "general", "difficulty": "easy"},
    {"id": "gen_5", "word": "DNA", "forbidden": ["Genetik", "Sarmal", "Hücre", "Kalıtım", "Biyoloji"], "category": "general", "difficulty": "hard"},
    {"id": "gen_6", "word": "Shakespeare", "forbidden": ["Yazar", "Tiyatro", "Hamlet", "İngiliz", "Romeo"], "category": "general", "difficulty": "medium"},
    {"id": "gen_7", "word": "Ay", "forbidden": ["Dünya", "Uydu", "Gece", "Güneş", "Krater"], "category": "general", "difficulty": "easy"},
    {"id": "gen_8", "word": "Su", "forbidden": ["İçmek", "Hayat", "Sıvı", "H2O", "Deniz"], "category": "general", "difficulty": "easy"},
    {"id": "gen_9", "word": "Elektrik", "forbidden": ["Ampul", "Edison", "Tesla", "Priz", "Enerji"], "category": "general", "difficulty": "easy"},
    {"id": "gen_10", "word": "İnternet", "forbidden": ["Bilgisayar", "Ağ", "Web", "Online", "Bağlantı"], "category": "general", "difficulty": "easy"},
    {"id": "gen_11", "word": "Napolyon", "forbidden": ["Fransa", "İmparator", "Savaş", "Komutan", "Waterloo"], "category": "general", "difficulty": "medium"},
    {"id": "gen_12", "word": "Mozart", "forbidden": ["Müzik", "Besteci", "Piyano", "Klasik", "Avusturya"], "category": "general", "difficulty": "medium"},
    {"id": "gen_13", "word": "Van Gogh", "forbidden": ["Ressam", "Kulak", "Yıldızlı Gece", "Hollanda", "Sanat"], "category": "general", "difficulty": "medium"},
    {"id": "gen_14", "word": "Newton", "forbidden": ["Elma", "Yerçekimi", "Fizik", "Bilim", "Kanun"], "category": "general", "difficulty": "easy"},
    {"id": "gen_15", "word": "Oksijen", "forbidden": ["Hava", "Nefes", "Yaşam", "Gaz", "Element"], "category": "general", "difficulty": "easy"},
    {"id": "gen_16", "word": "İstanbul", "forbidden": ["Boğaz", "Fatih", "Şehir", "Türkiye", "34"], "category": "geography", "difficulty": "easy"},
    {"id": "gen_17", "word": "Everest", "forbidden": ["Dağ", "Zirve", "Himalaya", "Yüksek", "Tırmanmak"], "category": "geography", "difficulty": "easy"},
    {"id": "gen_18", "word": "Amazon", "forbidden": ["Nehir", "Orman", "Güney Amerika", "Brezilya", "Uzun"], "category": "geography", "difficulty": "medium"},
    {"id": "gen_19", "word": "Kutup", "forbidden": ["Kuzey", "Güney", "Soğuk", "Buz", "Ayı"], "category": "geography", "difficulty": "easy"},
    {"id": "gen_20", "word": "Çin Seddi", "forbidden": ["Duvar", "Uzun", "Asya", "Savunma", "Tarihi"], "category": "geography", "difficulty": "easy"},
    {"id": "gen_21", "word": "Futbol", "forbidden": ["Top", "Gol", "Kale", "Maç", "Takım"], "category": "sports", "difficulty": "easy"},
    {"id": "gen_22", "word": "Basketbol", "forbidden": ["Pota", "Top", "Smaç", "NBA", "File"], "category": "sports", "difficulty": "easy"},
    {"id": "gen_23", "word": "Voleybol", "forbidden": ["File", "Top", "Smaç", "Manşet", "Altı"], "category": "sports", "difficulty": "easy"},
    {"id": "gen_24", "word": "Tenis", "forbidden": ["Raket", "Top", "Kort", "Wimbledon", "Set"], "category": "sports", "difficulty": "medium"},
    {"id": "gen_25", "word": "Yüzme", "forbidden": ["Havuz", "Su", "Kulaç", "Mayo", "Bone"], "category": "sports", "difficulty": "easy"},
    {"id": "gen_26", "word": "Harry Potter", "forbidden": ["Büyücü", "Hogwarts", "Film", "Kitap", "Gözlük"], "category": "movies", "difficulty": "easy"},
    {"id": "gen_27", "word": "Yüzüklerin Efendisi", "forbidden": ["Frodo", "Yüzük", "Orta Dünya", "Gandalf", "Hobbit"], "category": "movies", "difficulty": "easy"},
    {"id": "gen_28", "word": "Titanic", "forbidden": ["Gemi", "Buzdağı", "Batmak", "Film", "Leonardo"], "category": "movies", "difficulty": "easy"},
    {"id": "gen_29", "word": "Star Wars", "forbidden": ["Yıldız Savaşları", "Jedi", "Darth Vader", "Işın Kılıcı", "Uzay"], "category": "movies", "difficulty": "easy"},
    {"id": "gen_30", "word": "Matrix", "forbidden": ["Neo", "Ajan", "Simülasyon", "Hap", "Keanu Reeves"], "category": "movies", "difficulty": "medium"},
    {"id": "gen_31", "word": "Telefon", "forbidden": ["Aramak", "Konuşmak", "Cep", "Alo", "İletişim"], "category": "items", "difficulty": "easy"},
    {"id": "gen_32", "word": "Bilgisayar", "forbidden": ["Ekran", "Klavye", "Mouse", "İnternet", "Oyun"], "category": "items", "difficulty": "easy"},
    {"id": "gen_33", "word": "Araba", "forbidden": ["Tekerlek", "Direksiyon", "Motor", "Sürmek", "Marka"], "category": "items", "difficulty": "easy"},
    {"id": "gen_34", "word": "Masa", "forbidden": ["Sandalye", "Yemek", "Ahşap", "Ayak", "Mobilya"], "category": "items", "difficulty": "easy"},
    {"id": "gen_35", "word": "Kalem", "forbidden": ["Yazmak", "Kağıt", "Silgi", "Uç", "Okul"], "category": "items", "difficulty": "easy"},
    {"id": "gen_36", "word": "Doktor", "forbidden": ["Hasta", "Hastane", "İlaç", "Muayene", "Beyaz Önlük"], "category": "professions", "difficulty": "easy"},
    {"id": "gen_37", "word": "Öğretmen", "forbidden": ["Okul", "Öğrenci", "Ders", "Sınıf", "Tahta"], "category": "professions", "difficulty": "easy"},
    {"id": "gen_38", "word": "Polis", "forbidden": ["Suçlu", "Karakol", "Üniforma", "Silah", "Tutuklamak"], "category": "professions", "difficulty": "easy"},
    {"id": "gen_39", "word": "Avukat", "forbidden": ["Mahkeme", "Dava", "Hakim", "Savunmak", "Cübbe"], "category": "professions", "difficulty": "medium"},
    {"id": "gen_40", "word": "Mühendis", "forbidden": ["Bina", "Proje", "İnşaat", "Makine", "Hesap"], "category": "professions", "difficulty": "medium"},
    {"id": "gen_41", "word": "Pizza", "forbidden": ["İtalyan", "Hamur", "Peynir", "Dilim", "Sucuk"], "category": "food", "difficulty": "easy"},
    {"id": "gen_42", "word": "Döner", "forbidden": ["Et", "Ekmek Arası", "Kebap", "Ayran", "Dürüm"], "category": "food", "difficulty": "easy"},
    {"id": "gen_43", "word": "Baklava", "forbidden": ["Tatlı", "Fıstık", "Ceviz", "Şerbet", "Yufka"], "category": "food", "difficulty": "easy"},
    {"id": "gen_44", "word": "Kahve", "forbidden": ["İçecek", "Sıcak", "Kafein", "Fincan", "Türk"], "category": "food", "difficulty": "easy"},
    {"id": "gen_45", "word": "Çay", "forbidden": ["İçecek", "Demlemek", "Bardak", "Kahvaltı", "Rize"], "category": "food", "difficulty": "easy"},
    {"id": "gen_46", "word": "Python", "forbidden": ["Yazılım", "Dil", "Kod", "Yılan", "Programlama"], "category": "software", "difficulty": "medium"},
    {"id": "gen_47", "word": "Java", "forbidden": ["Yazılım", "Dil", "Kahve", "Kod", "Android"], "category": "software", "difficulty": "medium"},
    {"id": "gen_48", "word": "Bug", "forbidden": ["Hata", "Böcek", "Yazılım", "Kod", "Fix"], "category": "software", "difficulty": "easy"},
    {"id": "gen_49", "word": "Algorithm", "forbidden": ["Algoritma", "Mantık", "Sıralama", "Kod", "Problem"], "category": "software", "difficulty": "hard"},
    {"id": "gen_50", "word": "Database", "forbidden": ["Veri", "Taban", "SQL", "Saklamak", "Bilgi"], "category": "software", "difficulty": "medium"}
]

file_path = '/Users/ismaildagtas/Desktop/tabu/assets/data/words.json'

try:
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    # Append new words
    # Check for duplicates based on word
    existing_words = {item['word'].lower() for item in data}
    
    added_count = 0
    for item in new_words:
        if item['word'].lower() not in existing_words:
            data.append(item)
            added_count += 1
            
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
    print(f"Successfully added {added_count} new words to {file_path}")

except Exception as e:
    print(f"Error: {e}")
