# hash_identifier

![Python](https://img.shields.io/badge/Python-3.x-blue) ![Platform](https://img.shields.io/badge/Platform-Cross--platform-orange) ![Dependencies](https://img.shields.io/badge/Dependencies-None-lightgrey)

A command-line tool that looks at a hash string and tells you what algorithm probably produced it, using prefix matching and length-based fingerprinting.

---

## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Supported Formats](#supported-formats)
- [Usage](#usage)
- [Example Output](#example-output)
- [Project Structure](#project-structure)

---

## Overview

If you find a password hash during a pentest, a CTF, or just poking around a breach dump, you can't crack it until you know what it is. Hashcat has hundreds of modes and needs you to pick the right one, so identification always comes before cracking. This tool takes a hash and gives you its best guess at the algorithm, along with a confidence level and the reasoning behind it, so you're not just trusting a black box.

---

## How It Works

1. Takes a hash string as a command-line argument
2. Strips whitespace, then checks the string against a table of known prefixes (`$2b$`, `$6$`, `$1$`, `{SSHA}`, etc.) — a prefix match returns High confidence immediately, since these formats announce themselves
3. If no prefix matches, checks whether the string is valid hex and looks up its length against a table of known hash lengths (32, 40, 64, 128 characters) — returns every algorithm that shares that length at Medium confidence, since length alone can't fully disambiguate (MD5 and NTLM are both 32 hex characters, for example)
4. If nothing matches either rule, returns `Unknown`
5. Every result prints with the algorithm name, confidence level, and the reason it was matched

---

## Supported Formats

**Prefix matches (High confidence):**

| Prefix | Algorithm |
|--------|-----------|
| `$2a$`, `$2b$`, `$2y$` | bcrypt |
| `$6$` | sha512crypt |
| `$1$` | md5crypt |
| `{SSHA}` | Salted SHA-1 (LDAP) |

**Length matches (Medium confidence):**

| Hex length | Possible algorithms |
|------------|---------------------|
| 32 | MD5, NTLM |
| 40 | SHA-1 |
| 64 | SHA-256 |
| 128 | SHA-512 |

---

## Usage

```bash
python3 hash_identifier.py <hash>
```

---

## Example Output

```
$ python3 hash_identifier.py 5f4dcc3b5aa765d61d8327deb882cf99
MD5                  [Medium]  32 hex chars
NTLM                 [Medium]  32 hex chars

$ python3 hash_identifier.py '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQNQy.uK4Of2T7G'
bcrypt               [High]  Matched prefix $2b$

$ python3 hash_identifier.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
SHA-256              [Medium]  64 hex chars

$ python3 hash_identifier.py notahash
Unknown               [Low]  no rule matched
```

Note: hashes starting with `$` need to be wrapped in single quotes, otherwise your shell will try to expand `$2b` as a variable and chop the string up.

---

## Project Structure

hash_identifier/

├── hash_identifier.py

└── README.md

---

Runs anywhere Python 3 is installed... pretty basic lol
