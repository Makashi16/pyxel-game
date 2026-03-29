import time, pyxel
class SPELL1:
    def __init__(self, owner):
        self.x = 0
        self.y = 0
        self.lvl = 1
        self.coulddown = 1.5
        self.time = 0
        self.wait = 0
        self.pressed = False
        self.owner = owner
        self.here = False

    def getVector(self, p1, p2):
        """ get vector coordinate from object p1 to object p2
            : input : player1 (obj), player2 (obj)
            : output : vector(x, y)(tuple)
         """
        x1 = p1.x
        y1 = p1.y
        x2 = p2.x
        y2 = p2.y
        return x2 - x1, y2 - y1
    def dmg(self, p):
            return self.lvl
    def launch(self, o, p):
        v = self.getVector(o, p)
        g = (v[0]**2+v[1]**2)**0.5
        if g < 100:
            while g > 10:
                self.here = True
                if v[0] < 0:
                    self.owner.move_x(-1)
                    p.lookingAtLeft = True
                else:
                    self.owner.move_x(1)
                if v[1] < 0:
                    self.owner.move_y(-1)
                    p.lookingAtLeft = False
                else:
                    self.owner.move_y(1)

                v = self.getVector(o, p)
                g = (v[0]**2+v[1]**2)**0.5
            self.here = False


    def update(self, p):
        if pyxel.btnr(pyxel.KEY_J):
            self.launch(self.owner, p)

