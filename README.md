# Network Scanner

A Python 3 ARP-based network scanner that lists all devices on a subnet.

## Requirements

```
pip install -r requirements.txt
```

## Usage

```bash
sudo python3 network_scanner.py -t 192.168.1.0/24
```

| Argument | Description |
|---|---|
| `-t`, `--target` | Target IP range in CIDR notation (e.g. `192.168.1.0/24`) |

## Notes

- Must be run as root (`sudo`)
- Linux only
