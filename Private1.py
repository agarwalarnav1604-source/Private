class myClass:
    __privateVar=27;
    def __privMeth(self):
        print("I'am inside a myClass ")
    def hello(self):
        print("Private variable value: ",myClass.__privateVar)
foo=myClass()
foo.hello()
foo.__privMeth()


    
