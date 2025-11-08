class reversestring:
    def __init__(self,string):
        self.string = string
    def rev(self):
        return self.string[::-1]
str1 = reversestring(input("Enter string to reverse:"))
print(str1.rev())