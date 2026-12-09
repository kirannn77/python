class Time1:
    def __init__(self,h,m,s):
        self.__h=h
        self.__m=m
        self.__s=s
    def __add__(self,other):
        sec=self.__s+other.__s
        minute=self.__m+other.__m
        hour=self.__h+other.__h
        minute=minute+sec//60
        sec=sec%60
        hour=hour+minute//60
        minute=minute%60
        return Time1(hour,minute,sec)
    def display(self):
        print(self.__h,":",self.__m,":",self.__s)
t1=Time1(2,45,50)
t2=Time1(3,30,25)
t3=t1+t2
print("first time")
t1.display()
print("second time")
t2.display()
print("total time:")
t3.display()
