# Python Network Toolkit

A reusable Python networking toolkit designed for cybersecurity professionals, students, and developers.

The toolkit provides modular networking utilities such as DNS lookup, port scanning, HTTP analysis, SSL inspection, and reconnaissance tools.

---

## Features

-DNS Lookup (IPv4 & IPv6)
-Input Validation
-Duplicate Address Removal
-TypeDict Return Types
-Unit Tested with Pytest
-Modular Architecture
-Easy to extend

---

## Project Structure

---

network-toolkit/
│
├── docs/
├── examples/
├── src/
│   └── network_toolkit/
│       ├── dns.py
│       ├── ports.py
│       ├── http.py
│       ├── ssl.py
│       ├── recon.py
│       ├── connectivity.py
│       ├── utils.py
│       └── __init__.py
│
├── tests/
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

---bash
git clone https.//github.com/dakshhiicodes/network-toolkit.git
---

Move into the project directory

---bash
cd netowrk-toolkit
---

Install the package

---bash
pip install -e .
---

---

#Quick example

---python
from network_toolkit.dns import dns_lookup

result = dns_lookup("amazon.com")

print("result")
---

Example output

---python
{
    "domain": "amazon.com",
    "addresses": [
        "54.239.xxx.xxx",
        "2600:9000:xxxx:"
    ],
    "count": 2
}
---

---

## Running Tests

---bash
python -m pytest
---

---

##Roadmap

-DNS Lookup
-Port Scanner
-HTTP Utilities
-SSL Certificate Inspector
-Banner Grabbing
-WHOIS Lookup
-Reconnaissance Tools

---

## License 

This project is licensed under the MIT license.
