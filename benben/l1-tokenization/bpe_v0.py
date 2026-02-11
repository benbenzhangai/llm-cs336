from collections import defaultdict
from collections import Counter
import regex as re

# Step 1: Initialize the vocabulary
def init_vocab(special_tokens: list[str] | None = None) -> dict[int, bytes]:
    vocab = defaultdict(bytes)  # idx -> byte representation
    for x in range(256):
        vocab[x] = bytes([x])
    if special_tokens:
        for token in special_tokens:
            vocab[len(vocab)] = token.encode("utf-8")
    return vocab

# string = """ 
# low low low low low
# lower lower widest widest widest
# newest newest newest newest newest newest <|endoftext|>
# """
# vocab = init_vocab(special_tokens=["<|endoftext|>"])
# print(vocab)


# Step 2: Pre-tokenize the text
def pre_tokenize(text: str) -> dict[tuple[bytes], int]:
    PAT = r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""
    counter = Counter()
    for m in re.findall(PAT, text):
        counter[tuple(bytes([b]) for b in m.encode("utf-8"))] += 1
        ## Example tuple(bytes([b]) for b in 'low'.encode("utf-8")) -> (b'l', b'o', b'w')
    return counter

# string = """ 
# low low low low low
# lower lower widest widest widest
# newest newest newest newest newest newest <|endoftext|>
# """
# pre_token = pre_tokenize(string)
# print(pre_token)

## Merge the most common pair
def merge_most_common_pair(pre_token_counter: dict[tuple[bytes, ...], int], vocab: dict[int, bytes]):
    # Step 1: Count adjacent pairs in each pre-token
    # e.g. token = (b'n', b'e', b'w', b'e', b's', b't') with freq=6
    #   pairs: (b'n',b'e'), (b'e',b'w'), (b'w',b'e'), (b'e',b's'), (b's',b't')
    #   each gets +6 added to its count
    pair_counter = Counter()
    for token, freq in pre_token_counter.items():
        for i in range(len(token) - 1):
            pair = (token[i], token[i + 1])
            pair_counter[pair] += freq

    # Step 2: Find the most common pair
    # When tied on count, pick the lexicographically *greater* pair (per the assignment spec)
    if not pair_counter:
        return pre_token_counter, vocab  # nothing left to merge
    most_common_pair = max(pair_counter, key=lambda p: (pair_counter[p], p))
    a, b = most_common_pair
    merged = a + b  # concatenate bytes, e.g. b'e' + b's' = b'es'

    # Step 3: Add merged token to vocab
    vocab[len(vocab)] = merged

    # Step 4: Replace every occurrence of the pair in all pre-tokens
    # e.g. if pair is (b'e', b's'), then
    #   (b'n', b'e', b'w', b'e', b's', b't') -> (b'n', b'e', b'w', b'es', b't')
    # The new counter is copying the keys except for the pair that is merged
    new_counter = Counter()
    for token, freq in pre_token_counter.items():
        new_token = []
        i = 0
        while i < len(token):
            # if current + next matches the pair, merge them
            if i < len(token) - 1 and token[i] == a and token[i + 1] == b:
                new_token.append(merged)
                i += 2  # skip both elements
            else:
                new_token.append(token[i])
                i += 1
        new_counter[tuple(new_token)] = freq

    return new_counter, vocab

# string = """ 
# low low low low low
# lower lower widest widest widest
# newest newest newest newest newest newest <|endoftext|>
# """
# pre_token = pre_tokenize(string)
# vocab = init_vocab(special_tokens=["<|endoftext|>"])
# new_pre_token, vocab = merge_most_common_pair(pre_token, vocab)
# print(vocab)


def train_bpe(text: str, max_vocab_size: int, special_tokens: list[str] | None = None) -> dict[int, bytes]:
    vocab = init_vocab(special_tokens=special_tokens)
    pre_token = pre_tokenize(text)
    max_iter = max_vocab_size - len(vocab)  # only need merges to fill remaining slots
    for _ in range(max_iter):
        new_pre_token, vocab = merge_most_common_pair(pre_token, vocab)
        pre_token = new_pre_token
    return vocab

string = """ 
low low low low low
lower lower widest widest widest
newest newest newest newest newest newest <|endoftext|>
"""
vocab = train_bpe(string, max_vocab_size=263, special_tokens=["<|endoftext|>"])
print(vocab)

