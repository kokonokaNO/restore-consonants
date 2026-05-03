import os

import marisa_trie
from flick_pattern import flick_pattern

COST_THRESHOLD = 5000

seen = set()
plane = []
with open("data/mozc/mozc_dictionary.txt", "r", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split("\t")
        yomi, _, _, cost, word = parts[0], parts[1], parts[2], int(parts[3]), parts[4]
        if flick_pattern(yomi) and cost < COST_THRESHOLD and (yomi, word) not in seen:
            plane += [(yomi, word)]
            seen.add((yomi, word))
            
dict = [
    (flick_pattern(yomi_word[0]), (index,)) for index, yomi_word in enumerate(plane)
]

dict_sorted = sorted(dict, key=lambda x: x[0])
trie = marisa_trie.RecordTrie("<I", dict_sorted)

current_dir = os.path.dirname(os.path.abspath(__file__))
filename = "dictionary.trie"
trie.save(os.path.join(current_dir, filename))
with open(os.path.join(current_dir, "mozc_plane.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(x[0]+","+x[1] for x in plane))