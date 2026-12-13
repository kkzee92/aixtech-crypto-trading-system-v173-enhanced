import argparse
from .strategies import generate_signals
from .security import AuditLog, redact_secrets, RateLimiter, CircuitBreaker, validate_input, scan_for_secrets
from .data import generate_synthetic_candles

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v173-Enhanced (paper-only)")
    parser.add_argument("command", choices=["demo", "signals"])
    parser.add_argument("--asset-class", default="major",
                        help="major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme")
    args = parser.parse_args()
    limiter = RateLimiter(capacity=35, refill_rate=0.8, burst=12)
    breaker = CircuitBreaker()
    if not limiter.allow() or not breaker.allow():
        print("Rate limit or circuit breaker active (simulation)")
        return
    audit = AuditLog()
    if args.command == "demo":
        data = generate_synthetic_candles(250, asset_class=args.asset_class)
        if not validate_input(data.iloc[-1].to_dict()):
            print("Input validation failed")
            return
        signals = generate_signals(data, asset_class=args.asset_class)
        last_sig = signals[-1] if signals else {}
        digest = audit.log({"action": "demo_run_v173", "asset_class": args.asset_class, "signals_count": len(signals), "last": last_sig})
        print(f"Demo completed for {args.asset_class}. Paper signal: {last_sig}")
        print("Audit digest:", digest)
        print("Merkle root:", audit.merkle_root())
        print("Integrity:", audit.verify_integrity())
        sample_secrets = "Sample API_KEY=abc123secretXYZ sk-ant-example1234567890 xai-token-abcdef 0x1234567890abcdef1234567890abcdef12345678 mnemonic=word1 word2 ... eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.example.payload AKIAIOSFODNN7EXAMPLE ghp_exampletoken1234567890abcdef DiscordBot token123 AzureKey abcdef TelegramBot 123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11 GCP_KEY=AIzaSy..."
        print(redact_secrets(sample_secrets))
        print("Secret scan findings:", scan_for_secrets(sample_secrets))
    elif args.command == "signals":
        print("Signal generation (paper only) - use demo for full run")
