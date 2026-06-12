# SharkLM

> **Note: このリポジトリは現在開発中です。未完成・書きかけの状態です。**

フリック入力の母音列から日本語変換候補を生成するIMEエンジンです。  
mozcの辞書とバイグラムコスト行列を用いたビームサーチで変換候補を出力します。

## 仕組み

1. フリック入力の母音列（例: `IOUAIOUE`）をフリックパターンに変換
2. mozcフィルタ済み辞書（marisa-trie）で候補単語を検索
3. ビームサーチ＋バイグラムコストで最適な単語列を出力

## セットアップ

### 必要なデータ

以下を `data/` 以下に配置してください（git管理外）。

| ファイル | 入手先 |
|---|---|
| `data/mozc/mozc_dictionary.txt` | [google/mozc](https://github.com/google/mozc) |
| `data/skk/SKK-JISYO.S.json` | [skk-dev/dict](https://github.com/skk-dev/dict) |
| `mozc-master/src/data/dictionary_oss/connection_single_column.txt` | [google/mozc](https://github.com/google/mozc) |

### インストール

```bash
uv sync
```

### 辞書の生成

```bash
cd python/trie
python load_mozc.py   # mozc_filtered.tsv と dictionary.trie を生成
python load_skk.py    # okuri_nasi_plane.csv と dictionary.trie を生成
```

## 使い方

```bash
python python/predict.py
```

`beam_search(st, k)` に母音列を渡すと、上位 `k` 件の変換候補を返します。

```python
from predict import beam_search

results = beam_search("IOUAIOUE", k=10)
for r in results:
    print(r)
```
