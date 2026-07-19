#Sana Khan - 7/18, hash identifier project

from dataclasses import dataclass 
from typing import Literal
import sys

Confidence = Literal["High", "Medium", "Low"]

@dataclass(frozen=True)
class HashCandidate:
    name: str
    confidence: Confidence
    note: str

PREFIX_RULES: list[tuple[str, str]] = [
    ("$2a$", "bcrypt"),
    ("$2b$", "bcrypt"),
    ("$2y$", "bcrypt"),
    ("$6$", "sha512crypt"),
    ("$1$", "md5crypt"),
    ("{SSHA}", "Salted SHA-1 (LDAP)")
]

LENGTH_RULES: dict[int, list[str]] = {
    32: ["MD5", "NTLM"],
    40: ["SHA-1"],
    64: ["SHA-256"],
    128: ["SHA-512"]
}

def is_Hex(value: str) -> bool: 
    try:
        int(value, 16)
        return True
    except ValueError:
        return False

def identify(raw: str) -> list[HashCandidate]:
    value = raw.strip()

    for prefix, name in PREFIX_RULES:
        if value.startswith(prefix):
            return [HashCandidate(name, "High", f"Matched prefix {prefix}")]
        
    if is_Hex(value) and len(value) in LENGTH_RULES:
        names = LENGTH_RULES[len(value)]
        return [
            HashCandidate(name, "Medium", f"{len(value)} hex chars")
            for name in names
        ]

    return [HashCandidate("Unknown", "Low", "no rule matched")]

def main() -> None:
    if len(sys.argv) < 2:
        print("usage: python hash_identifier.py <hash>")
        return
    for candidate in identify(sys.argv[1]):
        print(f"{candidate.name:<20} [{candidate.confidence}]  {candidate.note}")


if __name__ == "__main__":
    main()