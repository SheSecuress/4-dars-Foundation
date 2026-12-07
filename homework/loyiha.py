def isLeapYear(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def getDay(month, year):
    if month == 2:
        return 29 if isLeapYear(year) else 28
    elif month in [4,6,9,11]:
        return 30
    else:
        return 31
    
def isValidDate(day, month, year):
    if not (1 <= year <= 9999):
        return False
    if not (1 <= month <= 12):
        return False
    days = getDay(month, year)
    if not (1 <= day <= days):
        return False
    return True

class MyDate:
    MONTHS = [
            "Yanvar",
            "Fevral",
            "Mart",
            "Aprel",
            "May",
            "Iyun",
            "Iyul",
            "August",
            "Sentabr",
            "Oktabr",
            "Noyabr",
            "Dekabr"
        ]
    def __init__(self, day,month, year):
        self.setDate(day,month,year)

    def setDate(self,day, month, year):
        if not isValidDate(day,month,year):
            raise ValueError("Xato sana kiritildi")
        self.__day = day 
        self.__month = month 
        self.__year = year

    def __str__(self):
        month = self.MONTHS[self.__month - 1]
        return f"{self.__day:02d} - {month} {self.__year} yil"

    def nextDay(self):
        days = getDay(self.__month, self.__year)
        if self.__day < days:
            self.__day += 1
        else:
            self.__day = 1
            self.nextMonth()
        
    def previousDay(self):
        if self.__day > 1:
            self.__day -= 1
        else:
            self.previousMonth()
            self.__day = getDay(self.__month,self.__year)

    def nextMonth(self):
        if self.__month < 12:
            self.__month += 1
        else:
            self.__month = 1
            self.nextYear()

    def previousMonth(self):
        if self.__month > 1:
            self.__month -= 1
        else:
            self.__month = 12
            self.previousYear()
        
    def nextYear(self):
        if self.__year < 9999:
            self.__year += 1

    def previousYear(self):
        if self.__year > 1:
            self.__year -= 1

    @property
    def day(self):
        return self.__day
    
    @property
    def month(self):
        return self.__month

    @property
    def year(self):
        return self.__year

sana = MyDate(15, 6, 2023)
sana.nextDay()
print(sana)  # 16-Iyun 2023 yil

sana = MyDate(30, 4, 2023)
sana.nextDay()
print(sana)  # 01-May 2023 yil

sana = MyDate(31, 12, 2023)
sana.nextDay()
print(sana)  # 01-Yanvar 2024 yil

sana = MyDate(1, 5, 2023)
sana.previousDay()
print(sana)  # 30-Aprel 2023 yil

sana = MyDate(28, 2, 2024)
sana.nextDay()
print(sana)  # 29-Fevral 2024 yil

sana = MyDate(29, 2, 2024)
sana.nextDay()
print(sana)  # 01-Mart 2024 yil

sana = MyDate(28, 2, 2023)
sana.nextDay()
print(sana)  # 01-Mart 2023 yil

sana = MyDate(1, 1, 2023)
sana.previousDay()
print(sana)  # 31-Dekabr 2022 yil

try:
    sana = MyDate(15, 6, 10000)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!

try:
    sana = MyDate(15, 13, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi

try:
    sana = MyDate(32, 5, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!

sana = MyDate(15, 6, 2023)
sana.setDate(5, 7, 2023)
print(sana)  # 05-Iyul 2023 yil

try:
    sana = MyDate(15, 6, 2023)
    sana.setDate(31, 4, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!
