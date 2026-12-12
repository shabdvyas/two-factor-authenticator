# Two Factor Authenticator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-CLI-lightgrey)

Generates and verifies RFC 6238 TOTP 2FA codes from a Base32 secret, with new-secret creation.

## Features

- RFC 6238 TOTP codes using only the Python standard library
- Generates a new random Base32 secret
- Verifies codes with a +/-1 time-step window
- Shows how many seconds the current code stays valid

## How to Run

```bash
python3 two_factor_authenticator.py --help
```

```bash
python3 two_factor_authenticator.py --generate-secret
python3 two_factor_authenticator.py --secret JBSWY3DPEHPK3PXP
```

## Example Output

```
Current code: 123456 (valid for 24 more seconds)
```

## Author

**Shabd Vyas** — Junior AI Engineer
