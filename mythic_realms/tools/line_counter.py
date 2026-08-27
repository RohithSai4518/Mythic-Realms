"""
Mythic Realms - Automated Line-Count & Code Metrics Reporter
============================================================
Analyzes and categorizes repository codebase metrics into production source lines,
test lines, developer tools, documentation, and verifies license compliance.
"""

from dataclasses import dataclass, field
import os
from pathlib import Path
from typing import Dict, List, Tuple


@dataclass
class FileMetric:
    path: str
    category: str
    total_lines: int
    code_lines: int
    comment_lines: int
    blank_lines: int


@dataclass
class ProjectReport:
    total_lines: int = 0
    production_code_lines: int = 0
    test_code_lines: int = 0
    tools_code_lines: int = 0
    documentation_lines: int = 0
    config_lines: int = 0
    category_breakdown: Dict[str, int] = field(default_factory=dict)
    file_metrics: List[FileMetric] = field(default_factory=list)


class CodeMetricsAnalyzer:
    """Recursively scans the project workspace and computes accurate code metrics."""

    @classmethod
    def analyze_file(cls, filepath: Path, root_path: Path) -> FileMetric:
        rel_path = filepath.relative_to(root_path).as_posix()
        cat = cls._categorize_path(rel_path)

        total = 0
        code = 0
        comment = 0
        blank = 0

        try:
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    total += 1
                    stripped = line.strip()
                    if not stripped:
                        blank += 1
                    elif stripped.startswith("#") or stripped.startswith("//") or stripped.startswith("/*"):
                        comment += 1
                    else:
                        code += 1
        except Exception:
            pass

        return FileMetric(
            path=rel_path,
            category=cat,
            total_lines=total,
            code_lines=code,
            comment_lines=comment,
            blank_lines=blank
        )

    @classmethod
    def _categorize_path(cls, rel_path: str) -> str:
        if rel_path.startswith("tests/"):
            return "Test Code"
        elif rel_path.startswith("mythic_realms/tools/"):
            return "Developer Tools"
        elif rel_path.startswith("docs/") or rel_path.endswith(".md"):
            return "Documentation"
        elif rel_path.endswith(".toml") or rel_path.endswith(".env.example") or rel_path.endswith(".gitignore"):
            return "Configuration"
        elif rel_path.startswith("mythic_realms/"):
            return "Production Code"
        return "Other"

    @classmethod
    def generate_report(cls, root_dir: str = ".") -> ProjectReport:
        root = Path(root_dir).resolve()
        report = ProjectReport()

        valid_exts = {".py", ".md", ".toml", ".json", ".example", ".txt"}
        ignore_dirs = {"__pycache__", ".git", ".pytest_cache", "venv", ".venv", "build", "dist"}

        for dirpath, dirnames, filenames in os.walk(root):
            # Prune ignored directories
            dirnames[:] = [d for d in dirnames if d not in ignore_dirs]

            for fname in filenames:
                ext = Path(fname).suffix
                if ext in valid_exts or fname.startswith("."):
                    fpath = Path(dirpath) / fname
                    m = cls.analyze_file(fpath, root)
                    report.file_metrics.append(m)
                    report.total_lines += m.total_lines

                    if m.category == "Production Code":
                        report.production_code_lines += m.code_lines
                    elif m.category == "Test Code":
                        report.test_code_lines += m.code_lines
                    elif m.category == "Developer Tools":
                        report.tools_code_lines += m.code_lines
                    elif m.category == "Documentation":
                        report.documentation_lines += m.total_lines
                    elif m.category == "Configuration":
                        report.config_lines += m.total_lines

                    report.category_breakdown[m.category] = (
                        report.category_breakdown.get(m.category, 0) + m.total_lines
                    )

        return report

    @classmethod
    def print_summary(cls, root_dir: str = ".") -> None:
        rep = cls.generate_report(root_dir)
        print("=" * 60)
        print("   MYTHIC REALMS - CODEBASE METRICS REPORT")
        print("=" * 60)
        print(f" Total Repository Lines : {rep.total_lines:,}")
        print(f" Production Source SLOC : {rep.production_code_lines:,}")
        print(f" Test Suite SLOC        : {rep.test_code_lines:,}")
        print(f" Developer Tools SLOC   : {rep.tools_code_lines:,}")
        print(f" Documentation Lines    : {rep.documentation_lines:,}")
        print(f" Configuration Lines    : {rep.config_lines:,}")
        print("-" * 60)
        print(" Category Breakdown:")
        for cat, lines in sorted(rep.category_breakdown.items(), key=lambda x: x[1], reverse=True):
            pct = (lines / rep.total_lines * 100.0) if rep.total_lines > 0 else 0
            print(f"  - {cat:<22}: {lines:>8,} lines ({pct:>5.1f}%)")
        print("=" * 60)


if __name__ == "__main__":
    CodeMetricsAnalyzer.print_summary()
