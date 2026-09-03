import logging
import functools

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))

# Task 1
def logger_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Log function name
        log_message = f"function: {func.__name__}\n"
        
        # Log positional parameters
        if args:
            log_message += f"positional parameters: {list(args)}\n"
        else:
            log_message += "positional parameters: none\n"
        
        # Log keyword parameters
        if kwargs:
            log_message += f"keyword parameters: {kwargs}\n"
        else:
            log_message += "keyword parameters: none\n"
        
        # Call the function and log return value
        result = func(*args, **kwargs)
        log_message += f"return: {result}\n"
        log_message += "-" * 40 + "\n"
        
        # Write to log file
        logger.log(logging.INFO, log_message)
        
        return result
    return wrapper

@logger_decorator
def say_hello():
    print("Hello, World!")

@logger_decorator
def return_true(*args):
    return True

@logger_decorator
def return_decorator(**kwargs):
    return logger_decorator

if __name__ == "__main__":
    print("Testing logger_decorator...")
    say_hello()
    return_true(1, 2, 3, "test")
    return_decorator(name="Alice", age=30, city="NYC")
    print("Check decorator.log for the logged information.")