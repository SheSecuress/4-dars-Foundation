class Pharmacy:
    def __init__(self, balance,pharmacy_name, pharmacy_address):
        self.__cash_balance = balance
        self.__pharmacy_name = pharmacy_name 
        self.__pharmacy_address = pharmacy_address
        self.medicines = {}

    def get_medicines_info(self):
        return f"Dori nomi: {self.__pharmacy_name}, manzili: {self.__pharmacy_address}"
    def add_medicine(self, medicine: str, price: float, quantity: int):
        if medicine in self.medicines:
            self.medicines[medicine]["quantity"] += quantity
            self.medicines[medicine]["price"] = price
        else:
            self.medicines[medicine] = {"price": price, "quantity": quantity}
        print(f"{quantity} dona {medicine} dori qo'shildi.")

    def remove_medicine(self, medicine: str):
        if medicine in self.medicines:
            del self.medicines[medicine]
            print(f"{medicine} dori o'chirildi.")
        else: 
            print("Bunday dori topilmadi.")

    def add_money(self, amount: float):
        self.__cash_balance += amount
        print(f"Hisobga {amount} so'm qo'shildi. Joriy balans: {self.__cash_balance} so'm")

    def sell_medicine(self, medicine: str, quantity: int):
        if medicine in self.medicines:
            if self.medicines[medicine]["quantity"] >= quantity:
                self.medicines[medicine]["quantity"] -= quantity
                jami = self.medicines[medicine]["price"] * quantity
                self.__cash_balance += jami 
                print(f"{quantity} dona {medicine} dori sotildi. Jami: {jami} so'm")
                print(f"Hisobga {jami} so'm qo'shildi. Joriy balans: {self.__cash_balance} so'm")
            else:
                print(f"Dorixonada yetarli miqdorda {medicine} yo'q")
        else:
            print(f"Dorixonada {medicine} mavjud emas.")

    def update_medicine_price(self, medicine: str, new_price: float):
        if medicine in self.medicines:
            self.medicines[medicine]["price"] = new_price
            print(f"{medicine} dori narxi yangilandi. Yangi narx: {new_price} so'm")
        else:
            print("Bunday dori topilmadi")

    def check_medicine_stock(self, medicine: str):
        if medicine in self.medicines:
            return self.medicines[medicine]["quantity"]
        return None
    
    def total_medicines_value(self):
        total = 0
        for dori, item in self.medicines.items():
            total += item["price"] * item["quantity"]
        print(f"Dorixonadagi jami dorilar qiymati: {total} so'm")


dorixona = Pharmacy(balance=0, pharmacy_name="Shifokor Dorixonasi", pharmacy_address="Toshkent, O'zbekiston")
dorixona.add_medicine(medicine="Paracetamol", price=2000, quantity=50)
{"Paracetamol": {"price" : 2000, "quantity" : 50}}
# Output: 50 dona Paracetamol dori qo'shildi.

dorixona.add_medicine(medicine="Ibuprofen", price=3000, quantity=30)
# Output: 30 dona Ibuprofen dori qo'shildi.
print(dorixona.get_medicines_info())
# Output:
# Dorixonada mavjud dori-darmonlar:
# Paracetamol - 2000 so'm, 50 dona
# Ibuprofen - 3000 so'm, 30 dona
dorixona.sell_medicine(medicine="Paracetamol", quantity=10)
# Output:
# 10 dona Paracetamol dori sotildi. Jami: 20000 so'm
# Hisobga 20000 so'm qo'shildi. Joriy balans: 20000 so'm
print(dorixona.get_medicines_info())
# Output:
# Dorixonada mavjud dori-darmonlar:
# Paracetamol - 2000 so'm, 40 dona
# Ibuprofen - 3000 so'm, 30 dona
dorixona.remove_medicine(medicine="Ibuprofen")
# Output:
# Ibuprofen dori o'chirildi.
print(dorixona.get_medicines_info())
# Output:
# Dorixonada mavjud dori-darmonlar:
# Paracetamol - 2000 so'm, 40 dona
dorixona.update_medicine_price(medicine="Paracetamol", new_price=2500)
# Output:
# Paracetamol dori narxi yangilandi. Yangi narx: 2500 so'm
print(dorixona.check_medicine_stock(medicine="Paracetamol"))
# Output:
# 40
dorixona.total_medicines_value()
# Output:
# Dorixonadagi jami dorilar qiymati: 100000 so'm