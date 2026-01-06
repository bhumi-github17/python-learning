import multiprocessing, math,sys,time

sys.set_int_max_str_digits(100000)

def fact(number):
    print(f"factorial of {number}")
    result = math.factorial(number)
    print(f"factorial of {number} is {result}")
    return result

if __name__ == "__main__":
    numbers = [5000,6000,700,8000]
    start_time = time.time()
    
    with multiprocessing.Pool() as pool:
        results = pool.map(fact, numbers)
    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time Taken: {end_time-start_time} seconds")
        