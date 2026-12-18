"""Core offline address format and destination-tag/memo validation logic."""

from __future__ import annotations

import re
from typing import Dict, List, Optional

_EVM_RE = re.compile(r"^0x[a-fA-F0-9]{40}$")

_NETWORK_PATTERNS: Dict[str, re.Pattern] = {
    "ETH": _EVM_RE,
    "BSC": _EVM_RE,
    "ARB": _EVM_RE,
    "BASE": _EVM_RE,
    "OP": _EVM_RE,
    "MATIC": _EVM_RE,
    "AVAX": _EVM_RE,
    "FTM": _EVM_RE,
    "GNOSIS": _EVM_RE,
    "LINEA": _EVM_RE,
    "SCROLL": _EVM_RE,
    "BTC": re.compile(r"^(bc1[ac-hj-np-z02-9]{11,71}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})$"),
    "LTC": re.compile(r"^(ltc1[ac-hj-np-z02-9]{11,71}|[LM3][a-km-zA-HJ-NP-Z1-9]{26,33})$"),
    "DOGE": re.compile(r"^D{1}[5-9A-HJ-NP-U]{1}[1-9A-HJ-NP-Za-km-z]{32}$"),
    "BCH": re.compile(r"^((bitcoincash:)?[qp][a-z0-9]{41}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})$"),
    "SOL": re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$"),
    "TRX": re.compile(r"^T[1-9A-HJ-NP-Za-km-z]{33}$"),
    "XRP": re.compile(r"^r[1-9A-HJ-NP-Za-km-z]{24,34}$"),
    "XLM": re.compile(r"^G[A-Z2-7]{55}$"),
    "TON": re.compile(r"^(EQ|UQ)[A-Za-z0-9_-]{46}$"),
    "ATOM": re.compile(r"^cosmos1[ac-hj-np-z02-9]{38}$"),
    "EOS": re.compile(r"^[a-z1-5.]{1,12}$"),
    "HBAR": re.compile(r"^0\.0\.[1-9][0-9]{0,9}$"),
    "ADA": re.compile(r"^(addr1[a-z0-9]{50,110}|DdzFF[1-9A-HJ-NP-Za-km-z]{50,120})$"),
    "DOT": re.compile(r"^1[1-9A-HJ-NP-Za-km-z]{46,47}$"),
    "NEAR": re.compile(r"^([a-f0-9]{64}|[a-z0-9_-]+(\.[a-z0-9_-]+)*\.near)$"),
    "SUI": re.compile(r"^0x[a-fA-F0-9]{64}$"),
    "APT": re.compile(r"^0x[a-fA-F0-9]{1,64}$"),
}

SUPPORTED_NETWORKS = frozenset(_NETWORK_PATTERNS.keys())
MEMO_NETWORKS = frozenset({"XRP", "XLM", "TON", "ATOM", "EOS", "HBAR"})


def requires_memo(network: str) -> bool:
    """Return True if the network commonly requires a destination tag or memo."""
    if not isinstance(network, str):
        return False
    return network.strip().upper() in MEMO_NETWORKS


def validate_address(address: str, network: str) -> bool:
    """Validate blockchain address syntax for a supported network."""
    if not isinstance(address, str) or not isinstance(network, str):
        return False
    pattern = _NETWORK_PATTERNS.get(network.strip().upper())
    if pattern is None:
        return False
    return bool(pattern.match(address.strip()))


def validate_memo(memo: Optional[str], network: str) -> bool:
    """Validate optional/required memo or destination tag format for a network."""
    if memo is None or memo == "":
        return True
    if not isinstance(memo, str):
        return False
    net = network.strip().upper()
    cleaned = memo.strip()
    if net == "XRP":
        return cleaned.isdigit() and 0 <= int(cleaned) <= 4294967295
    if net == "XLM":
        return 1 <= len(cleaned) <= 28
    return 1 <= len(cleaned) <= 128


def validate_transfer(
    network: str,
    address: str,
    memo: Optional[str] = None,
    require_memo_when_supported: bool = False,
) -> dict:
    """Run a combined pre-flight address and memo/tag check."""
    net = network.strip().upper() if isinstance(network, str) else ""
    errors: List[str] = []
    if net not in SUPPORTED_NETWORKS:
        errors.append(f"Unsupported network: {net}")
    elif not validate_address(address, net):
        errors.append(f"Invalid {net} address format")

    needs_memo = requires_memo(net)
    if require_memo_when_supported and needs_memo and not (memo and memo.strip()):
        errors.append(f"Destination tag / memo is required for {net}")
    elif memo and not validate_memo(memo, net):
        errors.append(f"Invalid memo / destination tag format for {net}")

    return {
        "valid": len(errors) == 0,
        "network": net,
        "requires_memo": needs_memo,
        "errors": errors,
    }
