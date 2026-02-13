class Test:
    def __init__(self,a,b,c=10,d=40, **kwargs):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        add = self.a+self.b+self.c+self.d
        sub = self.a-self.b
        mul = self.a*self.b
        div = self.a/self.b
        # addition = c+d
        print("a:",a,"b:",b,"c:",c,"d:",d)
        print(add,sub,mul, div)

obj = Test(10,4)
obj2 =Test(1,2,3,4)
obj3 =Test(2,2,2)
obj4 =Test(3,3,3)
