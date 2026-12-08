import re

locations = {}

class Location:
    def __init__(self, phrase):
        self.phrase = phrase
        self.dependencies = []
        self.id = None
        self.x = None
        self.y = None
        self.type = None
        t1 = re.compile(r"[A-Z]+ is at [0-9]+,[0-9]+")
        t2 = re.compile(r"[A-Z]+ is [\+\-0-9]+,[\+\-0-9]+ from [A-Z]+")
        t3 = re.compile(r"[A-Z]+ is between [A-Z]+ and [A-Z]+")
        if t1.match(phrase):
            self.type = "absolute"
            self.id = phrase.split(" ")[0]
            coords = phrase.split(" at ")[1].split(",")
            self.x = int(coords[0])
            self.y = int(coords[1])
        elif t2.match(phrase):
            self.type = "relative"
            self.id = phrase.split(" ")[0]
            self.dependencies.append(phrase.split(" from ")[1])
        elif t3.match(phrase):
            self.type = "between"
            self.id = phrase.split(" ")[0]
            self.dependencies.append(phrase.split(" between ")[1].split(" and ")[0])
            self.dependencies.append(phrase.split(" between ")[1].split(" and ")[1])
        else:
            raise ValueError(f"Invalid phrase format: '{phrase}'")
        locations[self.id] = self
        
    def getId(self):
        return self.id
    
    def get(self):
        if self.x is not None and self.y is not None:
            return (self.x, self.y)
        if len(self.dependencies) > 0:
            dep_values = []
            for dep in self.dependencies:
                dep_values.append(locations[dep].get())
            if self.type == "relative":
                self.x = dep_values[0][0] + int(self.phrase.split(" ")[2].split(",")[0])
                self.y = dep_values[0][1] + int(self.phrase.split(" ")[2].split(",")[1])
            elif self.type == "between":
                self.x = (dep_values[0][0] + dep_values[1][0]) // 2
                self.y = (dep_values[0][1] + dep_values[1][1]) // 2
            self.value = (self.x, self.y)
        return (self.x, self.y)
    
with open("07/input.txt") as f:
    for line in f:
        line = line.strip()
        if line:
            Location(line)
            
print(f"Location of the 'SHOVEL': {locations['SHOVEL'].get()}")