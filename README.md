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
# Question 2. 

This question focuses on storing both a list and a dictionary as instance attributes and writing clean methods to add and display items.

Requirements Recap
Attributes: name, foundation_year, students (list), and teachers (dictionary).

Methods:

add_new_student(self, student_name, student_class) — adds the student's name and class to self.students. (Note: class is a reserved keyword in Python, so use a parameter name like student_class or grade.)

add_new_teacher(self, teacher_name, branch) — adds the teacher's name and branch/major to self.teachers.

view_student_list(self) — displays enrolled students with their names and classes.

view_teacher_list(self) — displays teachers with their names and branches.
Design Choices to Keep in Mind

Storing students as dicts inside self.students: Keeps each student's name and class grouped together clearly while preserving insertion order in a list. (Tuples like (student_name, student_class) also work well.)

Storing teachers in self.teachers ({teacher_name: branch}): Maps each teacher directly to their subject/branch. If two teachers share the exact same name, overwriting a dict key would replace the earlier entry—something worth noting if your test cases only use unique names.

Empty state checks: Handling empty students or teachers avoids silent blank output when displaying lists.

# Question 3 
using inheritance with Shape, Rectangle, and Square.

Requirements Recap
Shape (base class): Has width and height properties.

Rectangle (subclass of Shape): Inherits width and height, and defines calculate_area().

Square (subclass of Shape): Inherits width and height, and defines calculate_area().

Usage: Create a Rectangle instance and a Square instance, set their dimensions, calculate each area with calculate_area(), and print the results.

Key Inheritance Points

super().__init__(side, side) in Square: Calls Shape.__init__ so self.width and self.height are initialized cleanly. If a grader instead instantiates Square(width, height) directly without a custom __init__, Square can inherit Shape.__init__ as-is and still compute self.width * self.height.

Shared method name (calculate_area): Both Rectangle and Square expose calculate_area(), letting you call the same method name on different shape objects.

## * 
Rectangle sınıfında super().__init__(...) yazmamamızın sebebi, alt sınıf kendi __init__ metodunu tanımlamadığında üst sınıfın (Shape) __init__ metodunu otomatik olarak miras almasıdır.

Neden Gerek Yok?
Shape.__init__(self, width, height) zaten işimizi görüyor: Rectangle oluştururken de tıpkı Shape gibi width ve height değerlerini alıyoruz; ekstra bir ilk değer ataması gerekmiyor.

Tekrar yazmaya gerek kalmıyor: Rectangle içinde sadece super().__init__(width, height) çağıracak bir __init__ yazmak fazladan kod olurdu, çünkü Python zaten Rectangle(6, 4) çağrıldığında doğrudan Shape.__init__ metodunu çalıştırır.

Peki Rectangle İçinde super().__init__ Yazarsak Ne Olur?
Hata vermez, tamamen geçerlidir:

### Genelde alt sınıfta __init__ şu durumlarda yazılır:

Square(side) örneğindeki gibi parametre yapısı veya sayısı değişiyorsa (tek kenar alıp width ve height ikisine de aynı değeri vermek gibi).

Alt sınıfa yeni bir özellik eklenecekse (örneğin Vehicle altındaki OffRoadVehicle için four_wheel_drive veya SportsCar için max_speed).

Question 4 

using inheritance with Vehicle, OffRoadVehicle, and SportsCar.

Requirements Recap
Vehicle (base class): Has make (brand), model, and year.

OffRoadVehicle (subclass of Vehicle): Inherits from Vehicle and adds four_wheel_drive.

SportsCar (subclass of Vehicle): Inherits from Vehicle and adds max_speed.

Usage: Create an instance of each class, set their properties, and display those properties.

Key Points
Extending __init__ cleanly: Both OffRoadVehicle and SportsCar call super().__init__(make, model, year) to set the shared attributes, then store their own extra attribute (four_wheel_drive or max_speed).

Overriding display_info(): Defining display_info() on each subclass lets every vehicle type print its own extra property alongside make, model, and year.

# Question 5 

using composition (putting a Customer instance inside an Account instance) along with balance and withdrawal checks.

Requirements Recap
Customer class:

Attributes: name, surname, tc_identification, phone

Method: display_information() — displays the customer's name, surname, TR ID number, and phone number

Account class:

Attributes: customer (a Customer instance), account_number, balance (defaulting to 0 if not passed)

Methods:

deposit(amount) — deposits money into the account

money_check(amount) — withdraws money only if sufficient balance exists; otherwise blocks the transaction and prints a message

display_balance() — displays the current account balance

Key Design Points
Composition (Account.customer = customer1): Instead of inheriting from Customer, an account has a customer, so account1.customer gives direct access to Customer attributes and display_information().

Guard checks in deposit() and money_check(): Rejecting non-positive amounts and checking amount > self.balance before subtracting keeps self.balance safe from going negative.