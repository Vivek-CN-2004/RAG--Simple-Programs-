class Rupee:
    def __init__(self,amt):
        self.amt = amt

    def __add__(self,other):
        return self.amt +(other.amt*83)

r=Rupee(100)
print(r)
r1=Rupee(200)
print(r1)

print(r+r1)