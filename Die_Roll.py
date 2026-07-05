# -*- coding: utf-8 -*-
"""
Created on Mon Apr 27 11:16:42 2026

@author: benz0
"""

import random

rolls = 1000
freq = [0] * 6

for _ in range(rolls):
    r = random.random()  # float in [0.0, 1.0)

    # Map float ranges to die faces
    if r < 1/6:
        freq[0] += 1
    elif r < 2/6:
        freq[1] += 1
    elif r < 3/6:
        freq[2] += 1
    elif r < 4/6:
        freq[3] += 1
    elif r < 5/6:
        freq[4] += 1
    else:
        freq[5] += 1

print(f"Die Roll Simulation Results ({rolls} rolls):\n")

print("Face\tFrequency\tPercentage\n")

for i in range(6):
    percentage = (freq[i] / rolls) * 100
    print(f"Face {i+1}:\t{freq[i]} times\t({percentage:.1f}%)")

print(f"\nTotal rolls: {sum(freq)}")
print(f"Expected frequency per face: {rolls/6:.2f}")
