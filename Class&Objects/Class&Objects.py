class Parent:
    a = 50
    b = 4
    c = 30
    d = 40
    def method1(self):
        print("Method M1 for Addition of",self.a, "&",self.b)
        addition = self.a+self.b
        print(addition)
    def method2(self):
        print("Method M2 for Subtraction of" ,self.c, "&",self.d)
        sub = self.d - self.c
        print(sub)

    def method3(self,e,f):
        print("Method M3 for Multiplication",e,"&",f)
        multiplication = e*f
        print(multiplication)

    def method4(self,a,b):
         self.a = a
         self.b = b
         print("Method M4 for Division" ,a,"&",b)
         div = self.a/self.b
         print(div)

    @staticmethod
    def method5():
        g = 10
        h = 3
        mod = g%h
        print("Static Method used for Mod", mod)

object1 = Parent()
object1.method1()
object1.method2()
object1.method3(2,4)
object1.method4(10,20)
Parent.method5()