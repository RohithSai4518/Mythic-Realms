"""
Mythic Realms - Save Data Encoding, Checksums & Backward Compatibility
======================================================================
Cryptographic SHA-256 integrity hashes, version adapters, and snapshot backups.
"""

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import time
from typing import Any, Dict, Optional, Tuple


@dataclass
class SaveMetadata:
    save_id: str
    save_version: int = 1
    timestamp: float = 0.0
    player_name: str = "Adventurer"
    player_level: int = 1
    region_id: str = "oakhaven_vale"
    playtime_seconds: float = 0.0
    sha256_checksum: str = ""


class SaveCodec:
    CURRENT_VERSION = 1

    @staticmethod
    def compute_hash(payload_json: str) -> str:
        return hashlib.sha256(payload_json.encode("utf-8")).hexdigest()

    @classmethod
    def serialize_game_state(cls, state_dict: Dict[str, Any], player_name: str, level: int, region: str, playtime: float) -> str:
        state_dict["save_version"] = cls.CURRENT_VERSION
        raw_json = json.dumps(state_dict, sort_keys=True, indent=2)
        checksum = cls.compute_hash(raw_json)

        meta = SaveMetadata(
            save_id=f"save_{int(time.time())}",
            save_version=cls.CURRENT_VERSION,
            timestamp=time.time(),
            player_name=player_name,
            player_level=level,
            region_id=region,
            playtime_seconds=playtime,
            sha256_checksum=checksum
        )

        package = {
            "meta": asdict(meta),
            "payload": state_dict,
            "signature": checksum
        }
        return json.dumps(package, indent=2)

    @classmethod
    def deserialize_and_verify(cls, serialized_package_str: str) -> Tuple[bool, Optional[Dict[str, Any]], str]:
        """Returns (is_valid, payload_dict, error_message)."""
        try:
            package = json.loads(serialized_package_str)
            payload = package.get("payload")
            expected_sig = package.get("signature")

            raw_payload_json = json.dumps(payload, sort_keys=True, indent=2)
            actual_sig = cls.compute_hash(raw_payload_json)

            if actual_sig != expected_sig:
                return (False, None, "Corrupted Save: SHA-256 checksum mismatch!")

            return (True, payload, "OK")
        except Exception as e:
            return (False, None, f"Parse Failure: {e}")
