class GParent:

    a = 10
    def method1(self):
        print(self.a)
        print("Grand Parent Method")

class Parent(GParent):

    a = 20
    def method1(self):
        print(self.a)
        print("Parent Method")
        print("----------------------------------")


class Child(Parent):

    a=30
    def method1(self):
        print(self.a)
        print("Child Method")
        super().method1()

object1 = GParent()
object1.method1()

object2 = Parent()
object2.method1()

object3 = Child()
object3.method1(3)
