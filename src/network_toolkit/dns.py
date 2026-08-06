"""
DNS utilities for the Network Toolkit.

This module provides reusable helper functions for
performing DNS lookups and retrieving DNS records.
"""

import socket 
from typing import TypedDict 

class DNSResult(TypedDict):
    """
    represents dns of a typed dictionary lookup result
    """
    domain: str
    addresses: list[str]
    count: int

def dns_lookup(domain: str) -> DNSResult:
    """
    Resolve a domain name to its IP addresses.
    
    Args:
        domain: the domain name to resolve.

    Returns:
       A dictionary containing the domain name,
       all resolved IP addresses,
       and the total number of unique addresses.

    Raises:
    ValueError:
        If the domain is empty.

    ValueError:
        If the domain cannot be resolved.
                
    """
    domain = domain.strip()
 
    if not domain:
        raise ValueError("domain cannot be empty.")

    try:
        results = socket.getaddrinfo(domain, None)
        addresses = []
        
        for result in results:
            address = result[4][0]
            if address not in addresses:
                addresses.append(address)

        return {
            "domain": domain,
            "addresses": addresses,
            "count": len(addresses)
        }
    except socket.gaierror as error:
        raise ValueError(
            f"Unable to resolve domain '{domain}'."
        ) from error 
    



