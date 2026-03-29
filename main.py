import pyxel, player, timeline, breakTime, projectile, spell1, spell2 , random, player2, circle_attack
from projectile import lanchingItem

tl = timeline.TIMELINE()
player1, player2 = player.PLAYER(60, 60, 100, 1, 100), player2.PLAYER(120, 120, 100, 1, 100)
brT = breakTime.BREAKTIME()
sp1 = spell1.SPELL1()
sp2 = spell2.SPELL1(player2)
sp3 = circle_attack.Circle_Attack(player1, player2)
sp4 = circle_attack.Circle_Attack(player2, player1)


class Jeu:
    def __init__(self):
        self.screenSize = 256
        pyxel.init(self.screenSize, self.screenSize, title="game")
        pyxel.load('ressources.pyxres')
        self.size = (10,14)
        self.knife1 = None
        self.knife2 = None
        self.platform = [((46,120),(192,128))]
        self.ingame = True
        self.buffs = brT.buff()
        self.chosen_buff = None
        self.maxEX = 0
        self.win1 = 0
        self.win2 = 0
        pyxel.run(self.update, self.draw)
#################################################################################
    def launch(self, launcher):
        """ control the launching of the player's knife """
        if launcher == player1:
            if self.knife1 is None:
                self.knife1 = lanchingItem(launcher.x + 10, launcher.y, launcher.spd*3, launcher.lookingAtLeft, 15, 7, launcher)
        else:
            if self.knife2 is None:
                self.knife2 = lanchingItem(launcher.x + 10, launcher.y, launcher.spd*3, launcher.lookingAtLeft, 15, 7, launcher)

#################################################################################
    def draw(self):
        pyxel.bltm(0, 0, 0, 0, 0, self.screenSize, self.screenSize)
        for i in range(1, len(player1.stats())-2):
            pyxel.text(30, 191 + i*10, f"{player1.statsName()[i]} : {player1.stats()[i]}", 0)
        for i in range(1, len(player2.stats())-2):
            pyxel.text(180, 191 + i*10, f"{player2.statsName()[i]} : {player2.stats()[i]}", 0)
        if self.ingame:
            pyxel.blt(5, 10, 0, 16, 104, 15, 15, 0)
            pyxel.rect(25, 15, player1.hp, 8, 8)
            pyxel.blt(5, 30, 0, 0, 136, 15, 15, 0)
            pyxel.rect(25, 35, player2.hp, 8, 8)

            #####################################################################
            # Animation
            #####################################################################

            if not player2.lookingAtLeft:
                if player2.isMoving:
                    pyxel.blt(player2.x, player2.y, 0, 32, 120, self.size[0], self.size[1], 7) # mov right

                else:
                    pyxel.blt(player2.x, player2.y, 0, 8, 120, self.size[0], self.size[1], 7) # idle right
            else:
                if player2.isMoving:
                    pyxel.blt(player2.x, player2.y, 0, 42, 120, self.size[0], self.size[1], 7) # mov left

                else:
                    pyxel.blt(player2.x, player2.y, 0, 18, 120, self.size[0], self.size[1], 7) # idle left

            if not player1.lookingAtLeft:
                pyxel.blt(player1.x, player1.y, 0, 16, 0, self.size[0], self.size[1], 7)
            else:
                pyxel.blt(player1.x, player1.y, 0, 26, 0, self.size[0], self.size[1], 7)
            #####################################################################

            if sp3.here:
                pyxel.blt(sp3.x-2, sp3.y, 0, 16, 136, 16, 16, 0)
            if sp4.here:
                pyxel.blt(sp4.x-2, sp4.y, 0, 32, 136, 16, 16, 0)

            if self.knife1 is not None:
                if self.knife1.goToLeft is True:
                    pyxel.blt(self.knife1.x, self.knife1.y, 0, 16, 24, self.knife1.size[0], self.knife1.size[1], 6)
                else:
                    pyxel.blt(self.knife1.x, self.knife1.y, 0, 16, 32, self.knife1.size[0], self.knife1.size[1], 6)
            if self.knife2 is not None:
                if self.knife2.goToLeft is True:
                    pyxel.blt(self.knife2.x, self.knife2.y, 0, 16, 24, self.knife2.size[0], self.knife2.size[1], 6)
                else:
                    pyxel.blt(self.knife2.x, self.knife2.y, 0, 16, 32, self.knife2.size[0], self.knife2.size[1], 6)

            if sp1.here:
                pyxel.blt(sp1.x, sp1.y, 0, 0, 104, 15, 15, 0)

        else:
            for i in range(len(self.buffs)):
                 pyxel.text(115, 201 + i*10, f"{self.buffs[i][0]} : {self.buffs[i][1]}", 0)
###############################################################################################
######################################################################################################
    def hitten(self, obj, who):
        """check in someone is hitten """
        if obj is not None:
                hitb1 = obj.hitbox
                hitb2 = who.hitbox
                collision_x = (hitb1[0] < hitb2[0] + hitb2[2]) and (hitb1[0] + hitb1[2] > hitb2[0])
                collision_y = (hitb1[1] < hitb2[1] + hitb2[3]) and (hitb1[1] + hitb1[3] > hitb2[1])
                if collision_x and collision_y and obj.owner != who:
                    who.dmgTaken(obj.owner.dmgDeal())

########################################################################################################
    def hittenEX(self, g1, g2):
        """check in someone is hitten by the explosion """
        hitb1 = g1.hitbox
        hitb2 = g2.hitbox
        center1 = (hitb1[0]+hitb1[2]/2, hitb1[1]+hitb1[3]/2)
        center2 = (hitb2[0]+hitb2[2]/2, hitb2[1]+hitb2[3]/2)

        if ((center2[0]-center1[0])**2+(center2[1]-center1[1])**2)**0.5 < 10:
            return True
        return False

    ########################################################################################################
    def getVector(self, p1, p2):
        """ get vector coordinate from object p1 to object p2 """
        x1 = p1.x
        y1 = p1.y
        x2 = p2.x
        y2 = p2.y
        return x2 - x1, y2 - y1
    def getVectorXY(self, x1, y1, x2, y2):
        """ get vector coordinate between 2 points """
        return x2 - x1, y2 - y1
#################################################################################
#################################################################################
    def gameover(self):
        """ manage the death """
        if player1.hp <= 0 < player2.hp:
            tl.change_phase()
            self.buffs = brT.buff()
            self.ingame = False
            self.win1 += 1
        elif player2.hp <= 0 < player1.hp:
            tl.change_phase()
            self.buffs = brT.buff()
            self.ingame = False
            self.win2 += 1

#########################################################################################

##########################################################################################
# Spell 1
##########################################################################################
    def fireball(self):
        if sp1.pressed and self.maxEX <= 3:
            sp1.launch(player1.x, player1.y+player1.size[1])
            if self.hittenEX(sp1, player2):
                player2.dmgTaken(sp1.dmg(player1))
                a = self.getVector(sp1, player2)
                player2.x += a[0] * sp1.KB()
                player2.y += a[1] * sp1.KB()
            if self.hittenEX(sp1, player1):
                a = self.getVector(sp1, player1)
                player1.x += a[0] * sp1.KB()
                player1.y += a[1] * sp1.KB()


##########################################################################################
    def update(self):
        if tl.actual_phase:
            player1.update()
            player2.update()
            sp1.update(player1)
            sp2.update(player1)
            sp3.update()
            sp4.update()
            self.gameover()
            self.fireball()
            if self.knife1 is not None:
                self.knife1.update()
                self.hitten(self.knife1, player2)
            if self.knife2 is not None:
                self.knife2.update()
                self.hitten(self.knife2, player1)

            if self.knife1 is not None:
                self.knife1.move(self.knife1.goToLeft)
                self.knife1.hitbox = [self.knife1.x, self.knife1.y, self.knife1.size[0], self.knife1.size[1]]
                if self.knife1.x > self.screenSize or self.knife1.x < 0 :
                    self.knife1 = None
            if self.knife2 is not None:
                self.knife2.move(self.knife2.goToLeft)
                self.knife2.hitbox = [self.knife2.x, self.knife2.y, self.knife2.size[0], self.knife2.size[1]]
                if self.knife2.x > self.screenSize or self.knife2.x < 0 :
                    self.knife2 = None

            if pyxel.btn(pyxel.KEY_E):
                self.launch(player1)
            if pyxel.btn(pyxel.KEY_P):
                self.launch(player2)


        else:
            self.maxEX = 0
            self.knife1, self.knife2 = None, None
            self.chosen_buff = brT.choose_buff(self.buffs)
            if self.chosen_buff is not None:
                if self.chosen_buff[0] == 'hp':
                    player1.hp += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'atk':
                    player1.atk += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'def':
                    player1.Def += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'cr':
                    player1.cr += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'cd':
                    player1.cd += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'jump':
                    player1.jumpMax += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'spd':
                    player1.spd += self.chosen_buff[1]
                elif self.chosen_buff[0] == 'weight':
                    player1.weight -= self.chosen_buff[1]
                tl.change_phase()
                if tl.actual_phase == 'end':
                    pyxel.quit()
                else:
                    self.chosen_buff = None



Jeu()