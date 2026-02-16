class Color:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def reset_color(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print('\033[0m')
        return result
    return wrapper
