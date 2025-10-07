import time
import threading
import multiprocessing
import concurrent.futures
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
    for num in numbers_list:
        sum_primes(num)
    end_time = time.perf_counter()
    print(f"Single-threaded execution took: {end_time - start_time:0.4f} seconds")

def run_multithreaded(numbers_list):
    start_time = time.perf_counter()
    threads = []
    
    def thread_task(number):
        sum_primes(number)

    for number in numbers_list:
        thread = threading.Thread(target=thread_task, args=(number,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.perf_counter()
    print(f"Multithreaded execution took: {end_time - start_time:0.4f} seconds")


def run_multiprocessed(numbers_list, workers=None):
    if workers is None:
        workers = os.cpu_count() or 1
    
    print(f"Multiprocessing with {workers} workers:")
    start_time = time.perf_counter()
    with multiprocessing.Pool(workers) as pool:
        pool.map(sum_primes, numbers_list)
    end_time = time.perf_counter()
    
    print(f"Multiprocessing execution took: {end_time - start_time:0.4f} seconds")

def run_thread_pool(numbers_list, workers=None):
    if workers is None:
        workers = os.cpu_count() or 1

    print(f"ThreadPoolExecutor with {workers} workers:")
    start_time = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(workers) as executor:
        executor.map(sum_primes, numbers_list)
    end_time = time.perf_counter()
    
    print(f"ThreadPool execution took: {end_time - start_time:0.4f} seconds")

def process_with_threads_task(number, num_threads):
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        results = list(executor.map(sum_primes, [number]))  
    return results[0]

def run_multiprocessed_with_threads(numbers_list, num_processes, num_threads_per_process):
    print(f"\nRunning Multiprocessing ({num_processes} processes) with Multithreading ({num_threads_per_process} threads per process): ")
    
    start_time = time.perf_counter()
    
    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.starmap(process_with_threads_task, [(num, num_threads_per_process) for num in numbers_list])
    
    end_time = time.perf_counter()
    
    print(f"Execution took: {end_time - start_time:0.4f} seconds")
    print(f"Results: {results}")

if __name__ == "__main__":
    numbers = [200000, 300000, 400000, 500000]
    
    print("\n--- Running Single-threaded ---")
    run_single_thread(numbers)
    
    print("\n--- Running Multithreaded ---")
    run_multithreaded(numbers)

    print("\n--- Running Multiprocessed ---")
    run_multiprocessed(numbers, workers=4)

    print("\n--- Running ThreadPoolExecutor ---")
    run_thread_pool(numbers, workers=4)

    print("\n--- Running Multiprocessed with Multithreading ---")
    run_multiprocessed_with_threads(numbers, num_processes=4, num_threads_per_process=3)