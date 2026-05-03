import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "rinna/japanese-gpt2-small"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=False)
tokenizer.do_lower_case = True
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model.eval()

def score_word(context: str, word: str) -> float:
    """文脈の後にその単語が続く確率（対数確率の和）を返す"""
    # 文脈 + 単語を結合してトークン化
    full_ids = tokenizer.encode(context + word, add_special_tokens=False, return_tensors="pt")
    ctx_ids  = tokenizer.encode(context,        add_special_tokens=False, return_tensors="pt")
    
    ctx_len = ctx_ids.shape[1]
    
    with torch.no_grad():
        output = model(full_ids)
    
    # 各位置のlogitsから、単語部分のトークンの確率を取り出して積算
    log_prob = 0.0
    for i in range(ctx_len, full_ids.shape[1]):
        logits = output.logits[0, i - 1]  # i番目トークンを予測するのはi-1番目の出力
        log_prob += torch.log_softmax(logits, dim=-1)[full_ids[0, i]].item()
    
    return log_prob  # 対数確率（大きいほど良い）

def rank_candidates(context: str, candidates: list[str]) -> list[tuple[str, float]]:
    results = [(word, score_word(context, word)) for word in candidates]
    return sorted(results, key=lambda x: x[1], reverse=True)


# 動作確認
# context = "今日は外で"
# candidates = ["食べる", "出かける", "寿司", "カレー", "パスタ", "ラーメン"]

# ranked = rank_candidates(context, candidates)
# for word, score in ranked:
#     print(f"{word}: {score:.4f}")