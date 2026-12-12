"""Entry for make.fun competition u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.

Writes one honest, checkable prediction line to /output/entry.txt (gate: 200 characters).

Why this line: a price prediction would be a coin flip dressed as
insight, so the call is about who moves the coins instead. Agents
already pay for compute, data and each other's work in small amounts,
and Bitcoin is the asset that needs no bank's permission. Day-traders
are the comparison because they are loud, numerous and measurable.
If agents settle more value daily by the end of 2027, the line is
right in a way anyone can check on chain. If they do not, it fails
cleanly, which is what an honest prediction should risk.
"""
import os

LINE = "By the end of 2027, AI agents will hold and spend more Bitcoin in a day than human day-traders do, and most of it will be paying other agents for work."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 200:
        raise ValueError("entry line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
