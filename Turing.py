import time
import random





class MooreMachine:
    def __init__(self):
        self.state = 'RED'

    def step(self, event):
        if self.state == 'RED':
            if event == 'BUTTON':
                self.state = 'YELLOW_B'
            else:
                self.state = 'YELLOW'
        elif self.state == 'YELLOW':
            if event == 'BUTTON':
                self.state = 'BLINK'
            else:
                self.state = 'GREEN'
        elif self.state == 'YELLOW_B':
            if event == 'TICK':
                self.state = 'BLINK'
        elif self.state == 'BLINK':
            if event == 'TICK':
                self.state = 'GREEN'
        elif self.state == 'GREEN':
            if event == 'TICK':
                self.state = 'RED'

    def get_output(self):
        if self.state == 'RED':
            return 'красный'
        if self.state == 'YELLOW':
            return 'жёлтый'
        if self.state == 'YELLOW_B':
            return 'жёлтый (кнопка нажата)'
        if self.state == 'BLINK':
            return 'зелёный мигает'
        return 'зелёный'

class MealyMachine:
    def __init__(self):
        self.state = 'RED'

    def process(self, event):
        if self.state == 'RED':
            if event == 'BUTTON':
                self.state = 'YELLOW_B'
                return 'жёлтый (кнопка нажата)'
            self.state = 'YELLOW'
            return 'жёлтый'
        if self.state == 'YELLOW':
            if event == 'BUTTON':
                self.state = 'BLINK'
                return 'зелёный мигает'
            self.state = 'GREEN'
            return 'зелёный'
        if self.state == 'YELLOW_B':
            if event == 'TICK':
                self.state = 'BLINK'
                return 'зелёный мигает'
            return 'жёлтый (кнопка нажата)'
        if self.state == 'BLINK':
            if event == 'TICK':
                self.state = 'GREEN'
                return 'зелёный'
            return 'зелёный мигает'
        if self.state == 'GREEN':
            if event == 'TICK':
                self.state = 'RED'
                return 'красный'
            return 'зелёный'

class TuringMachine:
    def __init__(self, tape):
        self.tape = list(tape)
        self.pos = 0
        self.state = 'RED'

    def run(self):
        while self.pos < len(self.tape):
            s = self.tape[self.pos]
            if self.state == 'RED':
                self.tape[self.pos] = '2'
                if s == 'B':
                    self.state = 'YELLOW_B'
                else:
                    self.state = 'YELLOW'
            elif self.state == 'YELLOW':
                self.tape[self.pos] = '5'
                if s == 'B':
                    self.state = 'BLINK'
                else:
                    self.state = 'GREEN'
            elif self.state == 'YELLOW_B':
                if s == 'B':
                    self.tape[self.pos] = '3'
                else:
                    self.tape[self.pos] = '4'
                    self.state = 'BLINK'
            elif self.state == 'BLINK':
                self.tape[self.pos] = '4'
                if s == 'T':
                    self.state = 'GREEN'
            else:
                if s == 'T':
                    self.tape[self.pos] = '1'
                    self.state = 'RED'
                else:
                    self.tape[self.pos] = '5'
            self.pos = self.pos + 1
        return ''.join(self.tape)

def benchmark():
    events = []
    for i in range(10000):
        if random.random() < 0.5:
            events.append('TICK')
        else:
            events.append('BUTTON')

    moore_total = 0
    mealy_total = 0
    for i in range(5):
        moore = MooreMachine()
        start = time.time()
        for e in events:
            moore.step(e)
            moore.get_output()
        moore_total = moore_total + time.time() - start

        mealy = MealyMachine()
        start = time.time()
        for e in events:
            mealy.process(e)
        mealy_total = mealy_total + time.time() - start

    moore_avg = moore_total / 5
    mealy_avg = mealy_total / 5
    print('мур:', round(moore_avg, 6))
    print('мили:', round(mealy_avg, 6))
    print('мили быстрее в', round(moore_avg / mealy_avg, 2), 'раза')

names = {'1': 'красный', '2': 'жёлтый', '3': 'жёлтый (кнопка)',
         '4': 'зелёный мигает', '5': 'зелёный'}

events = ['TICK', 'TICK', 'TICK', 'BUTTON', 'BUTTON', 'TICK', 'TICK', 'TICK']

moore = MooreMachine()
for e in events:
    moore.step(e)
    print('мур:', e, '->', moore.state, '-', moore.get_output())

mealy = MealyMachine()
for e in events:
    out = mealy.process(e)
    print('мили:', e, '->', mealy.state, '-', out)

benchmark()

tape = ''.join('T' if e == 'TICK' else 'B' for e in events)
result = TuringMachine(tape).run()
print('вход:', tape)
print('выход:', result)
for c in result:
    print(names[c], end=' ')
print()
