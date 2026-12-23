"""cidr_overlap.py - report overlapping VPC ranges."""
import ipaddress, itertools

def overlaps(ranges):
    nets = {name: ipaddress.ip_network(cidr) for name, cidr in ranges.items()}
    return [(a, b) for a, b in itertools.combinations(nets, 2) if nets[a].overlaps(nets[b])]

if __name__ == "__main__":
    print(overlaps({"east": "10.10.0.0/16", "west": "10.20.0.0/16", "lab": "10.10.5.0/24"}))
