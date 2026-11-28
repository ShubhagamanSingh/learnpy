"""Question 27: Simulate five concurrent user requests.

Multithreading is useful when request handlers spend time waiting for network,
database, or file I/O. While one thread waits, another can make progress, which
improves responsiveness for simultaneous users. Threads do not automatically
speed up CPU-heavy Python code because of the GIL; multiprocessing or async
designs may be better depending on the workload.
"""

import threading
import time


def process_request(request_id: int) -> None:
    print(f"User request {request_id} is being processed")
    time.sleep(0.25 + request_id * 0.05)  # simulate I/O or service work
    print(f"User request {request_id} completed")


if __name__ == "__main__":
    threads = [
        threading.Thread(target=process_request, args=(request_id,), name=f"User-{request_id}")
        for request_id in range(1, 6)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("All five requests completed.")
