"""wrapping data and function in single unit (object)"""
class Fan:
    def __init__(self,color,type):
        self.color=color
        self.type=type
        print(color,type)
        self._company="GFC" #underscore mean protectoor
        self._price=11000
    def showCompany(self):
        print(self._company)
    def getprice(self):
        self.__price=10000
        return (self.__price)
    def setprice(self, month):
        if month >=4 and month<=8:
            self.__price=12000
            return (self.__price)
fan1=Fan("grey","dc")
fan1.showCompany()
f=fan1.getprice()
print(f)
f1=fan1.setprice(3)
print(f1)
    