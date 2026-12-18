# veerswap-address-validator

Zero-dependency, pure-Python offline validator for multi-chain cryptocurrency addresses and destination-tag / memo requirements. Built and maintained by [VeerSwap](https://veerswap.com/).

## Why use this?

Cross-chain transfers fail most often because of two preventable client-side mistakes:
1. Pasting an address formatted for the wrong network (e.g., an ERC-20 `0x...` address into a TRC-20 `T...` field).
2. Omitting a required **Destination Tag / Memo** when sending to exchange deposit addresses on **XRP, XLM, TON, ATOM, EOS, or HBAR**.

`veerswap-address-validator` runs 100% offline with zero external dependencies and zero network calls.

## Installation

```bash
pip install veerswap-address-validator
```

## Quick Start

```python
from veerswap_address_validator import validate_address, requires_memo, validate_transfer

# 1. Validate address format by network
assert validate_address("0x742d35Cc6634C0532925a3b844Bc454e4438f44e", "ETH") is True
assert validate_address("bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4", "BTC") is True
assert validate_address("TNPeeaaFB7K9cmo4uQpcU32zGK8G1NYqeL", "TRX") is True

# 2. Check whether a network commonly requires a destination tag / memo
assert requires_memo("XRP") is True
assert requires_memo("BTC") is False

# 3. Full pre-flight transfer check
result = validate_transfer(
    network="XRP",
    address="rEb8TK3gBgk5auZkwc6sHnwrGVJH8DuaLh",
    memo="104829102",
)
print(result)
# {'valid': True, 'network': 'XRP', 'requires_memo': True, 'errors': []}
```

## Supported Networks

- **EVM**: `ETH`, `BSC`, `ARB`, `BASE`, `OP`, `MATIC`, `AVAX`, `FTM`, `GNOSIS`, `LINEA`, `SCROLL`
- **UTXO**: `BTC` (Legacy / P2SH / Bech32 / Taproot), `LTC`, `DOGE`, `BCH`
- **Non-EVM & Memo Chains**: `SOL`, `TRX`, `XRP`, `XLM`, `TON`, `ATOM`, `EOS`, `HBAR`, `ADA`, `DOT`, `NEAR`, `SUI`, `APT`

## Links

- Website: https://veerswap.com/
- Read-Only OpenAPI 3.1 Catalog: https://veerswap.com/openapi.json
- Security Policy: https://veerswap.com/security
- License: MIT
