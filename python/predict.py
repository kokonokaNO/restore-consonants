import marisa_trie
import os
import csv
from trie.flick_pattern import vow2flick 
from gpt.gpt import rank_candidates

# ロードして確認
current_dir = os.path.dirname(os.path.abspath(__file__))

trie = marisa_trie.RecordTrie("<I")
trie.load(os.path.join(current_dir, "trie/dictionary.trie"))

with open(os.path.join(current_dir, "trie/mozc_plane.csv"), "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    plane = [tuple(row) for row in reader]

# 相応の報いが必要だ
v = vow2flick
pt = v("OUOUOUAU")


for tail in range(1, len(pt)+1):
    p = pt[0:tail]
    result = trie.get(p)
    if result == None:
        print(f"{p}:None")
    else:
        print(f"{p}:{len(result)}")
    print("==========================")


def vow2list(st: string) -> list:
    flick = vow2flick(st)
    return [plane[x[0]] for x in trie.get(flick)]

# print([plane[x[0]] for x in trie.get(pt)])
# print(vow2list("OUOU"))

st1 = "OUOU"
st2 = "UUI"

contexts1 = vow2list("OUOU")
contexts2 = vow2list("UUI")

print(len(contexts1))
print(len(contexts2))
# result = []
# print([context2[0] for context2 in contexts2])
# for context1 in contexts1:
#     ranked = rank_candidates(context1[1]+"の", [context2[1] for context2 in contexts2])
#     for word, score in ranked:
#         # print(f"{context1[1]+"の"+word}: {score:.4f}")
#         result.append((f"{context1[1]}の{word}", f"{score:.4f}"))

# print(result)

# result_sorted = sorted(result, key=lambda x:float(x[1]))

# print(result_sorted)

# with open("temp.csv", "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     for r in result_sorted:
#         writer.writerow(r)