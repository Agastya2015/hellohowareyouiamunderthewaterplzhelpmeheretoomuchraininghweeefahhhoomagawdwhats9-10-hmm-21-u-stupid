class Rec():
    def __init__(self, l,w):
        self.value = l
        self.width = w
    def rec_area(self):
        return self.lenght*self.width
newRec=Rec(15,20)

print("Area of Rectangle: ", newRec.rec_area())