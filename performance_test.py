import time
import threading
import multiprocessing
import os

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def sum_primes(limit):
    total = 0
    for number in range(2, limit + 1):
        if is_prime(number):
            total += number
    return total

def run_single_thread(numbers_list):
    start_time = time.perf_counter()
    results = [sum_primes(num) for num in numbers_list]
    end_time = time.perf_counter()
    print(f"Single-threaded execution took: {end_time - start_time:0.4f} seconds")
    print(f"Results: {results}")

def run_multithreaded(numbers_list):
    start_time = time.perf_counter()
    threads = []
    
    results = [None] * len(numbers_list)

    def thread_task(index, number):
        results[index] = sum_primes(number)

    for index, number in enumerate(numbers_list):
        thread = threading.Thread(target=thread_task, args=(index, number))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.perf_counter()
    print(f"Multithreaded execution took: {end_time - start_time:0.4f} seconds")
    print(f"Results: {results}")


def run_multiprocessed(numbers_list, workers=None):
    if workers is None:
        workers = os.cpu_count() or 1

    print(f"\n--- Running Multiprocessed with {workers} workers ---")
    start_time = time.perf_counter()
    with multiprocessing.Pool(workers) as pool:
        results = pool.map(sum_primes, numbers_list)
    end_time = time.perf_counter()
    
    print(f"Multiprocessing execution took: {end_time - start_time:0.4f} seconds")
    print(f"Results: {results}")

if __name__ == "__main__":
    numbers = [200000, 300000, 400000, 500000]
    run_single_thread(numbers)
    run_multithreaded(numbers)
    run_multiprocessed(numbers, workers=4)
