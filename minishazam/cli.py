
import numpy as np


# Small utilities used across the package


def quantize_freq_bin(freq_bin, bins=256):
"""Quantize frequency bin index into a smaller range for stable hashing."""
return int(np.floor((freq_bin / max(1, bins)) * bins))
