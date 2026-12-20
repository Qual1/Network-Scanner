# 📡 Network Scanner

A **Python 3** command-line ARP-based network scanner that discovers active hosts on a target subnet and lists their IP and MAC addresses.

## ✨ What It Does

* **Builds ARP Broadcasts:** Constructs an ARP request for the target IP range encapsulated in an Ethernet broadcast frame (`ff:ff:ff:ff:ff:ff`).

* **Sends & Receives Packets:** Uses `scapy.srp` with a 1-second timeout to send ARP requests across the local network and collect responses.

* **Extracts Host Details:** Reads the source IP (`psrc`) and source hardware MAC address (`hwsrc`) from each reply.

* **Displays Results:** Prints a formatted table of discovered **IP** and **MAC ADDRESS** entries.

## 🛠️ Requirements

* **🐍 Python:** Python 3

* **🐧 Operating System:** Linux

* **🔐 Permissions:** Root / `sudo` privileges

* **📦 Dependencies:** `scapy`

```bash
pip install -r requirements.txt
```

## 🚀 Usage

Run the script with `sudo` and pass a target IP range (`-t` / `--target`) in CIDR notation:

```bash
sudo python3 network_scanner.py -t 192.168.1.0/24
```

| Flag | Option | Description |
| :--- | :--- | :--- |
| 🎯 `-t` | `--target` | Target IP range in CIDR notation (for example, `192.168.1.0/24`) |

## 📝 Notes

* ⚠️ **Root Required:** Must be executed with `sudo` / root privileges to send and receive raw Ethernet/ARP packets via Scapy.

* 🖥️ **Linux Only:** Designed for Linux environments.

* 🌐 **Local Subnet Scope:** Relies on Layer 2 ARP broadcasts, so it discovers devices on the local network segment.