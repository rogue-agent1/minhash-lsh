#!/usr/bin/env python3
"""MinHash LSH — approximate set similarity."""
import hashlib, sys, struct

class MinHash:
    def __init__(self, num_perm=128):
        self.num_perm = num_perm
        self.hashvalues = [float('inf')] * num_perm
        self._a = [i * 1103515245 + 12345 for i in range(num_perm)]
        self._b = [i * 6364136223846793005 + 1 for i in range(num_perm)]
    def update(self, item):
        h = int(hashlib.sha256(str(item).encode()).hexdigest(), 16) & 0xFFFFFFFF
        for i in range(self.num_perm):
            v = ((self._a[i] * h + self._b[i]) & 0xFFFFFFFF)
            if v < self.hashvalues[i]:
                self.hashvalues[i] = v
    def jaccard(self, other):
        return sum(a == b for a, b in zip(self.hashvalues, other.hashvalues)) / self.num_perm

def shingle(text, k=3):
    return {text[i:i+k] for i in range(len(text)-k+1)}

if __name__ == "__main__":
    texts = sys.argv[1:] or ["the quick brown fox", "the quick brown dog", "completely different text"]
    minhashes = []
    for t in texts:
        mh = MinHash()
        for s in shingle(t): mh.update(s)
        minhashes.append(mh)
        print(f"Text: {t!r}")
    print("\nSimilarities:")
    for i in range(len(texts)):
        for j in range(i+1, len(texts)):
            sim = minhashes[i].jaccard(minhashes[j])
            print(f"  [{i}] vs [{j}]: {sim:.3f}")
