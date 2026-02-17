from scapy.all import ARP, Ether, srp

import socket
import ipaddress
import json

import interface

from cmd_tools import load, clear
from loaded import logo

from interface import Menu, Select


hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)


menu_items = [
    "Scan Network",
    "Scan Device",
]


class Netflow:
    network_addr = None
    cidr = None

    devices = []

    def __init__(self, ip=local_ip):
        self.ip = ip

    # # # # network data # # # #
    def generate_network_addr(self, bits=24):
        """
        gets network address based on the amount of subnet bits.
        :param bits:
        :return:
        """
        self.network_addr = ipaddress.ip_network(f"{self.ip}/{bits}", strict=False).network_address

    def generate_cidr(self, bits=24):
        """
        creates ip/subnet bits format for network scan.
        (example: 192.168.1.12/24)
        :param bits:
        :return:
        """
        if not self.network_addr:
            self.generate_network_addr(bits)
        self.cidr = f"{self.network_addr}/{bits}"
    # # # # network data # # # #

    @load
    def scan_network(self):
        """
        Scans local network for active devices.
        :return:
        """
        if not self.cidr:
            self.generate_cidr()

        arp = ARP(pdst=self.cidr)
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = ether / arp

        result = srp(packet, timeout=2, verbose=False)[0]

        for sent, received in result:
            self.devices.append({
                "ip": received.psrc,
                "mac": received.hwsrc,
            })
        return self.devices

    @clear
    @logo
    def show_devices(self):
        for device in self.devices:
            print(device)
        input("\nPress Enter to continue.\n")

    def save_devices(self, file_name='network_devices.json'):
        with open(file_name, 'w') as file:
            json.dump(self.devices, file, indent=4)


netflow = Netflow()
select = Select()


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
    print(f"Your local IP: {local_ip}")
    menu = Menu(menu_items)
    result, idx = menu.load_menu()
    execute(idx)

