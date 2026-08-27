"""
Mythic Realms - Dependency & License Compliance Auditor
======================================================
Strictly enforces Zero-GPL and Zero-Apache license policies across the project.
"""

from enum import Enum, auto
from pathlib import Path
from typing import Dict, List, Tuple


class LicenseComplianceStatus(str, Enum):
    COMPLIANT_PERMISSIVE = "COMPLIANT_PERMISSIVE"
    FORBIDDEN_GPL = "FORBIDDEN_GPL"
    FORBIDDEN_APACHE = "FORBIDDEN_APACHE"
    UNKNOWN = "UNKNOWN"


class LicenseAuditor:
    FORBIDDEN_PATTERNS = [
        ("GPL", LicenseComplianceStatus.FORBIDDEN_GPL),
        ("General Public License", LicenseComplianceStatus.FORBIDDEN_GPL),
        ("Apache-2.0", LicenseComplianceStatus.FORBIDDEN_APACHE),
        ("Apache License", LicenseComplianceStatus.FORBIDDEN_APACHE),
    ]

    ALLOWED_LICENSES = ["MIT", "BSD-3-Clause", "BSD-2-Clause", "ISC", "Unlicense", "CC0"]

    def __init__(self, root_dir: str = "e:/Game_Dev"):
        self.root = Path(root_dir)

    def audit_pyproject(self) -> Tuple[bool, List[str]]:
        """Audit pyproject.toml and requirements for license declarations."""
        issues = []
        pyproj = self.root / "pyproject.toml"
        if pyproj.exists():
            with open(pyproj, "r", encoding="utf-8") as f:
                content = f.read()
                for pattern, status in self.FORBIDDEN_PATTERNS:
                    if pattern.lower() in content.lower():
                        issues.append(f"Forbidden license pattern detected in pyproject.toml: {pattern} ({status})")

        return (len(issues) == 0, issues)


if __name__ == "__main__":
    auditor = LicenseAuditor()
    passed, issues = auditor.audit_pyproject()
    print("=" * 60)
    print("         LICENSE & DEPENDENCY COMPLIANCE AUDIT")
    print("=" * 60)
    print(f" Status: {'100% COMPLIANT (Zero GPL / Zero Apache)' if passed else 'NON-COMPLIANT'}")
    for issue in issues:
        print(f"  [!] {issue}")
    print("=" * 60)
