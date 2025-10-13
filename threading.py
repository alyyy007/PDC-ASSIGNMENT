import threading
import os
import time

def count_words_in_file(filename):
    with open(filename, 'r') as f:
        content = f.read()
        return len(content.split())

def thread_worker(file, results, index):
    results[index] = count_words_in_file(file)

if __name__ == "__main__":
    # Assume there are multiple `.txt` files in the current directory
    files = [f for f in os.listdir() if f.endswith('.txt')]
    results = [0] * len(files)
    threads = []

    start = time.time()
    for i, file in enumerate(files):
        t = threading.Thread(target=thread_worker, args=(file, results, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end = time.time()
    print(f"🧵 Total words across {len(files)} files: {sum(results)}")
    print(f"🧵 Time taken: {end - start:.4f} seconds")
