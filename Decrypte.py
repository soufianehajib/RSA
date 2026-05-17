class Decrypte:

    def __init__(self  ,file,exponentPrivate,n):
        self.file = file 
        self.exponentPrivate = exponentPrivate 
        self.n = n 

    def decrypte (self):
       
        with open(self.file , "r") as f ,open (self.file+".decrypted" ,"w") as decrypteFile  :
            for char in f.read().split():
                baseletter = int(char)
                newbase = pow(baseletter ,self.exponentPrivate , self.n)
                newchar = chr (newbase) # form the ascii to char 
                decrypteFile.write(newchar)

        
    