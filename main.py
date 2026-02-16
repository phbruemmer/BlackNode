from loaded import show_logo
import interface

# operations
from components import NetworkScanner

menu_items = [
    'Network Scanner',
    'Hash Bruteforce',
    'SSH Cracker'
]


def execute(idx: int) -> None:
    match idx:
        case 0:
            NetworkScanner.start()
        case 1:
            pass
        case 2:
            pass
        case _:
            print("How is that even possible?")


def main():
    show_logo()
    menu = interface.Menu(menu_items)
    selected, item_idx = menu.load_menu()

    execute(item_idx)


if __name__ == '__main__':
    main()
