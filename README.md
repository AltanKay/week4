# Question 1

Bu Rectangle örneği, bir sınıfın (class) veriyi (width, height) ve o veriye bağlı işlemleri (area, perimeter) tek bir yapıda nasıl topladığını gayet temiz gösterir.

# Koddaki Parçaların Görevi

# __init__(self, width: int, height: int): 

Rectangle(5, 7) çağrıldığında otomatik çalışır. Gelen 5 ve 7 değerlerini, oluşturulan nesnenin (self) kendi width ve height özelliklerine kaydeder.

# self: 

Oluşturulan her dikdörtgen nesnesinin kendi kopyasını temsil eder. İki ayrı dikdörtgen (r1 = Rectangle(2, 3) ve r2 = Rectangle(10, 20)) üretirseniz, self.width biri için 2, diğeri için 10 olur.

# area(self) ve perimeter(self): 

Nesnenin kendi self.width ve self.height verilerini kullanarak hesaplama yapan metotlardır. Dışarıdan parametre almalarına gerek kalmaz çünkü veri zaten nesnenin içinde durur.

# Tip ipuçları (: int, -> int): 

Python kodu çalıştırırken zorunlu kural koymaz; okunabilirliği artırır ve editörlerin/araçların olası tip hatalarını erken yakalamasına yardımcı olur.

Küçük Bir Geliştirme Notu
Şu an width veya height için negatif ya da sıfır değer girilirse (örneğin Rectangle(-5, 7)) sınıf bunu engellemez; alan -35 çıkar. Gerçek bir uygulamada __init__ içinde basit bir kontrol ekleyerek geçersiz boyutları engelleyebilirsiniz.

Özellikler: width (tam sayı) ve height (tam sayı)

Metotlar:

area(self): Alanı (width * height) döndürür.

perimeter(self): Çevreyi (2 * (width + height)) döndürür.

Nesne oluşturma: width = 5 ve height = 7 ile bir Rectangle nesnesi oluşturup alan ve çevresini yazdırma.

Metotların içinde print yerine return kullanmak daha esnektir; böylece dönen değeri hem ekrana yazdırabilir hem de başka bir işlemde kullanabilirsin.

self, oluşturulan o belirli nesneye (örneğin rect) ait width ve height değerlerine erişmeyi sağlar.

# ...

