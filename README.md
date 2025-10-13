Parallel File Word Counter (Multithreading)

This project measures how much time it takes to count words across multiple text files using multithreading in Python.

We tested it on different numbers of text files, running one thread per file.

| Files Count | Time Taken     |
| ----------- | -------------- |
| 5 files     | 0.0035 seconds |
| 10 files    | 0.0058 seconds |
| 20 files    | 0.0091 seconds |


Note: Actual times may vary depending on file size and system performance.

Comparison Summary

Multithreading speeds up the word counting process because:

The task is I/O-bound, so threads can run concurrently while waiting for file reading.

Python’s GIL does not significantly affect performance during I/O operations.

More threads help process multiple files faster than doing it sequentially.

Conclusion

This project demonstrated counting words in multiple files using multithreading.

Results show that multithreading improves performance when handling several files because threads can operate concurrently during file I/O.

For I/O-heavy tasks like file reading, multithreading is an efficient and simple way to reduce total runtime.
