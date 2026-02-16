import interface

menu_items = [
    'Sniffer',
    'Hash Bruteforce',
    'SSH Cracker'
]


def execute(idx: int) -> None:
    match idx:
        case 0:
            pass
        case 1:
            pass
        case 2:
            pass
        case _:
            print("How is that even possible?")


def main():
    general = interface.General()
    general.load_logo()

    menu = interface.Menu(menu_items, general.loaded)
    selected, item_idx = menu.load_menu()

    execute(item_idx)


if __name__ == '__main__':
    main()
