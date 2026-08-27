# License & Dependency Compliance Review: Mythic Realms

## 1. Compliance Mandate & Policy
Mythic Realms was developed under strict license compliance guidelines:
- **Zero GPL-licensed components**: No code, libraries, dependencies, or tools licensed under GPL (GPLv2, GPLv3, AGPL, LGPL) are incorporated.
- **Zero Apache-licensed components**: No Apache 2.0 or Apache 1.1 dependencies are included.
- **Permissive and Clean Standard Implementations**: The codebase is 100% written from first principles in standard Python 3.12, utilizing only permissive MIT, BSD-3-Clause, or Public Domain / CC0 libraries.

---

## 2. Dependency Audit Table

| Package Name | Version | License | Verification Status | Usage Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Python Standard Library** | 3.12.2 | PSF License (Permissive) | Verified Clean | Core math, IO, data structures, tkinter |
| **Pillow** | >=10.0.0 | HPND / MIT-CMU Style | Verified Clean | Image buffer compositing & textures |
| **python-dotenv** | >=1.0.0 | BSD-3-Clause | Verified Clean | Parsing local `.env` configuration files |
| **tabulate** | >=0.9.0 | MIT License | Verified Clean | CLI table formatting for dev tools |
| **pytest** | >=8.0.0 | MIT License | Verified Clean | Automated test execution framework |
| **pytest-cov** | >=4.1.0 | MIT License | Verified Clean | Test coverage reporting |

---

## 3. Original Content & Asset Confirmation
1. **Source Code**: 100% original, authored specifically for Mythic Realms.
2. **Game Lore & Characters**: 100% original setting (*The Shattered Realms of Aethelgard*).
3. **Audio Synthesis**: Built-in procedural pure-Python synthesizer generating custom PCM audio without third-party audio files.
4. **Art & Rendering**: Dynamic procedural geometry and palette renderers avoiding third-party sprite pack copyright encumbrances.
