"""Pre-built dataset of ~30 protocol concepts with descriptions."""

from __future__ import annotations

from typing import Dict, List


def get_protocol_concepts() -> List[Dict[str, str]]:
    """Return a list of protocol concept dictionaries.

    Each dict has keys: name, description, category (always 'protocol'),
    and optionally rfc.
    """
    return [
        {
            "name": "BGP",
            "description": (
                "Border Gateway Protocol — inter-domain routing protocol of the Internet. "
                "Uses path-vector algorithm over TCP port 179 to exchange reachability "
                "information between autonomous systems."
            ),
            "category": "protocol",
            "rfc": "RFC 4271",
        },
        {
            "name": "OSPF",
            "description": (
                "Open Shortest Path First — link-state IGP using Dijkstra's SPF algorithm. "
                "Supports hierarchical design with areas, multiple LSA types, and fast convergence."
            ),
            "category": "protocol",
            "rfc": "RFC 2328",
        },
        {
            "name": "EIGRP",
            "description": (
                "Enhanced Interior Gateway Routing Protocol — advanced distance-vector protocol "
                "using DUAL algorithm for loop-free path computation. Supports unequal-cost "
                "multipath via variance."
            ),
            "category": "protocol",
            "rfc": "RFC 7868",
        },
        {
            "name": "IS-IS",
            "description": (
                "Intermediate System to Intermediate System — link-state protocol running "
                "directly on Layer 2 using CLNS. Common in ISP core networks."
            ),
            "category": "protocol",
            "rfc": "RFC 1195",
        },
        {
            "name": "RIP",
            "description": (
                "Routing Information Protocol — simple distance-vector protocol with hop "
                "count metric (max 15). RIPv2 adds classless support and authentication."
            ),
            "category": "protocol",
            "rfc": "RFC 2453",
        },
        {
            "name": "TCP",
            "description": (
                "Transmission Control Protocol — connection-oriented reliable transport "
                "with three-way handshake, flow control (sliding window), and congestion "
                "avoidance algorithms."
            ),
            "category": "protocol",
            "rfc": "RFC 9293",
        },
        {
            "name": "UDP",
            "description": (
                "User Datagram Protocol — connectionless unreliable transport for latency-"
                "sensitive applications. Minimal overhead with no retransmission."
            ),
            "category": "protocol",
            "rfc": "RFC 768",
        },
        {
            "name": "HTTP",
            "description": (
                "Hypertext Transfer Protocol — application-layer request/response protocol "
                "for the web. HTTP/2 adds binary framing and multiplexing; HTTP/3 uses QUIC."
            ),
            "category": "protocol",
            "rfc": "RFC 9110",
        },
        {
            "name": "TLS",
            "description": (
                "Transport Layer Security — cryptographic protocol for encrypted communication. "
                "TLS 1.3 reduces handshake to 1-RTT with forward secrecy by default."
            ),
            "category": "protocol",
            "rfc": "RFC 8446",
        },
        {
            "name": "DNS",
            "description": (
                "Domain Name System — hierarchical distributed database mapping domain names "
                "to IP addresses. Supports A, AAAA, CNAME, MX, TXT, SRV record types."
            ),
            "category": "protocol",
            "rfc": "RFC 1035",
        },
        {
            "name": "DHCP",
            "description": (
                "Dynamic Host Configuration Protocol — auto-assigns IP addresses via the "
                "DORA process: Discover, Offer, Request, Acknowledge. Supports relay agents."
            ),
            "category": "protocol",
            "rfc": "RFC 2131",
        },
        {
            "name": "SNMP",
            "description": (
                "Simple Network Management Protocol — manages network devices through "
                "GET/SET operations on MIB objects. SNMPv3 adds authentication and encryption."
            ),
            "category": "protocol",
            "rfc": "RFC 3411",
        },
        {
            "name": "SSH",
            "description": (
                "Secure Shell — encrypted remote management protocol on TCP 22. Provides "
                "public-key authentication, port forwarding, and SCP/SFTP file transfer."
            ),
            "category": "protocol",
            "rfc": "RFC 4253",
        },
        {
            "name": "STP",
            "description": (
                "Spanning Tree Protocol — prevents Layer 2 loops by electing a root bridge "
                "and blocking redundant links. RSTP (802.1w) improves convergence speed."
            ),
            "category": "protocol",
            "rfc": "IEEE 802.1D",
        },
        {
            "name": "LACP",
            "description": (
                "Link Aggregation Control Protocol — negotiates bundling of multiple "
                "physical Ethernet links into a single logical aggregate (port-channel)."
            ),
            "category": "protocol",
            "rfc": "IEEE 802.1AX",
        },
        {
            "name": "LLDP",
            "description": (
                "Link Layer Discovery Protocol — vendor-neutral Layer 2 neighbor discovery. "
                "Advertises system name, capabilities, management address via TLVs."
            ),
            "category": "protocol",
            "rfc": "IEEE 802.1AB",
        },
        {
            "name": "HSRP",
            "description": (
                "Hot Standby Router Protocol — Cisco FHRP providing gateway redundancy. "
                "Active/standby routers share a virtual IP; preemption supported."
            ),
            "category": "protocol",
            "rfc": "RFC 2281",
        },
        {
            "name": "VRRP",
            "description": (
                "Virtual Router Redundancy Protocol — standards-based FHRP. Master router "
                "owns the virtual IP; backup takes over on failure."
            ),
            "category": "protocol",
            "rfc": "RFC 5798",
        },
        {
            "name": "NTP",
            "description": (
                "Network Time Protocol — synchronizes system clocks to reference sources "
                "using a stratum hierarchy. Accurate to milliseconds over the Internet."
            ),
            "category": "protocol",
            "rfc": "RFC 5905",
        },
        {
            "name": "RADIUS",
            "description": (
                "Remote Authentication Dial-In User Service — AAA protocol for network "
                "access control using UDP. Supports EAP for 802.1X authentication."
            ),
            "category": "protocol",
            "rfc": "RFC 2865",
        },
        {
            "name": "IPsec",
            "description": (
                "Internet Protocol Security — encrypts and authenticates IP traffic using "
                "AH and ESP. IKE negotiates security associations for VPN tunnels."
            ),
            "category": "protocol",
            "rfc": "RFC 4301",
        },
        {
            "name": "GRE",
            "description": (
                "Generic Routing Encapsulation — tunneling protocol that encapsulates "
                "arbitrary protocols inside IP packets. Often combined with IPsec."
            ),
            "category": "protocol",
            "rfc": "RFC 2784",
        },
        {
            "name": "BFD",
            "description": (
                "Bidirectional Forwarding Detection — lightweight keepalive protocol for "
                "rapid sub-second failure detection between adjacent network devices."
            ),
            "category": "protocol",
            "rfc": "RFC 5880",
        },
        {
            "name": "PIM",
            "description": (
                "Protocol Independent Multicast — multicast routing family. PIM-SM uses "
                "rendezvous points; PIM-SSM optimizes for known sources."
            ),
            "category": "protocol",
            "rfc": "RFC 7761",
        },
        {
            "name": "IGMP",
            "description": (
                "Internet Group Management Protocol — manages multicast group memberships "
                "between hosts and their local multicast router."
            ),
            "category": "protocol",
            "rfc": "RFC 3376",
        },
        {
            "name": "NETCONF",
            "description": (
                "Network Configuration Protocol — XML/YANG-based device management over SSH. "
                "Supports candidate configs, validation, and commit/rollback."
            ),
            "category": "protocol",
            "rfc": "RFC 6241",
        },
        {
            "name": "RESTCONF",
            "description": (
                "RESTCONF — HTTP-based YANG data access using REST verbs. "
                "Supports JSON and XML encoding over HTTPS."
            ),
            "category": "protocol",
            "rfc": "RFC 8040",
        },
        {
            "name": "OpenFlow",
            "description": (
                "OpenFlow — SDN southbound protocol allowing a central controller "
                "to program flow tables in network switches."
            ),
            "category": "protocol",
            "rfc": "ONF specification",
        },
        {
            "name": "MPLS-LDP",
            "description": (
                "Label Distribution Protocol — distributes MPLS labels between "
                "label-switching routers to establish label-switched paths."
            ),
            "category": "protocol",
            "rfc": "RFC 5036",
        },
        {
            "name": "Syslog",
            "description": (
                "Syslog — standard message logging protocol. Sends severity-classified "
                "event messages (0=emergency to 7=debug) to a central collector."
            ),
            "category": "protocol",
            "rfc": "RFC 5424",
        },
    ]
