""" My module for generete fibonacci numbers """

"""
The main idea is using natural construction:
a, b = b, a + b
"""

def fibonacci(n: int):
    """Fibonacci number"""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

#############################

print(fibonacci(100))

###  @TEST

assert fibonacci(10) == 55

#############################


def generate_fibonacci(n: int):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


#############################

for fibo_num in generate_fibonacci(8):
    print(fibo_num)

###  @TEST

result = list(generate_fibonacci(8))  # convert generator to list
expected = [0, 1, 1, 2, 3, 5, 8, 13]
assert result == expected

#############################
