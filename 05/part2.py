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
        result = value
        if self.action == 'app':
            result = f"{value}{self.a}" if value != "0" else f"{self.a}"
        elif self.action == 'mul':
            result = f"{int(value) * self.a}"
        elif self.action == 'div':
            result = f"{int(value) // self.a}"
        elif self.action == 'rep':
            result = f"{value.replace(str(self.a), str(self.b))}"
        elif self.action == 'oct':
            result = f"{oct(int(value))[2:]}"
        elif self.action == 'bksp':
            result = f"{value[:-1]}" if len(value) > 1 else "0"
        if self.action is None:
            print(f"Unhandled action for value: {value}")
        # If the result exceeds 4 characters, don't do the action
        if len(result) > 4:
            result = value
        return result
    
with open("05/input.txt") as f:
    input_line = f.read()
    buttons = [Button(token) for token in input_line.split()]
    
print([str(btn) for btn in buttons])
    
result_set = set(['0'])
current_round_values = set(['0'])
while len(current_round_values) > 0:
    next_round_values = set()
    for value in current_round_values:
        for button in buttons:
            new_value = button.push(value)
            if new_value not in result_set:
                next_round_values.add(new_value)
                result_set.add(new_value)
    current_round_values = next_round_values


result_list = sorted([int(r) for r in result_set])
# print(f"Result list: {result_list}")
print(f"Sum: {sum(result_list)}")
