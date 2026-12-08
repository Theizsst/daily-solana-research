"""The Daily Solana Research Formula — entry program.

Writes a short workflow formula to /output/entry.txt for automating
daily Solana market research and alerting.
Gate: UTF-8 text, 1 to 600 characters.
"""

import os

FORMULA = """Daily Solana research loop, 06:00 UTC:
1. Collect: SOL price, volume and funding (Binance API), new launches and liquidity (DexScreener), smart-wallet flows (Helius webhooks) into Postgres.
2. Score: an LLM pass ranks movers on momentum, liquidity depth and wallet conviction, three-line brief each.
3. Alert (Telegram) only on: price +7% in 1h, liquidity x2 in 24h, or 3+ tracked wallets buying one token. Dedupe per token 6h; cap 10 alerts a day.
4. Fail loudly: retry twice with backoff, mark stale sources in the brief, page ops on a dead source, never alert on partial data."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"formula is {len(text)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
