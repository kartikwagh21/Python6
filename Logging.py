import time
from functools import wraps

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__} started")
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()
        print(f"[LOG] {func.__name__} ended")
        print(f"[LOG] Execution Time: {round(end - start, 2)} seconds\n")
        return result
    return wrapper


@log_execution
def process_data():
    print("Processing data...")
    time.sleep(2)


@log_execution
def generate_report():
    print("Generating report...")
    time.sleep(1)


@log_execution
def upload_file():
    print("Uploading file...")
    time.sleep(3)


if __name__ == "__main__":
    process_data()
    generate_report()
    upload_file()