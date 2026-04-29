class Vehicle:
     engine_capacity="OHP"
     no_tyres=0      
     def set_engine_capacity(self,ec,ty):
         self.engine_capacity=ec  
         self.no_tyres=ty
class car(Vehicle): 
    brand="no brand"
    def set_brand(self,brand_name):
        self.brand=brand=brand_name 
    def display_car(self):
         print(self.engine_capacity)               
         print(self.no_tyres) 
         print(self.brand)
maruthi=car()
maruthi.set_engine_capacity('900HP',4)
maruthi.set_brand('suzuki')
maruthi.display_car()         
              