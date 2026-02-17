import os
import platform
import time

import readchar

from assets.colors import reset_color, Color
from cmd_tools import clear, load
from loaded import show_logo


color = Color()


class Menu:
    current = 0

    def __init__(self, items):
        self.menu = items

    @clear
    def show_menu(self) -> None:
        show_logo()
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


class Settings:
    current = 0
    selected = set([])

    def __init__(self, items):
        self.settings = items

    @clear
    def show_settings(self) -> None:
        show_logo()
        print(color.BOLD)
        for i, item in enumerate(self.settings):
            if i == self.current and i in self.selected:
                print(f"> {item} ✓")
            elif i == self.current and i not in self.selected:
                print(f"> {item}")
            elif i in self.selected:
                print(f"  {item} ✓")
            else:
                print(f"  {item}")

    @reset_color
    def load_settings(self) -> [int]:
        while True:
            self.show_settings()
            key = readchar.readkey()

            if key == readchar.key.UP:
                self.current = (self.current - 1) % len(self.settings)
            elif key == readchar.key.DOWN:
                self.current = (self.current + 1) % len(self.settings)
            elif key == readchar.key.SPACE:
                if self.current in self.selected:
                    self.selected.discard(self.current)
                else:
                    self.selected.add(self.current)
            elif key == readchar.key.ENTER:
                return self.selected


class Select:
    message = ""

    def __init__(self, accepted=True):
        self.accepted = accepted

    @clear
    def show_message(self) -> None:
        show_logo()
        print(color.BOLD)
        print(self.message)

        if self.accepted:
            print("\t  No  \t> Yes <")
        else:
            print("\t> No <\t  Yes  ")

    def load_message(self) -> bool:
        while True:
            self.show_message()
            key = readchar.readkey()

            if key == readchar.key.LEFT or key == readchar.key.RIGHT:
                self.accepted = not self.accepted
            elif key == readchar.key.ENTER:
                return self.accepted
