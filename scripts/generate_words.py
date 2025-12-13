import json
import os

# Helper to create card
def create_card(id_counter, word, forbidden, category, difficulty):
    return {
        "id": str(id_counter),
        "word": word,
        "forbidden": forbidden,
        "category": category,
        "difficulty": difficulty
    }

# ==========================================
# DATASETS
# ==========================================

# ------------------------------------------
# ANIMALS (HAYVANLAR)
# ------------------------------------------
animals_easy = [
    ("Kedi", ["Miyav", "Pati", "Tüy", "Süt", "Fare"]),
    ("Köpek", ["Havlamak", "Sadık", "Kemik", "Tasması", "Pati"]),
    ("Kuş", ["Kanat", "Uçmak", "Gaga", "Kafes", "Ötmek"]),
    ("Balık", ["Su", "Deniz", "Yüzmek", "Akvaryum", "Pullu"]),
    ("At", ["Binmek", "Yarış", "Nal", "Yele", "Dörtnala"]),
    ("Tavşan", ["Havuç", "Zıplamak", "Kulak", "Diş", "Beyaz"]),
    ("Aslan", ["Orman", "Kral", "Yele", "Kükremek", "Vahşi"]),
    ("Fil", ["Hortum", "Büyük", "Kulak", "Diş", "Afrika"]),
    ("Maymun", ["Muz", "Ağaç", "Tırmanmak", "Orman", "Taklit"]),
    ("İnek", ["Süt", "Çiftlik", "Ot", "Benekli", "Möö"]),
    ("Koyun", ["Yün", "Kuzu", "Melemek", "Çoban", "Sürü"]),
    ("Tavuk", ["Yumurta", "Kümes", "Horoz", "Civciv", "Kanat"]),
    ("Yılan", ["Sürünmek", "Zehir", "Uzun", "Dil", "Tıslamak"]),
    ("Ayı", ["Bal", "Kış Uykusu", "Orman", "Post", "Pençe"]),
    ("Arı", ["Bal", "Kovan", "İğne", "Sarı", "Vız"]),
    ("Kelebek", ["Tırtıl", "Renkli", "Uçmak", "Kanat", "Koza"]),
    ("Örümcek", ["Ağ", "Sekiz", "Bacak", "Korkunç", "Böcek"]),
    ("Karınca", ["Çalışkan", "Küçük", "Koloni", "Yuva", "Taşımak"]),
    ("Sinek", ["Vız", "Kanat", "Çöp", "Uçmak", "Böcek"]),
    ("Fare", ["Peynir", "Kedi", "Kapan", "Kemirmek", "Delik"]),
    ("Zürafa", ["Boyun", "Uzun", "Afrika", "Benekli", "Ağaç"]),
    ("Penguen", ["Kutup", "Buz", "Uçmak", "Smokin", "Yürümek"]),
    ("Kanguru", ["Avustralya", "Zıplamak", "Kese", "Yavru", "Kuyruk"]),
    ("Yunus", ["Deniz", "Akıllı", "Balık", "Atlamak", "Show"]),
    ("Kaplumbağa", ["Kabuk", "Yavaş", "Yeşil", "Tosbağa", "Sürünmek"]),
    ("Kurbağa", ["Yeşil", "Vırak", "Zıplamak", "Dere", "Prens"]),
    ("Domuz", ["Pembe", "Çiftlik", "Burun", "Kuyruk", "Çamur"]),
    ("Kurt", ["Ulumak", "Orman", "Sürü", "Köpek", "Dolunay"]),
    ("Tilki", ["Kurnaz", "Turuncu", "Kuyruk", "Orman", "Masal"]),
    ("Baykuş", ["Gece", "Göz", "Uçmak", "Bilge", "Huu"]),
]

animals_medium = [
    ("Zebra", ["Çizgili", "Afrika", "At", "Siyah Beyaz", "Ot"]),
    ("Gergedan", ["Boynuz", "Büyük", "Afrika", "Gri", "Sert"]),
    ("Su Aygırı", ["Nehir", "Büyük", "Afrika", "Tehlikeli", "Ağır"]),
    ("Timsah", ["Nehir", "Diş", "Sürüngen", "Yeşil", "Tehlikeli"]),
    ("Deve", ["Hörgüç", "Çöl", "Su", "Kum", "Taşımak"]),
    ("Lama", ["Tükürmek", "Yün", "Güney Amerika", "Boyun", "Hayvan"]),
    ("Koala", ["Okaliptüs", "Avustralya", "Ağaç", "Uyku", "Ayı"]),
    ("Panda", ["Bambu", "Çin", "Siyah Beyaz", "Ayı", "Nesli Tükenmek"]),
    ("Goril", ["Maymun", "Büyük", "Güçlü", "Orman", "King Kong"]),
    ("Şempanze", ["Maymun", "Zeki", "İnsan", "Orman", "Alet"]),
    ("Kartal", ["Yırtıcı", "Kuş", "Gök", "Pençe", "Beşiktaş"]),
    ("Şahin", ["Kuş", "Göz", "Hızlı", "Avcı", "Pençe"]),
    ("Akrep", ["Zehir", "Kuyruk", "Çöl", "Siyah", "Böcek"]),
    ("Yengeç", ["Deniz", "Kıskaç", "Yan", "Yürümek", "Kabuk"]),
    ("Istakoz", ["Deniz", "Lüks", "Yemek", "Kıskaç", "Kırmızı"]),
    ("Ahtapot", ["Sekiz", "Kol", "Deniz", "Mürekkep", "Yumuşak"]),
    ("Denizanası", ["Şeffaf", "Deniz", "Yakmak", "Jel", "Yüzmek"]),
    ("Köpekbalığı", ["Deniz", "Diş", "Yüzgeç", "Jaws", "Tehlikeli"]),
    ("Balina", ["Büyük", "Deniz", "Memeli", "Mavi", "Okyanus"]),
    ("Fok", ["Kutup", "Deniz", "Balık", "Top", "Sevimli"]),
    ("Sincap", ["Ceviz", "Fındık", "Ağaç", "Kuyruk", "Kemirgen"]),
    ("Kirpi", ["Diken", "Ok", "Top", "Korunmak", "Hayvan"]),
    ("Yarasa", ["Gece", "Mağara", "Uçmak", "Batman", "Kan"]),
    ("Bukalemun", ["Renk", "Değişmek", "Dil", "Sürüngen", "Kamuflaj"]),
    ("İguana", ["Sürüngen", "Yeşil", "Kertenkele", "Evcil", "Tropikal"]),
]

animals_hard = [
    ("Ornitorenk", ["Gaga", "Memeli", "Yumurta", "Avustralya", "Su"]),
    ("Armadillo", ["Zırh", "Top", "Hayvan", "Kabuk", "Güney Amerika"]),
    ("Tembel Hayvan", ["Yavaş", "Ağaç", "Uyku", "Tırnak", "Zootopia"]),
    ("Mirket", ["Gözcü", "Afrika", "Sürü", "Ayakta", "Çöl"]),
    ("Lemur", ["Madagaskar", "Kuyruk", "Göz", "Halkalı", "Maymun"]),
    ("Tapir", ["Burun", "Orman", "Güney Amerika", "Siyah Beyaz", "Hayvan"]),
    ("Porsuk", ["Bal", "Siyah Beyaz", "Agresif", "Orman", "Kazmak"]),
    ("Kunduz", ["Baraj", "Diş", "Nehir", "Ağaç", "Kemirmek"]),
    ("Su Samuru", ["Nehir", "Deniz", "El Ele", "Yüzmek", "Taş"]),
    ("Flamingo", ["Pembe", "Tek Ayak", "Kuş", "Su", "Uzun"]),
    ("Pelikan", ["Gaga", "Kese", "Balık", "Kuş", "Deniz"]),
    ("Devekuşu", ["Hızlı", "Koşmak", "Kuş", "Uçamaz", "Yumurta"]),
    ("Akbaba", ["Leş", "Kuş", "Çöl", "Uçmak", "Kel"]),
    ("Atmaca", ["Kuş", "Avcı", "Hızlı", "Karadeniz", "Pençe"]),
    ("Köstebek", ["Toprak", "Kazmak", "Kör", "Tünel", "Yeraltı"]),
]

# ------------------------------------------
# FOOD (YEMEK)
# ------------------------------------------
food_easy = [
    ("Elma", ["Kırmızı", "Meyve", "Ağaç", "Kütür", "Yeşil"]),
    ("Muz", ["Sarı", "Maymun", "Meyve", "Kabuk", "Uzun"]),
    ("Ekmek", ["Fırın", "Un", "Kahvaltı", "Dilim", "Buğday"]),
    ("Su", ["İçmek", "Hayat", "Sıvı", "Şişe", "Musluk"]),
    ("Süt", ["İnek", "Beyaz", "İçmek", "Kalsiyum", "Kahvaltı"]),
    ("Yumurta", ["Tavuk", "Kahvaltı", "Beyaz", "Sarı", "Omlet"]),
    ("Peynir", ["Süt", "Kahvaltı", "Fare", "Delikli", "Kaşar"]),
    ("Zeytin", ["Siyah", "Yeşil", "Kahvaltı", "Yağ", "Dal"]),
    ("Çay", ["İçmek", "Sıcak", "Kahvaltı", "Bardak", "Dem"]),
    ("Kahve", ["Türk", "Sıcak", "Fincan", "Kafein", "Sabah"]),
    ("Pizza", ["İtalya", "Hamur", "Peynir", "Dilim", "Fırın"]),
    ("Hamburger", ["Fast Food", "Et", "Ekmek", "Patates", "Köfte"]),
    ("Makarna", ["İtalya", "Hamur", "Sos", "Haşlamak", "Spagetti"]),
    ("Pilav", ["Pirinç", "Yemek", "Beyaz", "Tane", "Tereyağı"]),
    ("Çorba", ["Sıcak", "Kaşık", "Kase", "İçmek", "Başlangıç"]),
    ("Salata", ["Marul", "Domates", "Salatalık", "Yağ", "Limon"]),
    ("Dondurma", ["Soğuk", "Yaz", "Külah", "Maraş", "Tatlı"]),
    ("Çikolata", ["Tatlı", "Kakao", "Sütlü", "Bitter", "Şeker"]),
    ("Pasta", ["Doğum Günü", "Mum", "Tatlı", "Krema", "Dilim"]),
    ("Karpuz", ["Yaz", "Kırmızı", "Çekirdek", "Kabuk", "Meyve"]),
    ("Kavun", ["Sarı", "Yaz", "Meyve", "Tatlı", "Kokulu"]),
    ("Çilek", ["Kırmızı", "Meyve", "Reçel", "Tatlı", "Küçük"]),
    ("Kiraz", ["Kırmızı", "Çift", "Meyve", "Sap", "Yaz"]),
    ("Üzüm", ["Salkım", "Bağ", "Şarap", "Yeşil", "Mor"]),
    ("Portakal", ["Turuncu", "Kış", "C Vitamini", "Meyve", "Suyu"]),
    ("Limon", ["Ekşi", "Sarı", "C Vitamini", "Salata", "Çay"]),
    ("Patates", ["Kızartma", "Cips", "Sarı", "Yemek", "Toprak"]),
    ("Domates", ["Kırmızı", "Salça", "Menemen", "Sebze", "Yaz"]),
    ("Soğan", ["Göz", "Ağlamak", "Yemek", "Kokmak", "Katman"]),
    ("Sarımsak", ["Koku", "Diş", "Yoğurt", "Yemek", "Beyaz"]),
]

food_medium = [
    ("Mantı", ["Kayseri", "Yoğurt", "Hamur", "Sarımsak", "Kaşık"]),
    ("Lahmacun", ["Türk", "Pizza", "Kıyma", "Limon", "Maydanoz"]),
    ("Döner", ["Et", "Tavuk", "Dürüm", "Ekmek", "Bıçak"]),
    ("İskender", ["Bursa", "Döner", "Yoğurt", "Tereyağı", "Sos"]),
    ("Köfte", ["Kıyma", "Izgara", "Ekmek", "Patates", "Yuvarlak"]),
    ("Dolma", ["Biber", "Pirinç", "Sarma", "Zeytinyağı", "Yemek"]),
    ("Sarma", ["Yaprak", "Üzüm", "Pirinç", "Limon", "İnce"]),
    ("Börek", ["Yufka", "Peynir", "Ispanak", "Fırın", "Çay"]),
    ("Simit", ["Susam", "Yuvarlak", "Çay", "Sokak", "Kahvaltı"]),
    ("Baklava", ["Tatlı", "Fıstık", "Ceviz", "Şerbet", "Yufka"]),
    ("Künefe", ["Hatay", "Peynir", "Kadayıf", "Şerbet", "Sıcak"]),
    ("Sütlaç", ["Süt", "Pirinç", "Tatlı", "Fırın", "Tarçın"]),
    ("Ayran", ["Yoğurt", "Su", "Tuz", "İçecek", "Köpük"]),
    ("Şalgam", ["Adana", "Acı", "Kırmızı", "İçecek", "Havuç"]),
    ("Boza", ["Kış", "Leblebi", "Darı", "İçecek", "Ekşi"]),
    ("Sahlep", ["Kış", "Sıcak", "Tarçın", "Süt", "Beyaz"]),
    ("Kestane", ["Kış", "Soba", "Kebap", "Ağaç", "Çizmek"]),
    ("Mısır", ["Sarı", "Koçan", "Patlamış", "Sinema", "Haşlama"]),
    ("Balık Ekmek", ["Eminönü", "Deniz", "Soğan", "Limon", "Izgara"]),
    ("Kokoreç", ["Bağırsak", "Ekmek", "Baharat", "Sokak", "Izgara"]),
]

food_hard = [
    ("Suşi", ["Japon", "Çiğ", "Balık", "Pirinç", "Yosun"]),
    ("Taco", ["Meksika", "Tortilla", "Acı", "Et", "Salsa"]),
    ("Lazanya", ["İtalya", "Katman", "Kıyma", "Beşamel", "Fırın"]),
    ("Risotto", ["İtalya", "Pirinç", "Kremalı", "Mantar", "Yemek"]),
    ("Kruvasan", ["Fransa", "Hilal", "Hamur", "Tereyağı", "Kahvaltı"]),
    ("Waffle", ["Hamur", "Çikolata", "Meyve", "Kare", "Tatlı"]),
    ("Cheesecake", ["Peynir", "Tatlı", "Kek", "Limon", "Frambuaz"]),
    ("Tiramisu", ["İtalya", "Kahve", "Kedi Dili", "Mascarpone", "Tatlı"]),
    ("Makaron", ["Fransa", "Renkli", "Tatlı", "Badem", "Kurabiye"]),
    ("Fondü", ["Peynir", "Çikolata", "Batırmak", "İsviçre", "Sıcak"]),
    ("Guacamole", ["Avokado", "Meksika", "Sos", "Yeşil", "Cips"]),
    ("Humus", ["Nohut", "Tahin", "Meze", "Orta Doğu", "Limon"]),
    ("Falafel", ["Nohut", "Kızartma", "Top", "Vejetaryen", "Orta Doğu"]),
    ("Noodle", ["Erişte", "Çin", "Uzak Doğu", "Çubuk", "Hazır"]),
    ("Köri", ["Baharat", "Hint", "Sarı", "Tavuk", "Sos"]),
]

# ------------------------------------------
# ITEMS (EŞYA)
# ------------------------------------------
items_easy = [
    ("Telefon", ["Aramak", "Mobil", "Ekran", "Konuşmak", "Akıllı"]),
    ("Bilgisayar", ["Klavye", "Ekran", "Mouse", "İnternet", "Oyun"]),
    ("Televizyon", ["İzlemek", "Kumanda", "Ekran", "Dizi", "Haber"]),
    ("Araba", ["Sürmek", "Tekerlek", "Direksiyon", "Yol", "Marka"]),
    ("Masa", ["Sandalye", "Yemek", "Ders", "Ahşap", "Ayak"]),
    ("Sandalye", ["Oturmak", "Masa", "Ayak", "Sırt", "Ahşap"]),
    ("Yatak", ["Uyumak", "Yastık", "Yorgan", "Gece", "Oda"]),
    ("Dolap", ["Kıyafet", "Saklamak", "Raf", "Kapak", "Mobilya"]),
    ("Kapı", ["Açmak", "Kapatmak", "Girmek", "Çıkmak", "Kilit"]),
    ("Pencere", ["Cam", "Açmak", "Manzara", "Perde", "Hava"]),
    ("Kalem", ["Yazmak", "Kağıt", "Silgi", "Uç", "Mürekkep"]),
    ("Defter", ["Yazmak", "Kağıt", "Okul", "Sayfa", "Not"]),
    ("Kitap", ["Okumak", "Sayfa", "Yazar", "Hikaye", "Bilgi"]),
    ("Çanta", ["Taşımak", "Okul", "Sırt", "Kol", "İçine"]),
    ("Ayakkabı", ["Giyinmek", "Ayak", "Yürümek", "Bağcık", "Çift"]),
    ("Gözlük", ["Göz", "Görmek", "Cam", "Çerçeve", "Numaralı"]),
    ("Saat", ["Zaman", "Kol", "Duvar", "Dakika", "Saniye"]),
    ("Anahtar", ["Kilit", "Açmak", "Kapı", "Metal", "Ev"]),
    ("Para", ["Harcamak", "Kağıt", "Madeni", "Cüzdan", "Alışveriş"]),
    ("Cüzdan", ["Para", "Kart", "Deri", "Cep", "Saklamak"]),
    ("Bardak", ["Su", "İçmek", "Cam", "Çay", "Kulp"]),
    ("Tabak", ["Yemek", "Porselen", "Yuvarlak", "Servis", "Mutfak"]),
    ("Çatal", ["Yemek", "Batırmak", "Metal", "Mutfak", "Kaşık"]),
    ("Kaşık", ["Çorba", "Yemek", "Metal", "Mutfak", "Çatal"]),
    ("Bıçak", ["Kesmek", "Keskin", "Mutfak", "Metal", "Ekmek"]),
    ("Tencere", ["Yemek", "Pişirmek", "Kapak", "Mutfak", "Çelik"]),
    ("Tava", ["Kızartmak", "Yumurta", "Mutfak", "Sap", "Teflon"]),
    ("Ütü", ["Kıyafet", "Sıcak", "Buhar", "Düzeltmek", "Ev"]),
    ("Süpürge", ["Temizlik", "Toz", "Elektrikli", "Ev", "Çekmek"]),
    ("Çamaşır Makinesi", ["Yıkamak", "Kıyafet", "Temiz", "Su", "Deterjan"]),
]

items_medium = [
    ("Bulaşık Makinesi", ["Yıkamak", "Tabak", "Mutfak", "Su", "Deterjan"]),
    ("Buzdolabı", ["Soğuk", "Yiyecek", "Mutfak", "Saklamak", "Dondurucu"]),
    ("Fırın", ["Pişirmek", "Sıcak", "Kek", "Börek", "Mutfak"]),
    ("Ocak", ["Ateş", "Yemek", "Pişirmek", "Gaz", "Mutfak"]),
    ("Kettle", ["Su", "Isıtmak", "Çay", "Kahve", "Elektrikli"]),
    ("Tost Makinesi", ["Ekmek", "Sıcak", "Kaşar", "Kahvaltı", "Basmak"]),
    ("Mikser", ["Çırpmak", "Kek", "Mutfak", "Elektrikli", "Karıştırmak"]),
    ("Blender", ["Parçalamak", "Meyve", "Smoothie", "Mutfak", "Elektrikli"]),
    ("Saç Kurutma Makinesi", ["Fön", "Sıcak", "Hava", "Banyo", "Islak"]),
    ("Tarak", ["Saç", "Düzeltmek", "Fırça", "Plastik", "Bakım"]),
    ("Diş Fırçası", ["Macun", "Temiz", "Ağız", "Sabah", "Akşam"]),
    ("Havlu", ["Kurulanmak", "Banyo", "Yüz", "Yumuşak", "Pamuk"]),
    ("Sabun", ["Yıkamak", "El", "Köpük", "Temiz", "Koku"]),
    ("Şampuan", ["Saç", "Yıkamak", "Köpük", "Duş", "Temiz"]),
    ("Ayna", ["Bakmak", "Yansıma", "Cam", "Görmek", "Kendin"]),
    ("Terlik", ["Ayak", "Ev", "Rahat", "Giyinmek", "Yaz"]),
    ("Şemsiye", ["Yağmur", "Islanmak", "Açmak", "Su", "Korunmak"]),
    ("Battaniye", ["Örtmek", "Sıcak", "Kış", "Yatak", "Yün"]),
    ("Yastık", ["Baş", "Uyumak", "Yatak", "Yumuşak", "Kılıf"]),
    ("Perde", ["Pencere", "Güneş", "Kapatmak", "Kumaş", "Ev"]),
]

items_hard = [
    ("Matkap", ["Delmek", "Duvar", "Usta", "Elektrikli", "Ses"]),
    ("Çekiç", ["Çivi", "Vurmak", "Usta", "Tamir", "Sap"]),
    ("Tornavida", ["Vida", "Sıkmak", "Tamir", "Usta", "Döndürmek"]),
    ("Pense", ["Tutmak", "Sıkmak", "Tel", "Tamir", "Metal"]),
    ("Testere", ["Kesmek", "Odun", "Ağaç", "Diş", "Marangoz"]),
    ("Metre", ["Ölçmek", "Uzunluk", "Mezura", "Sarı", "İnşaat"]),
    ("Bant", ["Yapıştırmak", "Koli", "Şeffaf", "Kağıt", "Rulo"]),
    ("Makas", ["Kesmek", "Kağıt", "Kumaş", "Keskin", "Okul"]),
    ("Zımba", ["Kağıt", "Birleştirmek", "Tel", "Ofis", "Basmak"]),
    ("Ataş", ["Kağıt", "Tutmak", "Metal", "Ofis", "Küçük"]),
    ("Silgi", ["Silmek", "Yanlış", "Kalem", "Okul", "Kauçuk"]),
    ("Cetvel", ["Ölçmek", "Düz", "Çizmek", "Okul", "Santimetre"]),
    ("Pergel", ["Daire", "Çizmek", "Okul", "Matematik", "Uç"]),
    ("Hesap Makinesi", ["İşlem", "Matematik", "Sayı", "Toplamak", "Çarpmak"]),
    ("Projeksiyon", ["Görüntü", "Yansıtmak", "Sinema", "Sunum", "Perde"]),
]

# ------------------------------------------
# PROFESSIONS (MESLEKLER)
# ------------------------------------------
professions_easy = [
    ("Doktor", ["Hastane", "Hasta", "İlaç", "Muayene", "Beyaz Önlük"]),
    ("Öğretmen", ["Okul", "Öğrenci", "Ders", "Sınıf", "Eğitim"]),
    ("Polis", ["Suçlu", "Karakol", "Üniforma", "Silah", "Güvenlik"]),
    ("İtfaiyeci", ["Yangın", "Su", "Hortum", "Kırmızı", "Kurtarmak"]),
    ("Aşçı", ["Yemek", "Mutfak", "Restoran", "Şef", "Lezzetli"]),
    ("Pilot", ["Uçak", "Havalimanı", "Uçmak", "Kaptan", "Kokpit"]),
    ("Şoför", ["Araba", "Sürmek", "Otobüs", "Taksi", "Yolcu"]),
    ("Berber", ["Saç", "Kesmek", "Makas", "Tıraş", "Erkek"]),
    ("Kuaför", ["Saç", "Boya", "Kadın", "Fön", "Güzellik"]),
    ("Terzi", ["Kıyafet", "Dikmek", "İğne", "İplik", "Kumaş"]),
    ("Çiftçi", ["Tarla", "Ekmek", "Hayvan", "Köy", "Traktör"]),
    ("Balıkçı", ["Deniz", "Balık", "Olta", "Ağ", "Tekne"]),
    ("Postacı", ["Mektup", "Kargo", "Dağıtmak", "Haber", "Çanta"]),
    ("Dişçi", ["Diş", "Ağrı", "Dolgu", "Çekmek", "Koltuk"]),
    ("Hemşire", ["Hastane", "İğne", "Doktor", "Yardım", "Hasta"]),
    ("Veteriner", ["Hayvan", "Doktor", "Kedi", "Köpek", "Klinik"]),
    ("Mimar", ["Bina", "Çizim", "Plan", "Ev", "Tasarım"]),
    ("Mühendis", ["Bina", "Proje", "Çizim", "İnşaat", "Makine"]),
    ("Avukat", ["Mahkeme", "Dava", "Hakim", "Savunmak", "Cübbe"]),
    ("Hakim", ["Mahkeme", "Karar", "Çekiç", "Adalet", "Cübbe"]),
    ("Savcı", ["Mahkeme", "Suç", "İddianame", "Adliye", "Hukuk"]),
    ("Asker", ["Ordu", "Silah", "Vatan", "Nöbet", "Kamuflaj"]),
    ("Futbolcu", ["Top", "Gol", "Maç", "Saha", "Takım"]),
    ("Şarkıcı", ["Mikrofon", "Sahne", "Konser", "Ses", "Müzik"]),
    ("Oyuncu", ["Film", "Dizi", "Sahne", "Rol", "Tiyatro"]),
    ("Yazar", ["Kitap", "Hikaye", "Roman", "Kalem", "Okumak"]),
    ("Ressam", ["Resim", "Boya", "Fırça", "Tuval", "Sanat"]),
    ("Fotoğrafçı", ["Kamera", "Çekmek", "Resim", "Poz", "Flash"]),
    ("Kasiyer", ["Market", "Para", "Kasa", "Fiş", "Alışveriş"]),
    ("Garson", ["Sipariş", "Restoran", "Yemek", "Servis", "Bahşiş"]),
]

professions_medium = [
    ("Eczacı", ["İlaç", "Eczane", "Reçete", "Hasta", "Sağlık"]),
    ("Psikolog", ["Terapi", "Konuşmak", "Sorun", "Dinlemek", "Ruh"]),
    ("Diyetisyen", ["Kilo", "Yemek", "Sağlık", "Liste", "Zayıflamak"]),
    ("Fizyoterapist", ["Hareket", "Kas", "Tedavi", "Egzersiz", "Fizik"]),
    ("Hostes", ["Uçak", "Servis", "Yolcu", "Kabin", "Uçuş"]),
    ("Kaptan", ["Gemi", "Deniz", "Dümen", "Yolculuk", "Tayfa"]),
    ("Astronot", ["Uzay", "Roket", "Ay", "NASA", "Kıyafet"]),
    ("Bilim İnsanı", ["Deney", "Laboratuvar", "Araştırma", "Buluş", "Önlük"]),
    ("Arkeolog", ["Kazı", "Tarih", "Eski", "Kemik", "Toprak"]),
    ("Gazeteci", ["Haber", "Röportaj", "Gazete", "Yazmak", "Basın"]),
    ("Spiker", ["Haber", "Televizyon", "Sunmak", "Mikrofon", "Canlı"]),
    ("Yönetmen", ["Film", "Kamera", "Motor", "Kestik", "Set"]),
    ("Senarist", ["Senaryo", "Yazmak", "Film", "Dizi", "Hikaye"]),
    ("Besteci", ["Müzik", "Nota", "Şarkı", "Yazmak", "Melodi"]),
    ("Müzisyen", ["Enstrüman", "Çalmak", "Müzik", "Nota", "Grup"]),
    ("Dansçı", ["Dans", "Sahne", "Müzik", "Ritim", "Bale"]),
    ("Manken", ["Podyum", "Moda", "Kıyafet", "Defile", "Fotoğraf"]),
    ("Tasarımcı", ["Moda", "Grafik", "Çizim", "Yaratıcı", "Dizayn"]),
    ("Yazılımcı", ["Kod", "Bilgisayar", "Program", "Uygulama", "Geliştirici"]),
    ("Bankacı", ["Para", "Banka", "Kredi", "Hesap", "Gişe"]),
]

professions_hard = [
    ("Aktüer", ["Sigorta", "Risk", "Hesap", "Matematik", "İstatistik"]),
    ("Biyolog", ["Canlı", "Bilim", "Doğa", "Hücre", "Laboratuvar"]),
    ("Jeolog", ["Yer", "Kaya", "Deprem", "Bilim", "Toprak"]),
    ("Astronom", ["Yıldız", "Gezegen", "Uzay", "Teleskop", "Gök"]),
    ("Sosyolog", ["Toplum", "İnsan", "Davranış", "Bilim", "Araştırma"]),
    ("Filozof", ["Düşünce", "Felsefe", "Bilgi", "Sorgulamak", "Mantık"]),
    ("Diplomat", ["Ülke", "Temsil", "Elçi", "Dışişleri", "Siyaset"]),
    ("Çevirmen", ["Dil", "Tercüme", "Yabancı", "Konuşmak", "Yazmak"]),
    ("Rehber", ["Turist", "Gezmek", "Anlatmak", "Seyahat", "Bilgi"]),
    ("Kurye", ["Paket", "Teslim", "Motor", "Hızlı", "Kargo"]),
    ("Emlakçı", ["Ev", "Satmak", "Kiralık", "Daire", "Tapu"]),
    ("Marangoz", ["Ahşap", "Tahta", "Mobilya", "Testere", "Usta"]),
    ("Tesisatçı", ["Su", "Boru", "Tamir", "Musluk", "Kaçak"]),
    ("Elektrikçi", ["Kablo", "Ampul", "Priz", "Tamir", "Işık"]),
    ("Bahçıvan", ["Çiçek", "Bahçe", "Toprak", "Sulamak", "Ağaç"]),
]

# ------------------------------------------
# SOFTWARE (YAZILIM)
# ------------------------------------------
software_easy = [
    ("Bilgisayar", ["Ekran", "Klavye", "Mouse", "İnternet", "Teknoloji"]),
    ("İnternet", ["Web", "Site", "Online", "Bağlantı", "Wifi"]),
    ("Klavye", ["Tuş", "Yazmak", "Harf", "Bilgisayar", "QWERTY"]),
    ("Mouse", ["Fare", "Tık", "İmleç", "Bilgisayar", "Kaydırmak"]),
    ("Ekran", ["Monitör", "Görüntü", "Televizyon", "Piksel", "Bilgisayar"]),
    ("Oyun", ["Eğlence", "Konsol", "Bilgisayar", "Gamer", "PlayStation"]),
    ("Kod", ["Yazılım", "Programlama", "Satır", "Bilgisayar", "Dil"]),
    ("Hacker", ["Siber", "Güvenlik", "Kırmak", "Bilgisayar", "Siyah"]),
    ("Virüs", ["Zararlı", "Bulaşmak", "Antivirüs", "Bilgisayar", "Hasta"]),
    ("Şifre", ["Parola", "Gizli", "Giriş", "Güvenlik", "Unutmak"]),
    ("Email", ["Posta", "Göndermek", "İnternet", "Mesaj", "@"]),
    ("Google", ["Arama", "Motor", "İnternet", "Bulmak", "Site"]),
    ("YouTube", ["Video", "İzlemek", "Kanal", "Abone", "İnternet"]),
    ("Facebook", ["Sosyal", "Medya", "Arkadaş", "Paylaşmak", "Mavi"]),
    ("Instagram", ["Fotoğraf", "Hikaye", "Takip", "Beğeni", "Sosyal"]),
    ("Twitter", ["Tweet", "Kuş", "Mavi", "Sosyal", "Medya"]),
    ("WhatsApp", ["Mesaj", "Arama", "Yeşil", "Uygulama", "Telefon"]),
    ("Wifi", ["Kablosuz", "İnternet", "Bağlantı", "Modem", "Şifre"]),
    ("Tablet", ["Dokunmatik", "iPad", "Bilgisayar", "Ekran", "Büyük"]),
    ("Laptop", ["Dizüstü", "Bilgisayar", "Taşınabilir", "Şarj", "Klavye"]),
]

software_medium = [
    ("Algorithm", ["Kod", "Matematik", "Sıralama", "Mantık", "Adım"]),
    ("Bug", ["Hata", "Böcek", "Kod", "Düzeltmek", "Yazılım"]),
    ("Database", ["Veri", "SQL", "Tablo", "Saklamak", "Bilgi"]),
    ("Frontend", ["Tasarım", "Arayüz", "Kullanıcı", "HTML", "CSS"]),
    ("Server", ["Sunucu", "Veri", "İnternet", "Barındırmak", "Cloud"]),
    ("Cloud", ["Bulut", "Depolama", "İnternet", "AWS", "Azure"]),
    ("App", ["Uygulama", "Mobil", "Telefon", "İndirmek", "Store"]),
    ("Browser", ["Tarayıcı", "Chrome", "İnternet", "Gezinmek", "Site"]),
    ("Cookie", ["Çerez", "Veri", "Site", "İzlemek", "Tarayıcı"]),
    ("Firewall", ["Duvar", "Güvenlik", "Ağ", "Koruma", "Engel"]),
    ("Linux", ["İşletim Sistemi", "Penguen", "Açık Kaynak", "Windows", "Terminal"]),
    ("Windows", ["İşletim Sistemi", "Microsoft", "Pencere", "PC", "Bill Gates"]),
    ("Apple", ["Mac", "iPhone", "Elma", "Steve Jobs", "iOS"]),
    ("Android", ["Google", "Telefon", "Mobil", "Robot", "Samsung"]),
    ("Java", ["Dil", "Kahve", "Kod", "Programlama", "Sınıf"]),
    ("Python", ["Dil", "Yılan", "Kod", "Programlama", "Veri"]),
    ("HTML", ["Web", "Site", "Dil", "Etiket", "Tasarım"]),
    ("CSS", ["Stil", "Tasarım", "Renk", "Web", "Görünüm"]),
    ("SQL", ["Veritabanı", "Sorgu", "Dil", "Veri", "Tablo"]),
    ("Git", ["Versiyon", "Kontrol", "Depo", "Github", "Commit"]),
]

software_hard = [
    ("Backend", ["Sunucu", "API", "Veritabanı", "Arka Plan", "Logic"]),
    ("API", ["Arayüz", "Bağlantı", "Veri", "Entegrasyon", "Rest"]),
    ("Framework", ["Çatı", "Kütüphane", "Yapı", "Kod", "React"]),
    ("Compiler", ["Derleyici", "Kod", "Çevirmek", "Makine", "Dil"]),
    ("Encryption", ["Şifreleme", "Güvenlik", "Kripto", "Gizli", "Veri"]),
    ("Blockchain", ["Zincir", "Kripto", "Bitcoin", "Dağıtık", "Veri"]),
    ("Machine Learning", ["Yapay Zeka", "Öğrenme", "Veri", "Model", "Algoritma"]),
    ("Docker", ["Konteyner", "Sanal", "Dağıtım", "Gemi", "Balina"]),
    ("Kubernetes", ["Orkestrasyon", "Konteyner", "Google", "Yönetim", "Cluster"]),
    ("Open Source", ["Açık Kaynak", "Kod", "Ücretsiz", "Topluluk", "Lisans"]),
    ("Full Stack", ["Frontend", "Backend", "Geliştirici", "Tümü", "Web"]),
    ("DevOps", ["Geliştirme", "Operasyon", "Süreç", "Otomasyon", "CI/CD"]),
    ("Agile", ["Çevik", "Yöntem", "Scrum", "Sprint", "Yazılım"]),
    ("Scrum", ["Toplantı", "Sprint", "Agile", "Yöntem", "Takım"]),
    ("Debug", ["Hata", "Ayıklamak", "Kod", "Düzeltmek", "Test"]),
]

# ------------------------------------------
# SPORTS (SPOR)
# ------------------------------------------
sports_easy = [
    ("Futbol", ["Top", "Gol", "Kale", "Saha", "11"]),
    ("Basketbol", ["Pota", "Smaç", "Top", "5", "Salon"]),
    ("Voleybol", ["File", "Smaç", "Top", "6", "Plaj"]),
    ("Tenis", ["Raket", "Top", "Kort", "File", "Wimbledon"]),
    ("Yüzme", ["Havuz", "Su", "Mayo", "Kulaç", "Bone"]),
    ("Koşu", ["Yarış", "Hız", "Atletizm", "Maraton", "Ayakkabı"]),
    ("Boks", ["Eldiven", "Ring", "Yumruk", "Nakavt", "Dövüş"]),
    ("Güreş", ["Minder", "Spor", "Tuş", "Yağlı", "Ata"]),
    ("Kayak", ["Kar", "Kış", "Dağ", "Kızak", "Bot"]),
    ("Bisiklet", ["Pedal", "Tekerlek", "Sürmek", "Kask", "Zincir"]),
    ("Golf", ["Sopa", "Delik", "Çim", "Top", "Zengin"]),
    ("Masa Tenisi", ["Pinpon", "Raket", "Masa", "Küçük", "File"]),
    ("Halter", ["Ağırlık", "Kaldırmak", "Bar", "Güç", "Naim"]),
    ("Okçuluk", ["Yay", "Ok", "Hedef", "Atmak", "Mete Gazoz"]),
    ("Bowling", ["Labut", "Top", "Devirmek", "Salon", "Strike"]),
]

sports_medium = [
    ("Penaltı", ["Futbol", "Gol", "Kaleci", "Ceza Sahası", "Vuruş"]),
    ("Ofsayt", ["Futbol", "Bayrak", "Hakem", "İleri", "Pas"]),
    ("Korner", ["Köşe", "Vuruş", "Futbol", "Kale", "Top"]),
    ("Faul", ["Hata", "Düdük", "Hakem", "Ceza", "Kural"]),
    ("Sarı Kart", ["Uyarı", "Hakem", "Futbol", "Ceza", "Renk"]),
    ("Kırmızı Kart", ["İhraç", "Hakem", "Futbol", "Oyun Dışı", "Renk"]),
    ("Smaç", ["Basketbol", "Pota", "Zıplamak", "Sayı", "El"]),
    ("Turnike", ["Basketbol", "Sayı", "Adım", "Pota", "Atış"]),
    ("Üçlük", ["Basketbol", "Sayı", "Çizgi", "Uzak", "Atış"]),
    ("Servis", ["Başlamak", "Voleybol", "Tenis", "Atış", "Top"]),
    ("Manşet", ["Voleybol", "Kol", "Vuruş", "Pas", "Top"]),
    ("Blok", ["Voleybol", "File", "Engel", "Zıplamak", "El"]),
    ("Ace", ["Tenis", "Servis", "Sayı", "Raket", "Vuruş"]),
    ("Tie-break", ["Uzatma", "Tenis", "Voleybol", "Set", "Beraberlik"]),
    ("Nakavt", ["Boks", "Yumruk", "Yerde", "Bitmek", "Saymak"]),
]

sports_hard = [
    ("Hattrick", ["Üç", "Gol", "Futbol", "Maç", "Oyuncu"]),
    ("Asist", ["Pas", "Gol", "Yardım", "Futbol", "Basketbol"]),
    ("Rebound", ["Basketbol", "Top", "Pota", "Sekmek", "Almak"]),
    ("Libero", ["Voleybol", "Forma", "Savunma", "Farklı", "Oyuncu"]),
    ("Grand Slam", ["Tenis", "Turnuva", "Büyük", "Dört", "Şampiyon"]),
    ("Pole Pozisyonu", ["Formula 1", "Yarış", "Birinci", "Sıralama", "Başlangıç"]),
    ("Pit Stop", ["Formula 1", "Lastik", "Durmak", "Değişim", "Hız"]),
    ("Deplasman", ["Misafir", "Saha", "Dışarı", "Maç", "Seyirci"]),
    ("Derbi", ["Maç", "Ezeli", "Rakip", "Şehir", "Fenerbahçe Galatasaray"]),
    ("Röveşata", ["Futbol", "Vuruş", "Hava", "Ters", "Gol"]),
    ("Panenka", ["Penaltı", "Aşırtma", "Vuruş", "Futbol", "Kaleci"]),
    ("Alley-oop", ["Basketbol", "Pas", "Havada", "Smaç", "Takım"]),
    ("Touchdown", ["Amerikan Futbolu", "Sayı", "Çizgi", "Top", "Gol"]),
    ("Home Run", ["Beyzbol", "Vuruş", "Sayı", "Dışarı", "Sopa"]),
    ("Ippon", ["Judo", "Puan", "Tam", "Sırt", "Bitmek"]),
]

# ------------------------------------------
# MOVIES (FİLM)
# ------------------------------------------
movies_easy = [
    ("Titanic", ["Gemi", "Buzdağı", "Batmak", "Leonardo", "Aşk"]),
    ("Avatar", ["Mavi", "Uzaylı", "Pandora", "Film", "Kuyruk"]),
    ("Harry Potter", ["Büyü", "Asa", "Okul", "Gözlük", "Yara"]),
    ("Matrix", ["Kırmızı", "Hap", "Simülasyon", "Neo", "Siyah"]),
    ("Joker", ["Batman", "Palyaço", "Kötü", "Gülmek", "Gotham"]),
    ("Batman", ["Yarasa", "Kahraman", "Gotham", "Joker", "Zengin"]),
    ("Superman", ["Uçmak", "Güçlü", "Kırmızı", "Pelerin", "Kripton"]),
    ("Örümcek Adam", ["Ağ", "Isırık", "Kırmızı", "Kahraman", "Duvar"]),
    ("Yüzüklerin Efendisi", ["Yüzük", "Hobbit", "Orta Dünya", "Gandalf", "Elf"]),
    ("Star Wars", ["Yıldız", "Savaş", "Işın Kılıcı", "Uzay", "Jedi"]),
    ("Buz Devri", ["Mamut", "Sincap", "Fındık", "Buz", "Animasyon"]),
    ("Shrek", ["Yeşil", "Dev", "Eşek", "Prenses", "Bataklık"]),
    ("Oyuncak Hikayesi", ["Oyuncak", "Kovboy", "Uzaylı", "Buzz", "Woody"]),
    ("Aslan Kral", ["Simba", "Aslan", "Afrika", "Kral", "Amca"]),
    ("Nemo", ["Balık", "Kayıp", "Baba", "Okyanus", "Turuncu"]),
]

movies_medium = [
    ("Inception", ["Rüya", "Uyku", "Leonardo", "Topaç", "Bilinçaltı"]),
    ("Interstellar", ["Uzay", "Delik", "Zaman", "Baba", "Mısır"]),
    ("Fight Club", ["Dövüş", "Sabun", "Brad Pitt", "Kural", "Kulüp"]),
    ("Pulp Fiction", ["Tarantino", "Dans", "Siyah", "Çanta", "Film"]),
    ("Godfather", ["Baba", "Mafya", "İtalya", "Teklif", "Aile"]),
    ("Forrest Gump", ["Koşmak", "Çikolata", "Kutu", "Tom Hanks", "Saf"]),
    ("Gladyatör", ["Roma", "Savaş", "Kılıç", "Arena", "İmparator"]),
    ("Terminatör", ["Robot", "Gelecek", "Arnold", "Makine", "Yok Etmek"]),
    ("Rocky", ["Boks", "Dövüş", "İtalyan", "Şampiyon", "Merdiven"]),
    ("Geleceğe Dönüş", ["Zaman", "Araba", "Doktor", "Geçmiş", "DeLorean"]),
    ("Karayip Korsanları", ["Korsan", "Gemi", "Jack Sparrow", "Deniz", "Hazine"]),
    ("Hızlı ve Öfkeli", ["Araba", "Yarış", "Hız", "Aile", "Aksiyon"]),
    ("Hababam Sınıfı", ["Okul", "Komedi", "İnek Şaban", "Mahmut Hoca", "Kopya"]),
    ("Tosun Paşa", ["Hamam", "Yeşilçam", "Kemal Sunal", "Tellioğulları", "Paşa"]),
    ("Süt Kardeşler", ["Gulyabani", "Korku", "Komedi", "Şaban", "Ramazan"]),
]

movies_hard = [
    ("Yönetmen", ["Film", "Kamera", "Motor", "Kestik", "Set"]),
    ("Senaryo", ["Yazmak", "Hikaye", "Metin", "Diyalog", "Film"]),
    ("Kurgu", ["Montaj", "Kesmek", "Birleştirmek", "Sahne", "Edit"]),
    ("Dublör", ["Tehlikeli", "Sahne", "Yerine", "Aksiyon", "Atlamak"]),
    ("Figüran", ["Arka", "Rol", "Konuşmaz", "Kalabalık", "Oyuncu"]),
    ("Oscar", ["Ödül", "Heykel", "Altın", "Film", "Tören"]),
    ("Cannes", ["Festival", "Fransa", "Film", "Ödül", "Palmiye"]),
    ("IMDb", ["Puan", "Site", "Film", "Liste", "Yıldız"]),
    ("Gişe", ["Sinema", "Para", "Bilet", "Rekor", "Hasılat"]),
    ("Fragman", ["Tanıtım", "Kısa", "Video", "Film", "Gelecek"]),
    ("Spoiler", ["Söylemek", "Son", "Sürpriz", "Bilgi", "Keyif"]),
    ("Cameo", ["Kısa", "Görünmek", "Ünlü", "Sürpriz", "Rol"]),
    ("Spin-off", ["Yan", "Hikaye", "Dizi", "Karakter", "Ayrı"]),
    ("Remake", ["Yeniden", "Yapım", "Eski", "Film", "Tekrar"]),
    ("Sequel", ["Devam", "Film", "İkinci", "Seri", "Sonra"]),
]

# ------------------------------------------
# GEOGRAPHY (COĞRAFYA)
# ------------------------------------------
geography_easy = [
    ("Türkiye", ["Ülke", "Ankara", "İstanbul", "Bayrak", "Vatan"]),
    ("İstanbul", ["Boğaz", "Şehir", "Köprü", "Tarih", "Kalabalık"]),
    ("Ankara", ["Başkent", "Anıtkabir", "Şehir", "Meclis", "Türkiye"]),
    ("İzmir", ["Ege", "Deniz", "Boyoz", "Saat Kulesi", "Şehir"]),
    ("Antalya", ["Turizm", "Deniz", "Yaz", "Tatil", "Akdeniz"]),
    ("Paris", ["Fransa", "Eyfel", "Şehir", "Başkent", "Avrupa"]),
    ("Londra", ["İngiltere", "Saat", "Kraliçe", "Yağmur", "Başkent"]),
    ("New York", ["Amerika", "Özgürlük", "Heykel", "Şehir", "Bina"]),
    ("Çin", ["Asya", "Kalabalık", "Duvar", "Pirinç", "Ülke"]),
    ("Japonya", ["Ada", "Sushi", "Teknoloji", "Asya", "Tokyo"]),
    ("Mısır", ["Piramit", "Firavun", "Çöl", "Afrika", "Nil"]),
    ("İtalya", ["Pizza", "Makarna", "Roma", "Çizme", "Avrupa"]),
    ("Almanya", ["Avrupa", "Araba", "Berlin", "Ülke", "Gurbetçi"]),
    ("Rusya", ["Soğuk", "Büyük", "Moskova", "Votka", "Ülke"]),
    ("Brezilya", ["Futbol", "Güney Amerika", "Samba", "Amazon", "Rio"]),
]

geography_medium = [
    ("Kıta", ["Asya", "Avrupa", "Afrika", "Büyük", "Kara"]),
    ("Okyanus", ["Deniz", "Büyük", "Su", "Pasifik", "Atlas"]),
    ("Dağ", ["Yüksek", "Zirve", "Tırmanmak", "Ağrı", "Everest"]),
    ("Nehir", ["Su", "Akarsu", "Uzun", "Nil", "Fırat"]),
    ("Göl", ["Su", "Durgun", "Van", "Tuz", "Tatlı"]),
    ("Ada", ["Deniz", "Kara", "Dört", "Taraf", "Kıbrıs"]),
    ("Yarımada", ["Üç", "Taraf", "Deniz", "Kara", "Türkiye"]),
    ("Çöl", ["Kum", "Sıcak", "Susuz", "Sahra", "Deve"]),
    ("Orman", ["Ağaç", "Yeşil", "Amazon", "Yağmur", "Hayvan"]),
    ("Kutup", ["Soğuk", "Buz", "Kuzey", "Güney", "Ayı"]),
    ("Ekvator", ["Çizgi", "Sıcak", "Dünya", "Orta", "Enlem"]),
    ("Başkent", ["Şehir", "Yönetim", "Merkez", "Ülke", "Ankara"]),
    ("Nüfus", ["İnsan", "Sayı", "Kalabalık", "Yaşamak", "Kişi"]),
    ("Harita", ["Dünya", "Yer", "Yön", "Kağıt", "Atlas"]),
    ("Pusula", ["Yön", "Kuzey", "Güney", "İğne", "Bulmak"]),
]

geography_hard = [
    ("Meridyen", ["Boylam", "Çizgi", "Saat", "Greenwich", "Dünya"]),
    ("Paralel", ["Enlem", "Çizgi", "Ekvator", "Dünya", "Derece"]),
    ("Rakım", ["Yükseklik", "Deniz", "Seviye", "Dağ", "Metre"]),
    ("Debi", ["Akış", "Su", "Nehir", "Hız", "Miktar"]),
    ("Erozyon", ["Toprak", "Aşınma", "Rüzgar", "Su", "Kaybı"]),
    ("Heyelan", ["Toprak", "Kayma", "Yağmur", "Eğim", "Felaket"]),
    ("Tsunami", ["Dalga", "Deprem", "Deniz", "Japonya", "Felaket"]),
    ("Volkan", ["Yanardağ", "Lav", "Patlama", "Kül", "Dağ"]),
    ("Fay Hattı", ["Deprem", "Kırık", "Yer", "Hareket", "Sarsıntı"]),
    ("Atmosfer", ["Hava", "Katman", "Gaz", "Dünya", "Nefes"]),
    ("İklim", ["Hava", "Sıcaklık", "Yağış", "Uzun", "Bölge"]),
    ("Muson", ["Yağmur", "Asya", "Rüzgar", "Yaz", "İklim"]),
    ("Vaha", ["Çöl", "Su", "Yeşil", "Ağaç", "Hayat"]),
    ("Kanyon", ["Vadi", "Derin", "Kaya", "Amerika", "Nehir"]),
    ("Fiyord", ["Norveç", "Körfez", "Buzul", "Deniz", "Kıyı"]),
]

# ------------------------------------------
# GENERAL (GENEL)
# ------------------------------------------
general_easy = [
    ("Okul", ["Öğrenci", "Öğretmen", "Sınıf", "Ders", "Zil"]),
    ("Tatil", ["Yaz", "Deniz", "Güneş", "Dinlenmek", "Okul"]),
    ("Müzik", ["Şarkı", "Dinlemek", "Nota", "Ses", "Radyo"]),
    ("Renk", ["Kırmızı", "Mavi", "Sarı", "Boya", "Gökkuşağı"]),
    ("Para", ["Lira", "Dolar", "Kağıt", "Harcamak", "Cüzdan"]),
    ("Zaman", ["Saat", "Dakika", "Geçmek", "Gün", "Yıl"]),
    ("Aile", ["Anne", "Baba", "Çocuk", "Kardeş", "Ev"]),
    ("Arkadaş", ["Dost", "Oyun", "Sevmek", "Güven", "Okul"]),
    ("Oyun", ["Eğlence", "Çocuk", "Park", "Bilgisayar", "Saklambaç"]),
    ("Kitap", ["Okumak", "Sayfa", "Bilgi", "Hikaye", "Kütüphane"]),
    ("Bayram", ["Tatil", "Şeker", "Kurban", "El Öpmek", "Ziyaret"]),
    ("Doğum Günü", ["Pasta", "Mum", "Hediye", "Parti", "Yaş"]),
    ("Yılbaşı", ["Aralık", "Ocak", "Ağaç", "Hediye", "Noel"]),
    ("Düğün", ["Gelin", "Damat", "Evlenmek", "Tören", "Halay"]),
    ("Cenaze", ["Ölüm", "Mezar", "Tören", "Ağlamak", "Toprak"]),
]

general_medium = [
    ("Demokrasi", ["Seçim", "Halk", "Oy", "Yönetim", "Özgürlük"]),
    ("Adalet", ["Hukuk", "Mahkeme", "Eşitlik", "Terazi", "Hak"]),
    ("Özgürlük", ["Hürriyet", "Bağımsızlık", "Kuş", "Hapis", "İrade"]),
    ("Barış", ["Savaş", "Güvercin", "Huzur", "Anlaşma", "Dünya"]),
    ("Savaş", ["Barış", "Silah", "Asker", "Ölüm", "Çatışma"]),
    ("Ekonomi", ["Para", "Borsa", "Dolar", "Enflasyon", "Ticaret"]),
    ("Kültür", ["Sanat", "Gelenek", "Toplum", "Yaşam", "Miras"]),
    ("Sanat", ["Resim", "Müzik", "Tiyatro", "Eser", "Yaratıcılık"]),
    ("Bilim", ["Deney", "Araştırma", "Teknoloji", "Bilgi", "Gerçek"]),
    ("Tarih", ["Geçmiş", "Olay", "Zaman", "Eski", "Ders"]),
    ("Gelecek", ["Zaman", "Yarın", "Plan", "Hayal", "İleri"]),
    ("Hayal", ["Rüya", "Düşünmek", "Gerçek", "Umut", "Gelecek"]),
    ("Başarı", ["Kazanmak", "Çalışmak", "Hedef", "Sonuç", "Mutluluk"]),
    ("Mutluluk", ["Huzur", "Gülmek", "Sevinç", "Duygu", "Üzüntü"]),
    ("Korku", ["Karanlık", "Ürkmek", "Cesaret", "Duygu", "Kaçmak"]),
]

general_hard = [
    ("Paradoks", ["Çelişki", "Mantık", "Döngü", "İmkansız", "Durum"]),
    ("Metafor", ["Benzetme", "Mecaz", "Anlam", "Edebiyat", "Söz"]),
    ("İroni", ["Ters", "Alay", "Durum", "Komik", "Söz"]),
    ("Empati", ["Duygu", "Anlamak", "Başkası", "Hissetmek", "Yerine"]),
    ("Nostalji", ["Geçmiş", "Özlem", "Eski", "Hatıra", "Duygu"]),
    ("Melankoli", ["Hüzün", "Mutsuzluk", "Duygu", "Depresyon", "Karanlık"]),
    ("Ütopya", ["Hayal", "Mükemmel", "Dünya", "Gelecek", "İmkansız"]),
    ("Distopya", ["Kötü", "Gelecek", "Dünya", "Karanlık", "Baskı"]),
    ("Kaos", ["Karmaşa", "Düzen", "Karışıklık", "Kargaşa", "Olay"]),
    ("Teori", ["Kuram", "Bilim", "Fikir", "Kanıt", "Pratik"]),
    ("Hipotez", ["Varsayım", "Deney", "Bilim", "Test", "Fikir"]),
    ("Analiz", ["İnceleme", "Detay", "Veri", "Sonuç", "Parça"]),
    ("Sentez", ["Birleştirme", "Bütün", "Parça", "Sonuç", "Oluşum"]),
    ("Strateji", ["Plan", "Taktik", "Hedef", "Yol", "Savaş"]),
    ("Vizyon", ["Görüş", "Gelecek", "Hedef", "Bakış", "Ufuk"]),
]

# ==========================================
# GENERATION LOGIC
# ==========================================

def generate_bulk_data():
    categories = {
        "animals": {"easy": animals_easy, "medium": animals_medium, "hard": animals_hard},
        "food": {"easy": food_easy, "medium": food_medium, "hard": food_hard},
        "items": {"easy": items_easy, "medium": items_medium, "hard": items_hard},
        "professions": {"easy": professions_easy, "medium": professions_medium, "hard": professions_hard},
        "software": {"easy": software_easy, "medium": software_medium, "hard": software_hard},
        "sports": {"easy": sports_easy, "medium": sports_medium, "hard": sports_hard},
        "movies": {"easy": movies_easy, "medium": movies_medium, "hard": movies_hard},
        "geography": {"easy": geography_easy, "medium": geography_medium, "hard": geography_hard},
        "general": {"easy": general_easy, "medium": general_medium, "hard": general_hard}
    }

    final_words = []
    id_counter = 1

    for cat, diff_dict in categories.items():
        for diff, word_list in diff_dict.items():
            for word, forbidden in word_list:
                final_words.append(create_card(id_counter, word, forbidden, cat, diff))
                id_counter += 1
                
    return final_words

if __name__ == "__main__":
    words = generate_bulk_data()
    
    # Ensure directory exists
    os.makedirs('assets/data', exist_ok=True)
    
    with open('assets/data/words.json', 'w', encoding='utf-8') as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
    
    print(f"Generated {len(words)} REAL words.")
