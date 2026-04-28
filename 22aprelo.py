class Transport:
    def __init__ (self, model, color, year, price=450):
        self.model = model
        self.color = color
        self.year = year 
        self.price = price
        

    def add_price(self,narh):
        if self.price >= 450:
            self.price += narh
            return self.price
        else:
            return "ozgtartirlmadi"
     
car = Transport("Malibu" "Oq", 2026)
print(car.add_price(8))

    






























