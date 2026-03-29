import pyxel
class Circle_Attack:
    def __init__(self, owner, target):
        """ init """
        self.x = owner.x-12
        self.y = owner.y-12
        self.owner = owner
        self.countdown = 0
        self.target = target
        self.collide = False
        self.co = [((target.x, target.y),(target.x+target.size[0], target.y+target.size[1]))]
        self.here = False
    def dmg(self):
        """ get damage """
        return self.owner.dmgDeal()
    def collider(self, co):
        if self.y + 8 >= co[0][1] and self.x + 8 > co[0][0] and self.x - 8 < co[1][0] and self.y - 8 < co[1][1]:
            self.collide = True
        else:
            self.collide = False
    def update(self):
        """ update """
        self.x, self.y = self.owner.x, self.owner.y
        self.co = [(self.target.x, self.target.y), (self.target.x + self.target.size[0], self.target.y + self.target.size[1])]
        self.collider(self.co)
        if pyxel.btnr(self.owner.key) and pyxel.frame_count - self.countdown >= 30:
            self.here = True
            if self.collide:
                self.countdown = pyxel.frame_count
                self.target.dmgTaken(self.dmg()*10)

        if pyxel.frame_count - self.countdown >= 8:
            self.here = False

