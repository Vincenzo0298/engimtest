import argparse
import os
import random
import string
from pathlib import Path

with open("prova.txt", "r") as f:
    lines = f.readlines()

num_to_remove = 3  
if num_to_remove < len(lines):  
    indexes_to_remove = set(random.sample(range(len(lines)), num_to_remove))
    lines = [line for idx, line in enumerate(lines) if idx not in indexes_to_remove]

text1 = " ".join(line.strip() for line in lines)


with open("prova2.txt", "r") as f:
    text2 = f.read()


text1 = text1.split()
text2 = text2.split()


length = min(len(text1), len(text2))
for k in range(5):  
    i = random.randrange(length)
    text1[i] = text2[i]

text1 = " ".join(text1)
print(text1)