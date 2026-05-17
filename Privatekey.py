import math 
class Privatekey :
    def __init__(self ,euler , exponent):
        self.euler = euler 
        self.exponent = exponent 
    def exponentPrivate(self):
        d = pow(self.exponent , -1, self.euler)
        return d 
    
                
     
      
     

        
        
