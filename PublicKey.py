import math 
class PublicKey :
    def __init__(self  ,euler):
        self.euler = euler # q(n) = p-1 * q-1 ensure that encryption and decryption passed correctly 
    def exponent(self):
        numbers = []    
        for i in  range (2 ,self.euler):
            if (math.gcd(i,self.euler) == 1 ):
                numbers.append(i)
                
        return numbers[3]
     
      
     

        
        
