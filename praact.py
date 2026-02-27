# zavd 1

def show_text():
    print('"Don\'t let the noise of others\' opinions')
    print('drown out your own inner voice."')
    print('Steve Jobs')

show_text()

# zavd 2
def show_odd(a, b):
    if a > b:
        a, b = b, a
    for i in range(a, b + 1):
        if i % 2 != 0:
            print(i, end=" ")
    print()

show_odd() # вставьте аргументы

# zavd 3
def draw_line(length, direction, symbol):
    if direction == "horizontal":
        print(symbol * length)
    elif direction == "vertical":
        for _ in range(length):
            print(symbol)

draw_line() # вставьте аргументы

# zavd 4
def max_of_four(a, b, c, d):
    maximum = a
    if b > maximum:
        maximum = b
    if c > maximum:
        maximum = c
    if d > maximum:
        maximum = d
    return maximum

max_of_four() # вставьте аргументы

# zavd 5
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

is_prime() # вставьте аргументы

# zavd 6
def is_lucky(n):
    s = str(n)
    if len(s) != 6:
        return False
    first = int(s[0]) + int(s[1]) + int(s[2])
    second = int(s[3]) + int(s[4]) + int(s[5])
    if first == second:
        return True
    else:
        return False
    
n = [1, 5, 3] # введите число
is_lucky(n)