import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()               
        result = func(*args, **kwargs)    # call original function
        end = time.time()                 
        print(f"Funtion {func.__name__} runs for {end - start:.4f} seconds")
        return result
    return wrapper

###########################

@timer
def compute_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total

result = compute_sum(1000000)
print("Result:", result)
