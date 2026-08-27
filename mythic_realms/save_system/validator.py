"""
Mythic Realms - Save File Checksum & Integrity Validator
========================================================
Computes and verifies cryptographic SHA-256 checksums to detect
save file corruption or unintentional truncation.
"""

import hashlib
import json
from typing import Any, Dict, Optional, Tuple


class SaveValidator:
    """Computes and validates cryptographic checksums for save payloads."""

    @staticmethod
    def compute_checksum(data_dict: Dict[str, Any]) -> str:
        """Calculate deterministic SHA-256 hash of normalized JSON payload."""
        # Ensure deterministic key ordering and spacing
        canonical_json = json.dumps(data_dict, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()

    @classmethod
    def wrap_with_checksum(cls, data_dict: Dict[str, Any], version: str = "1.0.0") -> Dict[str, Any]:
        """Wrap payload in envelope containing version, timestamp, and checksum."""
        import time
        envelope = {
            "version": version,
            "timestamp": time.time(),
            "data": data_dict,
        }
        envelope["checksum"] = cls.compute_checksum(data_dict)
        return envelope

    @classmethod
    def verify_envelope(cls, envelope: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], str]:
        """Verify checksum integrity. Returns (is_valid, data_dict, error_reason)."""
        if "data" not in envelope or "checksum" not in envelope:
            return (False, None, "Missing data or checksum header in envelope.")

        expected_checksum = envelope["checksum"]
        actual_checksum = cls.compute_checksum(envelope["data"])

        if expected_checksum != actual_checksum:
            return (False, None, f"Checksum mismatch! Expected {expected_checksum}, calculated {actual_checksum}")

        return (True, envelope["data"], "")
