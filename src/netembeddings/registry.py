"""Networking concept registry with metadata and search capabilities."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

VALID_CATEGORIES = {"protocol", "command", "technology", "standard", "vendor"}


@dataclass
class Concept:
    """A networking concept with metadata."""

    name: str
    category: str
    description: str
    related_terms: List[str] = field(default_factory=list)
    rfc: Optional[str] = None

    def __post_init__(self) -> None:
        if self.category not in VALID_CATEGORIES:
            raise ValueError(
                f"Invalid category '{self.category}'. "
                f"Must be one of: {VALID_CATEGORIES}"
            )


class ConceptRegistry:
    """Store and search networking concepts with metadata."""

    def __init__(self) -> None:
        self._concepts: Dict[str, Concept] = {}
        logger.debug("ConceptRegistry initialized")

    def add(self, concept: Concept) -> None:
        """Add a concept to the registry."""
        self._concepts[concept.name.lower()] = concept
        logger.debug("Added concept: %s", concept.name)

    def get(self, name: str) -> Optional[Concept]:
        """Retrieve a concept by name (case-insensitive)."""
        return self._concepts.get(name.lower())

    def remove(self, name: str) -> bool:
        """Remove a concept by name. Returns True if found and removed."""
        key = name.lower()
        if key in self._concepts:
            del self._concepts[key]
            logger.debug("Removed concept: %s", name)
            return True
        return False

    def list_all(self) -> List[Concept]:
        """Return all concepts sorted by name."""
        return sorted(self._concepts.values(), key=lambda c: c.name.lower())

    def by_category(self, category: str) -> List[Concept]:
        """Filter concepts by category."""
        if category not in VALID_CATEGORIES:
            raise ValueError(
                f"Invalid category '{category}'. "
                f"Must be one of: {VALID_CATEGORIES}"
            )
        return [
            c for c in self._concepts.values()
            if c.category == category
        ]

    def search(self, query: str) -> List[Concept]:
        """Fuzzy text search over names, descriptions, and related terms."""
        query_lower = query.lower()
        tokens = query_lower.split()
        results: List[tuple] = []

        for concept in self._concepts.values():
            score = 0.0
            name_lower = concept.name.lower()
            desc_lower = concept.description.lower()
            terms_lower = [t.lower() for t in concept.related_terms]

            # Exact name match — highest score
            if query_lower == name_lower:
                score += 10.0
            elif query_lower in name_lower:
                score += 5.0
            elif name_lower in query_lower:
                score += 4.0

            for token in tokens:
                if token in name_lower:
                    score += 3.0

            for token in tokens:
                if token in desc_lower:
                    score += 1.0

            for token in tokens:
                for term in terms_lower:
                    if token in term or term in token:
                        score += 2.0

            if score > 0:
                results.append((score, concept))

        results.sort(key=lambda x: (-x[0], x[1].name.lower()))
        return [c for _, c in results]

    def __len__(self) -> int:
        return len(self._concepts)

    def __contains__(self, name: str) -> bool:
        return name.lower() in self._concepts


def _make_concept(
    name: str,
    category: str,
    description: str,
    related_terms: Optional[List[str]] = None,
    rfc: Optional[str] = None,
) -> Concept:
    """Helper to build a Concept with defaults."""
    return Concept(
        name=name,
        category=category,
        description=description,
        related_terms=related_terms or [],
        rfc=rfc,
    )


def build_default_registry() -> ConceptRegistry:
    """Build a registry pre-populated with ~50 networking concepts."""
    registry = ConceptRegistry()

    _p = "protocol"
    _t = "technology"
    _c = "command"
    _s = "standard"

    concepts = [
        _make_concept(
            "BGP", _p,
            "Border Gateway Protocol — inter-domain routing "
            "using path-vector algorithm and TCP port 179.",
            ["autonomous system", "AS-path", "eBGP", "iBGP",
             "route reflector", "peering"],
            "RFC 4271",
        ),
        _make_concept(
            "OSPF", _p,
            "Open Shortest Path First — link-state IGP using "
            "Dijkstra's SPF algorithm with areas and LSAs.",
            ["link-state", "area", "LSA", "DR", "BDR", "SPF",
             "IGP"],
            "RFC 2328",
        ),
        _make_concept(
            "EIGRP", _p,
            "Enhanced Interior Gateway Routing Protocol — "
            "advanced distance-vector using DUAL algorithm.",
            ["DUAL", "feasible successor", "reported distance",
             "composite metric"],
            "RFC 7868",
        ),
        _make_concept(
            "IS-IS", _p,
            "Intermediate System to Intermediate System — "
            "link-state protocol on Layer 2 for ISP networks.",
            ["CLNS", "NET", "TLV", "level-1", "level-2", "SPB"],
            "RFC 1195",
        ),
        _make_concept(
            "VXLAN", _t,
            "Virtual Extensible LAN — overlay encapsulating "
            "L2 frames in UDP with up to 16M VNIs.",
            ["VTEP", "VNI", "overlay", "underlay", "fabric",
             "encapsulation"],
            "RFC 7348",
        ),
        _make_concept(
            "MPLS", _t,
            "Multiprotocol Label Switching — label-based "
            "forwarding for VPNs and traffic engineering.",
            ["label", "LSP", "LDP", "RSVP-TE", "VPN", "PE",
             "CE"],
            "RFC 3031",
        ),
        _make_concept(
            "STP", _p,
            "Spanning Tree Protocol — prevents L2 loops by "
            "blocking redundant paths via root bridge election.",
            ["root bridge", "BPDU", "port state", "RSTP",
             "MSTP", "loop prevention"],
            "IEEE 802.1D",
        ),
        _make_concept(
            "RSTP", _p,
            "Rapid Spanning Tree Protocol — faster convergence "
            "STP with proposal/agreement mechanism.",
            ["STP", "convergence", "proposal", "agreement",
             "edge port"],
            "IEEE 802.1w",
        ),
        _make_concept(
            "SNMP", _p,
            "Simple Network Management Protocol — monitors "
            "devices via GET/SET operations on MIB objects.",
            ["MIB", "OID", "trap", "community string", "v3",
             "NMS"],
            "RFC 3411",
        ),
        _make_concept(
            "NetFlow", _t,
            "Cisco NetFlow — traffic analysis exporting flow "
            "records with src/dst IP, ports, bytes.",
            ["flow", "IPFIX", "sFlow", "collector", "exporter",
             "traffic analysis"],
            "RFC 3954",
        ),
        _make_concept(
            "ACL", _t,
            "Access Control List — ordered permit/deny rules "
            "filtering traffic by IP, port, protocol.",
            ["permit", "deny", "standard", "extended",
             "wildcard mask", "firewall"],
        ),
        _make_concept(
            "NAT", _t,
            "Network Address Translation — maps private IPs "
            "to public. Includes static, dynamic, PAT.",
            ["PAT", "inside local", "inside global", "overload",
             "port forwarding"],
            "RFC 3022",
        ),
        _make_concept(
            "HSRP", _p,
            "Hot Standby Router Protocol — Cisco FHRP with "
            "active/standby model and virtual IP/MAC.",
            ["FHRP", "virtual IP", "active", "standby",
             "preempt", "priority"],
            "RFC 2281",
        ),
        _make_concept(
            "VRRP", _p,
            "Virtual Router Redundancy Protocol — standards "
            "FHRP with master/backup and virtual router ID.",
            ["FHRP", "virtual router", "master", "backup",
             "priority", "advertisement"],
            "RFC 5798",
        ),
        _make_concept(
            "LACP", _p,
            "Link Aggregation Control Protocol — negotiates "
            "bundling physical links into a port-channel.",
            ["EtherChannel", "port-channel", "LAG", "bundle",
             "802.3ad"],
            "IEEE 802.1AX",
        ),
        _make_concept(
            "LLDP", _p,
            "Link Layer Discovery Protocol — vendor-neutral "
            "neighbor discovery advertising device identity.",
            ["CDP", "neighbor", "discovery", "TLV",
             "management address"],
            "IEEE 802.1AB",
        ),
        _make_concept(
            "CDP", _p,
            "Cisco Discovery Protocol — proprietary L2 "
            "neighbor discovery sharing device ID and VLAN.",
            ["LLDP", "neighbor", "discovery", "Cisco",
             "device ID"],
        ),
        _make_concept(
            "DNS", _p,
            "Domain Name System — resolves names to IPs via "
            "hierarchical DB. A, AAAA, MX, CNAME, PTR.",
            ["resolver", "authoritative", "recursive", "zone",
             "A record", "CNAME"],
            "RFC 1035",
        ),
        _make_concept(
            "DHCP", _p,
            "Dynamic Host Configuration Protocol — auto-assigns "
            "IPs via DORA (Discover/Offer/Request/Ack).",
            ["DORA", "lease", "scope", "relay", "option 82",
             "pool"],
            "RFC 2131",
        ),
        _make_concept(
            "TCP", _p,
            "Transmission Control Protocol — reliable transport "
            "with three-way handshake and flow control.",
            ["three-way handshake", "SYN", "ACK", "window",
             "congestion", "segment"],
            "RFC 9293",
        ),
        _make_concept(
            "UDP", _p,
            "User Datagram Protocol — connectionless transport "
            "with no delivery guarantee for DNS/VoIP/SNMP.",
            ["connectionless", "datagram", "best-effort",
             "port"],
            "RFC 768",
        ),
        _make_concept(
            "HTTP", _p,
            "Hypertext Transfer Protocol — web communication "
            "with GET/POST/PUT. HTTP/2 adds multiplexing.",
            ["REST", "web", "GET", "POST", "HTTPS", "TLS",
             "status code"],
            "RFC 9110",
        ),
        _make_concept(
            "TLS", _p,
            "Transport Layer Security — encryption, auth, and "
            "integrity for network comms. Successor to SSL.",
            ["SSL", "certificate", "handshake", "cipher suite",
             "X.509", "HTTPS"],
            "RFC 8446",
        ),
        _make_concept(
            "IPsec", _p,
            "Internet Protocol Security — AH/ESP for secure "
            "IP comms. Foundation for site-to-site VPNs.",
            ["AH", "ESP", "IKE", "SA", "tunnel mode",
             "transport mode", "VPN"],
            "RFC 4301",
        ),
        _make_concept(
            "GRE", _p,
            "Generic Routing Encapsulation — tunnels arbitrary "
            "protocols inside IP. Often paired with IPsec.",
            ["tunnel", "encapsulation", "multipoint", "mGRE",
             "DMVPN"],
            "RFC 2784",
        ),
        _make_concept(
            "DMVPN", _t,
            "Dynamic Multipoint VPN — combines mGRE, NHRP, "
            "IPsec for scalable hub-spoke VPN with dynamic tunnels.",
            ["mGRE", "NHRP", "IPsec", "hub-and-spoke",
             "spoke-to-spoke"],
        ),
        _make_concept(
            "SD-WAN", _t,
            "Software-Defined WAN — centralized management "
            "with app-aware routing and zero-touch provisioning.",
            ["overlay", "underlay", "controller", "vEdge",
             "OMP", "TLOC"],
        ),
        _make_concept(
            "QoS", _t,
            "Quality of Service — traffic prioritization via "
            "classification, marking, queuing, and policing.",
            ["DSCP", "CoS", "queuing", "shaping", "policing",
             "WFQ", "LLQ"],
        ),
        _make_concept(
            "VLAN", _t,
            "Virtual LAN — logically segments a physical LAN "
            "into broadcast domains. 802.1Q, IDs 1-4094.",
            ["802.1Q", "trunk", "access port", "native VLAN",
             "VTP", "broadcast domain"],
            "IEEE 802.1Q",
        ),
        _make_concept(
            "VRF", _t,
            "Virtual Routing and Forwarding — multiple routing "
            "tables on one router for multi-tenancy.",
            ["VRF-Lite", "route distinguisher", "route target",
             "MP-BGP", "multi-tenancy"],
        ),
        _make_concept(
            "EVPN", _t,
            "Ethernet VPN — BGP control plane for L2/L3 VPN "
            "services used with VXLAN in DC fabrics.",
            ["VXLAN", "type-2 route", "type-5 route", "MAC/IP",
             "multi-homing"],
            "RFC 7432",
        ),
        _make_concept(
            "Segment Routing", _t,
            "Source-routing encoding paths as segment lists. "
            "SR-MPLS uses labels; SRv6 uses IPv6 headers.",
            ["SID", "SR-MPLS", "SRv6", "TI-LFA", "prefix SID",
             "adjacency SID"],
            "RFC 8402",
        ),
        _make_concept(
            "RADIUS", _p,
            "Remote Auth Dial-In User Service — AAA protocol "
            "for network access on UDP 1812/1813.",
            ["AAA", "authentication", "authorization",
             "accounting", "NAS"],
            "RFC 2865",
        ),
        _make_concept(
            "TACACS+", _p,
            "Cisco AAA protocol on TCP 49 separating "
            "authentication, authorization, and accounting.",
            ["AAA", "authentication", "authorization",
             "accounting", "Cisco"],
        ),
        _make_concept(
            "SSH", _p,
            "Secure Shell — encrypted remote management on "
            "TCP 22 with public-key crypto and tunneling.",
            ["Telnet", "remote access", "public key", "SCP",
             "SFTP", "port 22"],
            "RFC 4253",
        ),
        _make_concept(
            "NTP", _p,
            "Network Time Protocol — clock sync across devices "
            "via stratum hierarchy on UDP 123.",
            ["stratum", "clock", "synchronization",
             "time source", "reference clock"],
            "RFC 5905",
        ),
        _make_concept(
            "Syslog", _p,
            "Standard message logging sending severity-rated "
            "events (0-7) to a central syslog server.",
            ["logging", "severity", "facility", "collector",
             "UDP 514", "rsyslog"],
            "RFC 5424",
        ),
        _make_concept(
            "NETCONF", _p,
            "XML/YANG network config protocol over SSH with "
            "candidate configs and rollback support.",
            ["YANG", "XML", "configuration", "candidate",
             "running", "SSH subsystem"],
            "RFC 6241",
        ),
        _make_concept(
            "RESTCONF", _p,
            "RESTful YANG data interface using HTTPS with "
            "JSON or XML encoding for config/operational data.",
            ["YANG", "REST", "JSON", "HTTPS", "NETCONF",
             "API"],
            "RFC 8040",
        ),
        _make_concept(
            "gNMI", _p,
            "gRPC Network Management Interface — streaming "
            "telemetry and config via Protocol Buffers.",
            ["gRPC", "streaming telemetry", "protobuf",
             "OpenConfig", "subscribe"],
        ),
        _make_concept(
            "YANG", _s,
            "Data modeling language for network config/state. "
            "Defines structure for NETCONF/RESTCONF/gNMI.",
            ["NETCONF", "RESTCONF", "data model", "module",
             "leaf", "container"],
            "RFC 7950",
        ),
        _make_concept(
            "OpenFlow", _p,
            "SDN protocol enabling controllers to program "
            "forwarding tables in network switches.",
            ["SDN", "controller", "flow table", "match",
             "action", "OpenDaylight"],
            "ONF specification",
        ),
        _make_concept(
            "WireGuard", _t,
            "Modern minimal VPN using Curve25519/ChaCha20. "
            "Simple config with public/private key pairs.",
            ["VPN", "tunnel", "Curve25519", "ChaCha20", "peer",
             "endpoint"],
        ),
        _make_concept(
            "802.1X", _s,
            "Port-based network access control authenticating "
            "devices via RADIUS/EAP before granting access.",
            ["EAP", "RADIUS", "supplicant", "authenticator",
             "authentication server", "NAC"],
            "IEEE 802.1X",
        ),
        _make_concept(
            "MACsec", _s,
            "IEEE 802.1AE — Layer 2 hop-by-hop encryption "
            "for data confidentiality and integrity.",
            ["802.1AE", "encryption", "Layer 2", "integrity",
             "MKA", "SAK"],
            "IEEE 802.1AE",
        ),
        _make_concept(
            "BFD", _p,
            "Bidirectional Forwarding Detection — lightweight "
            "sub-second failure detection for links/paths.",
            ["failure detection", "convergence", "keepalive",
             "session", "async"],
            "RFC 5880",
        ),
        _make_concept(
            "PIM", _p,
            "Protocol Independent Multicast — PIM-SM uses "
            "shared trees and RPs; PIM-DM uses flood-prune.",
            ["multicast", "RP", "shared tree", "source tree",
             "IGMP", "SSM"],
            "RFC 7761",
        ),
        _make_concept(
            "IGMP", _p,
            "Internet Group Management Protocol — manages "
            "multicast group memberships on a subnet.",
            ["multicast", "group", "join", "leave", "snooping",
             "querier"],
            "RFC 3376",
        ),
        # CLI commands
        _make_concept(
            "show ip route", _c,
            "Displays the IP routing table on Cisco IOS "
            "with routes, next-hops, and metrics.",
            ["routing table", "next-hop", "metric",
             "administrative distance", "IOS"],
        ),
        _make_concept(
            "show interfaces", _c,
            "Shows interface stats on Cisco devices: "
            "counters, errors, CRC, MTU, bandwidth.",
            ["interface", "counters", "errors", "CRC", "MTU",
             "status"],
        ),
        _make_concept(
            "show bgp summary", _c,
            "Displays BGP neighbor summary with peer "
            "addresses, AS, state, uptime, prefixes.",
            ["BGP", "neighbor", "peer", "state", "prefixes",
             "uptime"],
        ),
        _make_concept(
            "traceroute", _c,
            "Traces packet path showing each hop IP and "
            "round-trip time using incrementing TTL.",
            ["TTL", "hop", "latency", "path", "ICMP",
             "diagnostic"],
        ),
        _make_concept(
            "ping", _c,
            "ICMP echo request/reply for testing reachability "
            "and round-trip time to a destination.",
            ["ICMP", "echo", "reachability", "latency", "RTT",
             "diagnostic"],
        ),
        _make_concept(
            "tcpdump", _c,
            "Unix packet analyzer capturing and displaying "
            "network packets matching BPF filters.",
            ["packet capture", "BPF", "pcap", "filter",
             "Wireshark", "sniff"],
        ),
        _make_concept(
            "ip route", _c,
            "Configures static routes on Cisco IOS or Linux "
            "with destination prefix and next-hop.",
            ["static route", "next-hop", "default route",
             "gateway", "prefix"],
        ),
        _make_concept(
            "nmap", _c,
            "Network mapper and port scanner for host/port "
            "discovery, service and OS detection.",
            ["port scan", "discovery", "SYN scan",
             "service detection", "security"],
        ),
        _make_concept(
            "iptables", _c,
            "Linux firewall managing INPUT/OUTPUT/FORWARD "
            "chains with match/target packet filter rules.",
            ["firewall", "chain", "rule", "filter", "NAT",
             "mangle", "netfilter"],
        ),
        _make_concept(
            "netstat", _c,
            "Shows network connections, routing tables, and "
            "interface stats. Replaced by ss on Linux.",
            ["connections", "listening", "sockets", "ss",
             "ports", "statistics"],
        ),
    ]

    for concept in concepts:
        registry.add(concept)

    logger.info(
        "Built default registry with %d concepts", len(registry)
    )
    return registry
