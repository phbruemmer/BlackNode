from assets.colors import reset_color
from loaded import show_logo

import threading
import platform
import queue
import time
import os

loader = "|/-\\"
current_os = platform.system()


@reset_color
def clear_console() -> None:
    if current_os == 'Windows':
        os.system('cls')
    else:
        os.system('clear')


def show_load_animation(thread):
    load_ch = 0
    clear_console()

    while thread.is_alive():
        show_logo()
        print(f"Loading{'.' * load_ch}")
        print(loader[load_ch])

        time.sleep(0.25)
        load_ch = (load_ch + 1) % len(loader)
        clear_console()
    thread.join()


def load(func):
    """
    Python Decorator - Functions that need more time to execute can use this decorator to show a loading animation
    :param func:
    :return:
    """
    def wrapper(*args, **kwargs):
        result_queue = queue.Queue()

        def thread_func():
            result = func(*args, **kwargs)
            result_queue.put(result)

        thread = threading.Thread(target=thread_func)
        thread.start()
        show_load_animation(thread)

        return result_queue.get()
    return wrapper


def clear(func):
    """
    Python Decorator - Clears CMD before executing a new function
    :param func:
    :return:
    """
    def wrapper(*args, **kwargs):
        clear_console()
        result = func(*args, **kwargs)
        return result
    return wrapper

