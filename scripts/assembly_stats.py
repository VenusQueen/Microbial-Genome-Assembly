#!/usr/bin/env python3
"""Calculate sequence-level assembly metrics from a FASTA file."""
import argparse
import gzip
import json

def lengths(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    sizes = []
    current = None
    with opener(path, "rt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current is not None:
                    sizes.append(current)
                current = 0
            else:
                if current is None:
                    raise ValueError("Sequence encountered before FASTA header")
                current += len(line)
    if current is not None:
        sizes.append(current)
    return sizes

def summarize(sizes):
    sizes = sorted(sizes, reverse=True)
    total = sum(sizes)
    n50 = l50 = cumulative = 0
    if total:
        for i, length in enumerate(sizes, 1):
            cumulative += length
            if 2 * cumulative >= total:
                n50, l50 = length, i
                break
    return {"contigs": len(sizes), "total_bp": total,
            "longest_contig_bp": max(sizes, default=0),
            "N50_bp": n50, "L50": l50}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fasta")
    args = p.parse_args()
    print(json.dumps(summarize(lengths(args.fasta)), indent=2))
