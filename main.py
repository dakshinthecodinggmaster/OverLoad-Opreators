
class Overriding:
    def __init__(self,a):
        self.a=a
    def __lt__(self,other):
        if (self.a<other.a):
            print("ob1<ob2")
        else:
            print("ob2<ob1")
    def __eq__(self,other):
        if (self.a==other.a):
            print("ob1==ob2")
        else:
            print("THEY ARE NOT EQUAL")

ob1=Overriding(1)
ob2=Overriding(67)
(ob1<ob2)
(ob1==ob2)