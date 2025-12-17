def Logger(func):
    def wrapper():
        func()
        print("Before Login")
        func()
        print("After Login")
    return wrapper

@Logger
def post():
    print("processing")
post()