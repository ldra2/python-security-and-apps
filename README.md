# Python Security Labs & CLI/GUI Applications

**Author:** Luis Daniel Reyes Arias  
**Courses:** UMGC CYOP 300 & SDEV Programming Track  
**Tech Stack:** Python 3, Flask, NumPy, Matplotlib, `hashlib`, `secrets`, `re`

## Included Projects

| Folder | Project | Highlights |
| :--- | :--- | :--- |
| `01-nist-password-validator-flask/` | NIST SP 800-63B Password Validator Web App | Flask routes (`/`, `/update-password`), length/complexity & `CommonPasswords.txt` blocklist checks, audit logging (`security_logger.py`) |
| `02-crypto-hash-and-matrix-cli/` | Password Hashing Demo & Matrix CLI | SHA hashing comparison (weak vs. salted vs. random) + regex phone/ZIP validation and NumPy 3x3 matrix operations |
| `03-us-states-explorer/` | U.S. States & State Flowers Explorer | Search, sort, and visualize U.S. state populations and state flower images (`matplotlib`) |
| `04-math-and-security-cli/` | Math & Security CLI Toolkit | Cryptographically secure password generation via `secrets`, geometry, percentages, and date math |
| `05-voter-registration-cli/` | Voter Registration CLI | Structured user input validation for state codes, eligibility, and confirmation workflow |

## Quick Start

```bash
# Example: Run the Flask NIST Password Validator
cd 01-nist-password-validator-flask
pip install flask
python application.py
```

```bash
# Example: Run the U.S. States Explorer
cd 03-us-states-explorer
pip install matplotlib
python main.py
```
