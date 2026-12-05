import re
from itertools import product, chain

class Button:
    def __init__(self, text):
        self.label = text
        self.a = 0
        self.b = 0
        self.action = None
        reapp = re.compile(r'^\[[0-9]\]$')
        remul = re.compile(r'^\[\*[0-9]\]$')
        rediv = re.compile(r'^\[/[0-9]\]$')
        rerep = re.compile(r'^\[[0-9]->[0-9]\]$')
        reoct = re.compile(r'^\[oct\]$')
        rebksp = re.compile(r'^\[bksp\]$')
        if reapp.match(text):
            self.a = int(text[1])
            self.action = 'app'
        elif remul.match(text):
            self.a = int(text[2])
            self.action = 'mul'
        elif rediv.match(text):
            self.a = int(text[2])
            self.action = 'div'
        elif rerep.match(text):
            self.a = int(text[1])
            self.b = int(text[4])
            self.action = 'rep'
        elif reoct.match(text):
            self.action = 'oct'
        elif rebksp.match(text):
            self.action = 'bksp'
            
    def __str__(self):
        return f"{self.label}"
    
    def push(self, value: str):
        if self.action == 'app':
            return f"{value}{self.a}" if value != "0" else f"{self.a}"
        elif self.action == 'mul':
            return f"{int(value) * self.a}"
        elif self.action == 'div':
            return f"{int(value) // self.a}"
        elif self.action == 'rep':
            return f"{value.replace(str(self.a), str(self.b))}"
        elif self.action == 'oct':
            return f"{oct(int(value))[2:]}"
        elif self.action == 'bksp':
            return f"{value[:-1]}" if len(value) > 1 else "0"
        print(f"Unhandled action for value: {value}")
        return f"{value}"
    
with open("05/input.txt") as f:
    input_line = f.read()
    buttons = [Button(token) for token in input_line.split()]
    
print([str(btn) for btn in buttons])
    
combinations = list(chain.from_iterable(product(buttons, repeat=r) for r in range(1, 4)))
result_set = set(['0'])
for comb in combinations:
    value = "0"
    for button in comb:
        value = button.push(value)
    print(f"{' '.join([str(btn) for btn in comb])} => {value}")
    result_set.add(value)

result_list = sorted([int(r) for r in result_set])
print(f"Result list: {result_list}")
print(f"Sum: {sum(result_list)}")
