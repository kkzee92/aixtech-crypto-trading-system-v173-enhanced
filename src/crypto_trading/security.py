"""Zero-trust security utilities for paper-only system (enhanced v173)."""
import hashlib
import hmac
import json
import re
from datetime import datetime
from typing import Any, Dict, List, Optional
import time

class RateLimiter:
    def __init__(self, capacity: int = 35, refill_rate: float = 0.8, burst: int = 12):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.burst = burst
        self.last_refill = time.time()

    def allow(self) -> bool:
        now = time.time()
        self.tokens = min(self.capacity + self.burst, self.tokens + (now - self.last_refill) * self.refill_rate)
        self.last_refill = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

def redact_secrets(text: str) -> str:
    patterns = [
        r'(sk-[a-zA-Z0-9_-]{20,})',
        r'(xai-[a-zA-Z0-9_-]{20,})',
        r'(api[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{10,})',
        r'(secret[=:]\s*["\']?)([a-zA-Z0-9_-]{8,})',
        r'(private[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{20,})',
        r'(0x[a-fA-F0-9]{40,})',
        r'(mnemonic|seed phrase|recovery phrase)[=:]\s*[\w\s]{20,}',
        r'(token[=:]\s*["\']?)([a-zA-Z0-9_-]{15,})',
        r'(password[=:]\s*["\']?)([^"\'\s]{6,})',
        r'(bearer\s+)([a-zA-Z0-9_.-]{20,})',
        r'(eyJ[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+)',  # JWT
        r'([a-fA-F0-9]{64,})',  # long hex (private keys)
        r'(ssh-rsa\s+[A-Za-z0-9+/=]+)',
        r'(AKIA[0-9A-Z]{16})',  # AWS access key
        r'(aws_secret_access_key[=:]\s*["\']?)([a-zA-Z0-9/+=]{40,})',
        r'(-----BEGIN\s+(RSA|EC|OPENSSH)\s+PRIVATE\s+KEY-----)',
        r'(ghp_[a-zA-Z0-9]{36})',  # GitHub PAT
        r'(AIza[0-9A-Za-z\-_]{35})',  # Google API key
        r'(sk_live_[a-zA-Z0-9]{24,})',  # Stripe
        r'(AC[a-z0-9]{32})',  # Twilio-like
        r'(discord[._-]?bot[._-]?token[=:]\s*["\']?)([a-zA-Z0-9._-]{20,})',  # Discord
        r'(azure[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{20,})',
        r'(slack[_-]?token[=:]\s*["\']?)([a-zA-Z0-9-]{20,})',
        r'(telegram[_-]?bot[_-]?token[=:]\s*["\']?)([0-9]{8,}:[a-zA-Z0-9_-]{30,})',  # Telegram bot
        r'(AIzaSy[0-9A-Za-z\-_]{33})',  # GCP API key variant
        r'(binance[_-]?api[_-]?key[=:]\s*["\']?)([a-zA-Z0-9]{20,})',  # Binance-like
    ]
    result = text
    for pat in patterns:
        result = re.sub(pat, r'\1***REDACTED***', result, flags=re.IGNORECASE)
    return result

def scan_for_secrets(text: str) -> List[str]:
    """Basic secret scanner returning matched patterns (redacted)."""
    findings = []
    patterns = [
        r'sk-[a-zA-Z0-9_-]{20,}',
        r'xai-[a-zA-Z0-9_-]{20,}',
        r'api[_-]?key[=:]\s*["\']?[a-zA-Z0-9_-]{10,}',
        r'0x[a-fA-F0-9]{40,}',
        r'AKIA[0-9A-Z]{16}',
        r'ghp_[a-zA-Z0-9]{36}',
        r'telegram[_-]?bot',
    ]
    for pat in patterns:
        if re.search(pat, text, re.IGNORECASE):
            findings.append(pat[:30] + "... matched")
    return findings

def validate_input(data: Any) -> bool:
    """Enhanced input validation for market data including OHLC consistency."""
    if isinstance(data, dict):
        required = {"close", "high", "low", "volume"}
        if not required.issubset(data.keys()):
            return False
        for k in required:
            if not isinstance(data[k], (int, float)) or data[k] < 0:
                return False
        if "open" in data:
            if not isinstance(data["open"], (int, float)) or data["open"] < 0:
                return False
        # Basic OHLC sanity
        if data["high"] < data["low"] or data["high"] < max(data.get("open", data["close"]), data["close"]) or data["low"] > min(data.get("open", data["close"]), data["close"]):
            return False
    return True

class AuditLog:
    def __init__(self, hmac_key: Optional[bytes] = None):
        self.entries: List[Dict[str, Any]] = []
        self.hmac_key = hmac_key or b"demo-research-key-v173-enhanced"
        self.sequence = 0

    def log(self, event: Dict[str, Any]) -> str:
        self.sequence += 1
        entry = {
            "seq": self.sequence,
            "ts": datetime.utcnow().isoformat() + "Z",
            "event": event,
            "prev_hash": self._last_hash() or "genesis"
        }
        payload = json.dumps(entry, sort_keys=True, default=str).encode()
        entry["hash"] = hashlib.sha256(payload).hexdigest()
        entry["hmac"] = hmac.new(self.hmac_key, payload, hashlib.sha256).hexdigest()
        self.entries.append(entry)
        return entry["hash"]

    def _last_hash(self) -> Optional[str]:
        return self.entries[-1]["hash"] if self.entries else None

    def merkle_root(self) -> str:
        if not self.entries:
            return "empty"
        hashes = [e["hash"] for e in self.entries]
        while len(hashes) > 1:
            if len(hashes) % 2 == 1:
                hashes.append(hashes[-1])
            hashes = [hashlib.sha256((hashes[i] + hashes[i+1]).encode()).hexdigest()
                      for i in range(0, len(hashes), 2)]
        return hashes[0]

    def verify_integrity(self) -> bool:
        """Stub verification of chain and HMACs."""
        if not self.entries:
            return True
        for i, e in enumerate(self.entries):
            payload = json.dumps({k: e[k] for k in e if k not in ("hash", "hmac")}, sort_keys=True, default=str).encode()
            expected_hash = hashlib.sha256(payload).hexdigest()
            expected_hmac = hmac.new(self.hmac_key, payload, hashlib.sha256).hexdigest()
            if e.get("hash") != expected_hash or e.get("hmac") != expected_hmac:
                return False
            if i > 0 and e.get("prev_hash") != self.entries[i-1]["hash"]:
                return False
        return True

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 4, recovery_timeout: float = 45.0):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failures = 0
        self.last_failure = 0.0
        self.state = "closed"
        self.half_open_successes = 0

    def record_failure(self):
        self.failures += 1
        self.last_failure = time.time()
        self.half_open_successes = 0
        if self.failures >= self.failure_threshold:
            self.state = "open"

    def record_success(self):
        if self.state == "half-open":
            self.half_open_successes += 1
            if self.half_open_successes >= 2:
                self.state = "closed"
                self.failures = 0
                self.half_open_successes = 0
        else:
            self.failures = max(0, self.failures - 1)

    def allow(self) -> bool:
        if self.state == "open":
            if time.time() - self.last_failure > self.recovery_timeout:
                self.state = "half-open"
                return True
            return False
        return True

def rotate_key_stub(current_key: bytes) -> bytes:
    return hashlib.sha256(current_key + b"-rotated-v173-enhanced").digest()

def encrypt_stub(data: str, key: bytes) -> str:
    """Simple Fernet-like stub using HMAC for demo (not real encryption)."""
    return hmac.new(key, data.encode(), hashlib.sha256).hexdigest()[:32] + "***ENCRYPTED_STUB***"
