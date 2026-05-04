import marisa_trie
import os
import csv
from trie.flick_pattern import vow2flick 
# from gpt.gpt import rank_candidates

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


def vow2list(st: str) -> list:
    flick = vow2flick(st)
    return [plane[x[0]] for x in trie.get(flick)]




def beam_search(st: str, k: int = 10):
    flick = vow2flick(st)
    n = len(flick)
    
    # dp[i] = position iに至る上位k件の (累積コスト, 経路リスト)
    dp = [[] for _ in range(n + 1)]
    dp[0] = [(0, [])]  # BOS

    for start in range(n):
        if not dp[start]: continue
        for end in range(start + 1, n + 1):
            seg = flick[start:end]
            hits = trie.get(seg)
            if not hits: continue
            words = [plane[h[0]] for h in hits]
            for word in words:
                lid, rid, cost = int(word[1]), int(word[2]), int(word[3])
                for prev_cost, prev_path in dp[start]:
                    prev_rid = prev_path[-1][2] if prev_path else 0  # BOS.rid=0
                    bc = bigram_cost(prev_rid, lid)
                    total = prev_cost + int(cost) + bc
                    dp[end].append((total, prev_path + [word]))
        
        # 上位k件に刈り込む
        dp[start + 1] = sorted(dp[start + 1], key=lambda x: x[0])[:k]
    
    return dp[n]
    
# ビームサーチ
st = "OOAIIENIEUE"
result = beam_serch(st)
print(result)