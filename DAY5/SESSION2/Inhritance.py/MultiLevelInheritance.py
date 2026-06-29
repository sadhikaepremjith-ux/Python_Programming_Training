class grandfather:
    def skill(self):
        print("reading current affairs")
class father(grandfather):
    def fatherskill(self):
        print("makes money")        
class son(father):
    def sonskill(self):
        print("1.watching reels\n2.sleeping\n3.studying") 

#INHERITANCE OF SON
son=son()
son.sonskill()
son.fatherskill()