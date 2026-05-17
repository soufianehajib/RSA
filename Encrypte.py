class Encrypte:

    def __init__(self  ,file,exponent,n):
        self.file = file 
        self.exponent = exponent 
        self.n = n 

    def encrypte (self):
       
        with open(self.file , "r") as f ,open (self.file+".encrypted" ,"w") as encrypteFile  :
            for char in f.read():
                baseletter  = ord(char) #get the ascii code 
                newbase = pow(baseletter ,self.exponent , self.n)
                encrypteFile.write(str(newbase)+" ")

        
    