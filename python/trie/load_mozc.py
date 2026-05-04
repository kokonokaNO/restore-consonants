import os

import marisa_trie
from flick_pattern import flick_pattern

COST_THRESHOLD = 5000000

seen = set()
filtered_tsv = []
with open("data/mozc/mozc_dictionary.txt", "r", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split("\t")
        yomi, _, _, cost, word = parts[0], parts[1], parts[2], int(parts[3]), parts[4]
        if flick_pattern(yomi) and cost < COST_THRESHOLD and (yomi, word) not in seen:
            filtered_tsv += ["\t".join(parts)]
            seen.add((yomi, word))
            
dict = [
    (flick_pattern(yomi_word.split('\t')[0]), (index,)) for index, yomi_word in enumerate(filtered_tsv)
]
# print(dict[0])

dict_sorted = sorted(dict, key=lambda x: x[0])
trie = marisa_trie.RecordTrie("<I", dict_sorted)

current_dir = os.path.dirname(os.path.abspath(__file__))
filename = "dictionary.trie"
trie.save(os.path.join(current_dir, filename))
with open(os.path.join(current_dir, "mozc_filtered.tsv"), "w", encoding="utf-8") as f:
    # f.write("\n".join(x for x in filtered_tsv))
    f.write("\n".join(filtered_tsv))