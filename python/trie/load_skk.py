import os
import json

import marisa_trie
from flick_pattern import flick_pattern

with open("data/skk/SKK-JISYO.S.json", "r", encoding="utf-8") as f:
    data_json = json.load(f)

okuri_nasi_json = data_json["okuri_nasi"]
okuri_nasi_plane=[]

# keyが音, valueが書き
for key, value in okuri_nasi_json.items():
    if flick_pattern(key):
        for v in value:
            okuri_nasi_plane += [(key, v)]

dict = [
    (flick_pattern(read_write[0]), (index,)) for index, read_write in enumerate(okuri_nasi_plane)
]

dict_sorted = sorted(dict, key=lambda x: x[0])
trie = marisa_trie.RecordTrie("<I", dict_sorted)

current_dir = os.path.dirname(os.path.abspath(__file__))
filename = "dictionary.trie"
trie.save(os.path.join(current_dir, filename))
with open(os.path.join(current_dir, "okuri_nasi_plane.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(x[0]+","+x[1] for x in okuri_nasi_plane))