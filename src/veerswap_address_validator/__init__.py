"""Zero-dependency offline multi-chain crypto address and memo/tag validator."""

from .validator import (
    MEMO_NETWORKS,
    SUPPORTED_NETWORKS,
    requires_memo,
    validate_address,
    validate_memo,
    validate_transfer,
)

__all__ = [
    "MEMO_NETWORKS",
    "SUPPORTED_NETWORKS",
    "requires_memo",
    "validate_address",
    "validate_memo",
    "validate_transfer",
]
__version__ = "1.0.0"
