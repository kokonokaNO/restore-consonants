import marisa_trie
import os
import csv
from trie.flick_pattern import vow2flick

current_dir = os.path.dirname(os.path.abspath(__file__))

trie = marisa_trie.RecordTrie("<I")
trie.load(os.path.join(current_dir, "trie/dictionary.trie"))

# mozc_filtered.tsv: yomi \t lid \t rid \t cost \t surface
with open(os.path.join(current_dir, "trie/mozc_filtered.tsv"), "r", encoding="utf-8") as f:
    reader = csv.reader(f, delimiter="\t")
    plane = [row for row in reader]

# バイグラム行列の読み込み
_connection_path = os.path.join(current_dir, "../../mozc-master/src/data/dictionary_oss/connection_single_column.txt")
_connection_n = 0
_connection_matrix = []

def _load_connection():
    global _connection_n, _connection_matrix
    if _connection_matrix:
        return
    with open(_connection_path) as f:
        _connection_n = int(f.readline())
        _connection_matrix = [int(f.readline()) for _ in range(_connection_n * _connection_n)]

def bigram_cost(rid: int, lid: int) -> int:
    _load_connection()
    return _connection_matrix[rid * _connection_n + lid]


def vow2list(st: str) -> list:
    flick = vow2flick(st)
    hits = trie.get(flick)
    if not hits:
        return []
    return [plane[h[0]] for h in hits]


def beam_search(st: str, k: int = 30) -> list:
    flick = vow2flick(st)
    n = len(flick)

    # dp[i] = position i に至る上位k件の (累積コスト, バックポインタ, 単語)
    # バックポインタ: (前のposition, 前のエントリのインデックス)
    dp = [[] for _ in range(n + 1)]
    dp[0] = [(0, None, None)]  # BOS

    for start in range(n):
        if not dp[start]:
            continue
        for end in range(start + 1, n + 1):
            seg = flick[start:end]
            hits = trie.get(seg)
            if not hits:
                continue
            words = [plane[h[0]] for h in hits]
            for word in words:
                lid = int(word[1])
                rid = int(word[2])
                cost = int(word[3])
                for prev_idx, (prev_cost, _, prev_word) in enumerate(dp[start]):
                    prev_rid = int(prev_word[2]) if prev_word else 0  # BOS.rid=0
                    bc = bigram_cost(prev_rid, lid)
                    total = prev_cost + cost + bc
                    dp[end].append((total, (start, prev_idx), word))

            # 上位k件に刈り込む
            dp[end] = sorted(dp[end], key=lambda x: x[0])[:k]

    # EOSとのバイグラムを考慮して最終スコアを計算
    final = []
    for idx, (cost, bp, word) in enumerate(dp[n]):
        eos_cost = bigram_cost(int(word[2]) if word else 0, 0)
        final.append((cost + eos_cost, idx))
    final.sort()

    # 経路を逆順に復元
    results = []
    for _, idx in final[:k]:
        path = []
        pos = n
        entry_idx = idx
        while dp[pos][entry_idx][1] is not None:
            word = dp[pos][entry_idx][2]
            path.append(word[4])  # surface
            prev_pos, prev_idx = dp[pos][entry_idx][1]
            pos = prev_pos
            entry_idx = prev_idx
        results.append("".join(reversed(path)))

    return results


if __name__ == "__main__":
    # bigram_costが実際に動いているか確認
    print(bigram_cost(0, 0))      # BOSコスト
    print(_connection_path)        # パスが正しいか
    print(_connection_n)           # 2672になっているか
    st = "IOUAIOUE"
    results = beam_search(st)

    print(st)
    for result in results:
        print(result)
    # print(results)

