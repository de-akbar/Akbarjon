# class Shaxs:
#     def __init__(self, ism, yosh):
        
#         self.__ism = ism
#         self.__yosh = yosh

    
#     def get_ism(self):
#         return self.__ism

#     def get_yosh(self):
#         return self.__yosh

    
#     def set_ism(self, yangi_ism):
#         self.__ism = yangi_ism

#     def set_yosh(self, yangi_yosh):
#         if yangi_yosh >= 0:   
#             self.__yosh = yangi_yosh
#         else:
#             print("Yosh manfiy bo‘lishi mumkin emas!")


# class Talaba(Shaxs):
#     def __init__(self, ism, yosh, fakultet):
#         super().__init__(ism, yosh)
#         self.__fakultet = fakultet

#     def get_fakultet(self):
#         return self.__fakultet

    
#     def set_fakultet(self, yangi_fakultet):
#         self.__fakultet = yangi_fakultet



# shaxs1 = Shaxs("Ali", 25)
# print("Ism:", shaxs1.get_ism())
# print("Yosh:", shaxs1.get_yosh())

# shaxs1.set_yosh(26)
# print("Yangi yosh:", shaxs1.get_yosh())

# talaba1 = Talaba("Dilshod", 20, "Informatika")
# print("Talaba:", talaba1.get_ism(), talaba1.get_yosh(), talaba1.get_fakultet())

# talaba1.set_fakultet("Matematika")
# print("Yangi fakultet:", talaba1.get_fakultet())
# 2class Maktab:
class Maktab:
    def __init__(self, nomi, manzil, talabalar_soni, odamlar_soni):
        self.nomi = nomi
        self.manzil = manzil
        self.talabalar_soni = talabalar_soni
        self.odamlar_soni = odamlar_soni

class Universitet:
    def __init__(self, nomi, fakultetlar_soni, talabalar_soni, odamlar_soni):
        self.nomi = nomi
        self.fakultetlar_soni = fakultetlar_soni
        self.talabalar_soni = talabalar_soni
        self.odamlar_soni = odamlar_soni



maktab1 = Maktab("1-son maktab", "Samarqand", 500, 550)
universitet1 = Universitet("Samarqand Davlat Universiteti", 12, 12000, 13000)


print("Maktab nomi:", maktab1.nomi)
print("Manzili:", maktab1.manzil)
print("Talabalar soni:", maktab1.talabalar_soni)
print("Odamlar soni:", maktab1.odamlar_soni)

print("\nUniversitet nomi:", universitet1.nomi)
print("Fakultetlar soni:", universitet1.fakultetlar_soni)
print("Talabalar soni:", universitet1.talabalar_soni)
print("Odamlar soni:", universitet1.odamlar_soni)

