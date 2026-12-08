with open("08/input.txt") as f:
    input = f.read()

lines = input.splitlines()
password = lines[0].split(": ")[1]
PWD_START = int(lines[1].split(": ")[1])
PWD_LENGTH = int(lines[2].split(": ")[1])

n = 1
while len(password) < PWD_START + PWD_LENGTH:
    sub = password[n-1:n+n-1]
    password = password + sub[::-1]
    n += 1
    
print(password[PWD_START-1:PWD_START+PWD_LENGTH-1])