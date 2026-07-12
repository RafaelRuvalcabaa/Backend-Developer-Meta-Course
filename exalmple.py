class A: 
    def a(self):
        return "A"
class B: 
    def a(self):
        return "B"
class C:
    pass
class D(C,A,B):
    pass

d = D()
print(d.a())