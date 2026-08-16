"""
Example demonstrating how to perform a DNS lookup using the network toolkit."""

from network_toolkit.dns import dns_lookup

def main():
    domain = "amazon.com"

    print("=" * 50)
    print("Netowrk Toolkit - DNS Lookup Example")
    print("=" * 50)

    try:
        result = dns_lookup(domain)

        print(f"\ndomain: {result['domain']}")
        print(f"Addresses Found: {result['count']}")

        print("\nIP Addresses:")
        for address in result["addresses"]:
            print(f" - {address}")

    except ValueError as error:
         print(F"\nError: {error}")

if __name__ == "__main__":
    main()            