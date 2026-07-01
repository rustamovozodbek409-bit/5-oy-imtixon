1. Virtual muhit nima uchun kerak? U qanday muammoni hal qiladi?
Virtual muhit (venv) bizga har bitta loyiha uchun alohida kutubxonalar to'plamini yig'ishga yordam beradi. 
U loyihamizni kompyuterning o'zidagi global dasturlardan ajratib qo'yadi. 
Virtual muhit versiyalar o'rtasidagi urush (konflikt) muammosini hal qiladi. 
Masalan, bitta kompyuterda eski Django va yangi Djangoda yozilgan ikkita loyihani bir-biriga 
xalaqit bermasdan bemalol ishlatishimiz mumkin bo'ladi.

2. makemigrations va migrate buyruqlarining farqi nimada? Ular ma'lumotlar bazasi bilan qanday ishlaydi?
makemigrations — bu biz models.py faylida yaratgan yoki o'zgartirgan modellarimizni ko'rib 
chiqadi va ularni bazaga tushuntirish uchun o'tish faylini (migratsiyani) tayyorlaydi. 
Lekin bu buyruq hali bazada jadval ochmaydi, shunchaki reja chizadi.

migrate — esa tayyor bo'lgan o'sha reja fayllarini olib, ma'lumotlar bazasida (db.sqlite3 faylida) haqiqiy jadvallarni va ustunlarni yaratib beradi.

3. Django'da ForeignKey da on_delete=models.CASCADE nima vazifani bajaradi? Agar Muallif o'chirilsa, uning Yozuvlari bilan nima bo'ladi?
on_delete=models.CASCADE buyrug'i zanjirsimon o'chirish vazifasini bajaradi. Agar biz bazadan qaysidir Muallifni o'chirib yuborsak, unga tegishli bo'lgan barcha Yozuvlar ham bazadan avtomatik ravishda birga o'chib ketadi. Bu narsa ma'lumotlar bazasida egasiz, yetim yozuvlar qolib ketmasligi va chalkashlik bo'lmasligi uchun juda muhim hisoblanadi.