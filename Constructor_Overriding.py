
class Demo:
    def __init__(self, num):
        print("2nd constructor")
class Client(Demo):
    def  __init__(self):
        super().__init__(2)
        print("3rd constructor")
obj = Client()