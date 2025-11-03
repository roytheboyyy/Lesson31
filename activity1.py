class myclass:
    __privateVar = 27
    def _privMeth(self):
        print("im inside class myClass")


    def hello(self):
            print("private var val:" ,myclass.__privateVar)
foo = myclass()
foo.hello()
foo.__privMeth()