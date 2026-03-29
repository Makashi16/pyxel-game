class TIMELINE:
    def __init__(self):
        self.breakTime = None
        self.fight = True
        self.phase_index = [self.fight,self.breakTime,self.fight, self.breakTime,self.fight, self.breakTime,self.fight, self.breakTime,self.fight, self.fight, 'end']
        self.actual_phase = self.phase_index[0]
    def change_phase(self):
        if len(self.phase_index) != 0:
            self.phase_index.pop(0)
            self.actual_phase = self.phase_index[0]



