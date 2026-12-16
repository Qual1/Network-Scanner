#!/usr/bin/env python3

import argparse
import scapy.all as scapy


def get_arguments():
    parser = argparse.ArgumentParser(description="Scan a network and list connected devices")
    parser.add_argument("-t", "--target", dest="target", required=True, help="Target IP range (e.g. 192.168.1.0/24)")
    return parser.parse_args()


def scan(ip):
    arp_request = scapy.ARP(pdst=ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request
    answered_list = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[0]

    clients_list = []
    for element in answered_list:
        client_dict = {"ip": element[1].psrc, "mac": element[1].hwsrc}
        clients_list.append(client_dict)
    return clients_list


def print_result(result_list):
    print("IP\t\t\tMAC ADDRESS\n" + "-" * 40)
    for client in result_list:
        print(f"{client['ip']}\t\t{client['mac']}")


if __name__ == "__main__":
    options = get_arguments()
    scan_results = scan(options.target)
    print_result(scan_results)
