import pyxel
class SPELL1:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.lvl = 1
        self.here = False
        self.coulddown = 30
        self.time = 0
        self.wait = 0
        self.maxEx = 0
        self.pressed = False
        self.size = (15, 15)
        self.hitbox = [self.x, self.y, self.size[0], self.size[1]]

    def launch(self, x, y):
        self.here = True
        self.x = x - 4
        self.y = y - 7
        self.time = pyxel.frame_count
    def dmg(self, p):
            return p.dmgDeal()

    def KB(self):
            return (self.lvl**0.5)* 6
    def update(self, p):
        if pyxel.btnr(pyxel.KEY_W) and pyxel.frame_count - self.time > self.coulddown and self.maxEx < 2:
            self.pressed = True
            self.maxEx += 1
        else:
            self.pressed = False
        self.hitbox[0], self.hitbox[1] = p.x, p.y
        if self.pressed is False and self.here is True and pyxel.frame_count == self.time+5:
            self.here = False
        if pyxel.frame_count == self.time + 20:
            self.maxEx -= 1


