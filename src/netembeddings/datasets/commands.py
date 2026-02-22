"""Pre-built dataset of ~20 common CLI commands with descriptions."""

from __future__ import annotations

from typing import Dict, List


def get_command_concepts() -> List[Dict[str, str]]:
    """Return a list of CLI command concept dictionaries.

    Each dict has keys: name, description, category (always 'command').
    """
    return [
        {
            "name": "show ip route",
            "description": (
                "Displays the IP routing table on Cisco IOS. Shows destination networks, "
                "next-hops, metrics, administrative distance, and route source protocols."
            ),
            "category": "command",
        },
        {
            "name": "show interfaces",
            "description": (
                "Displays interface status, counters, errors, CRC, input/output rates, "
                "MTU, bandwidth, and encapsulation type on Cisco devices."
            ),
            "category": "command",
        },
        {
            "name": "show bgp summary",
            "description": (
                "Shows a summary of BGP neighbors including peer address, remote AS, "
                "messages sent/received, uptime, and prefix count."
            ),
            "category": "command",
        },
        {
            "name": "show ip ospf neighbor",
            "description": (
                "Lists OSPF neighbor adjacencies with state, dead timer, router ID, "
                "interface, and neighbor priority."
            ),
            "category": "command",
        },
        {
            "name": "show vlan brief",
            "description": (
                "Displays a concise VLAN database listing with VLAN ID, name, status, "
                "and assigned ports on Cisco switches."
            ),
            "category": "command",
        },
        {
            "name": "show mac address-table",
            "description": (
                "Shows the MAC address table with MAC addresses, associated VLANs, "
                "and interface port assignments."
            ),
            "category": "command",
        },
        {
            "name": "show running-config",
            "description": (
                "Displays the active running configuration of a Cisco device including "
                "all interfaces, routing, ACLs, and services."
            ),
            "category": "command",
        },
        {
            "name": "traceroute",
            "description": (
                "Traces the path to a destination showing each hop's IP, hostname, "
                "and round-trip times using incrementing TTL values."
            ),
            "category": "command",
        },
        {
            "name": "ping",
            "description": (
                "Sends ICMP echo requests to test reachability and measure round-trip "
                "time, packet loss, and jitter to a network destination."
            ),
            "category": "command",
        },
        {
            "name": "tcpdump",
            "description": (
                "Command-line packet capture tool for Unix/Linux. Captures frames "
                "matching BPF filters and displays or saves to pcap format."
            ),
            "category": "command",
        },
        {
            "name": "ip route",
            "description": (
                "Configures a static route specifying destination prefix, next-hop address, "
                "or exit interface. Used on Cisco IOS and Linux routing."
            ),
            "category": "command",
        },
        {
            "name": "nmap",
            "description": (
                "Network mapper for host discovery, port scanning, OS fingerprinting, "
                "and service version detection. Supports TCP SYN, UDP, and script scans."
            ),
            "category": "command",
        },
        {
            "name": "iptables",
            "description": (
                "Linux packet filter and firewall. Manages INPUT, OUTPUT, FORWARD chains "
                "with match criteria and targets (ACCEPT, DROP, REJECT, SNAT, DNAT)."
            ),
            "category": "command",
        },
        {
            "name": "netstat",
            "description": (
                "Shows network connections, routing tables, interface statistics, and "
                "listening sockets. Being replaced by 'ss' on modern Linux."
            ),
            "category": "command",
        },
        {
            "name": "ss",
            "description": (
                "Socket statistics utility — faster replacement for netstat. Shows TCP, "
                "UDP, UNIX sockets with filtering by state, address, and port."
            ),
            "category": "command",
        },
        {
            "name": "ip addr",
            "description": (
                "Linux iproute2 command to display and manage IP addresses on network "
                "interfaces. Replacement for the legacy ifconfig command."
            ),
            "category": "command",
        },
        {
            "name": "dig",
            "description": (
                "DNS lookup utility that queries nameservers and displays detailed "
                "response sections including answer, authority, and additional records."
            ),
            "category": "command",
        },
        {
            "name": "curl",
            "description": (
                "Command-line HTTP client for testing APIs and web services. Supports "
                "GET, POST, PUT, DELETE with headers, auth, and TLS options."
            ),
            "category": "command",
        },
        {
            "name": "wireshark",
            "description": (
                "GUI-based packet analyzer for deep inspection of network traffic. "
                "Supports hundreds of protocols with display and capture filters."
            ),
            "category": "command",
        },
        {
            "name": "ansible-playbook",
            "description": (
                "Runs Ansible automation playbooks for network device configuration. "
                "Supports modules for IOS, NX-OS, Junos, Arista EOS, and Linux."
            ),
            "category": "command",
        },
    ]
