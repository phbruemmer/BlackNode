from components.network_scanner.NetworkScanner import Netflow
from interface import Select, Menu

from loaded import logo

netflow = Netflow()
select = Select()


menu_items = [
    "Scan Network",
    "Scan Device",
]


def std_scan():
    netflow.scan_network()

    select.message = "Do you want to see the active hosts?"
    result = select.load_message()

    if result:
        netflow.show_devices()

    select.message = "Do you want to save the active hosts?"
    result = select.load_message()

    if result:
        netflow.save_devices()


def execute(operation):
    match operation:
        case 0:
            std_scan()
        case 1:
            pass
        case _:
            print("How is that even possible?")


@logo
def start():
    menu = Menu(menu_items)
    result, idx = menu.load_menu()
    execute(idx)
