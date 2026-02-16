import os
import platform
import time

import readchar

from assets.colors import reset_color, Color

current_os = platform.system()
color = Color()


@reset_color
def clear_console() -> None:
    if current_os == 'Windows':
        os.system('cls')
    else:
        os.system('clear')


class General:
    loaded = ""

    @reset_color
    def show_logo(self) -> None:
        if len(self.loaded) == 0:
            state = self.load_logo()
            if not state:
                return
        print(self.loaded)

    def load_logo(self) -> bool:
        with open('assets/logo.logo', 'r') as file:
            self.loaded = f"{color.CYAN}{color.BOLD}{file.read()}\n\n"
        return len(self.loaded) == 602


class Menu:
    current = 0

    def __init__(self, items, logo):
        self.menu = items
        self.logo = logo

    @reset_color
    def print_logo(self):
        if self.logo:
            print(self.logo)

    @reset_color
    def show_menu(self) -> None:
        clear_console()
        self.print_logo()

        print(color.BOLD)
        for i, item in enumerate(self.menu):
            if i == self.current:
                print(f"> {item} <")
            else:
                print(f"  {item}")

    @reset_color
    def load_menu(self) -> (str, int):
        while True:
            self.show_menu()
            key = readchar.readkey()

            if key == readchar.key.UP:
                self.current = (self.current - 1) % len(self.menu)
            elif key == readchar.key.DOWN:
                self.current = (self.current + 1) % len(self.menu)
            elif key == readchar.key.ENTER:
                return self.menu[self.current], self.current
