
class Shaxs:
    def __init__(self, ism, familiya, yosh):
        self.ism = ism
        self.familiya = familiya
        self.yosh = yosh

    def __str__(self):
        return f"{self.ism} {self.familiya}, {self.yosh} yoshda"



class Talaba(Shaxs):
    def __init__(self, ism, familiya, yosh, bosqich):
        super().__init__(ism, familiya, yosh)
        self.bosqich = bosqich

    def __str__(self):
        return f"{self.ism} {self.familiya}, {self.bosqich}-bosqich talabasi"

    def __eq__(self, other):
        if not isinstance(other, Talaba):
            return NotImplemented
        return self.bosqich == other.bosqich

    def __lt__(self, other):
        if not isinstance(other, Talaba):
            return NotImplemented
        return self.bosqich < other.bosqich



t1 = Talaba("Golibjon", "Yusupov", 20, 2)
t2 = Talaba("Golibjon", "Yusupov", 21, 3)
t3 = Talaba("Golibjon", "Yusupov", 19, 2)

print(t1)
print(t2)

print(t1 == t3) 
print(t1 != t2)  
print(t1 < t2)  
print(t1 <= t3) 
print(t2 > t1)   
print(t2 >= t3)  