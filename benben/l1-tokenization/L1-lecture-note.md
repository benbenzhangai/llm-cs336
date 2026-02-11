

## Why small model and large models are different:

Small model spends more FLOPS on MHA, but large model spends on FNN
Emergent ability in large scale

## Learn:
Mechenics
Mindset: Scaling, optimization
Intuitions: what arch/data leads to good models

## Intuition
Accuracy = efficiency + resources

Maximize efficiency: What’s the best model one can build given the data and compute

## History
In 2007, Google trained 5-gram model with 2T tokens but no good luck. 
OpenAI's engineering effort matters for taking the ingredients from market.

## Assignments
- Implement locally, test for correctness, then run on cluster


## Structure

### 1. Basics
- Tokenization: BPE
- Architecture: Transformer and variants
- Training: Optimizer, learning rate schedule, regularization

## 2. System
- Kernel: how to handle the memory data transport to compute
- parallelism
- inference

## 3. Scaling laws

## 4. Data
evaluation
data curation
data preparation: parse from html. dedup, filtering out harmful content by classifiers

## 5. Alignment
SFT
RL: PPO, DPO, GRPO


# Efficiency drives design


# Tokenization
Tokenizer playground
- space is part of token: "hello" differs " hello"
- numbers are tokenized every few digits

compression_ratio = bytes/words = 1.66 GPT tokenizer

Choices:
- Character-based tokenizer: very big vocab size; some chars are rare, inefficient use of tokens
- Byte-based: only 256 choices of bytes; small vocab --> long sequences, compression ratio = 1 -> attention is O(N**2)
- word tokenizer: split the sentence, tranditional NLP --> vocab size is unbounded
- BPE(Byte pair encoding): 2015 for NLP; 2019 in GPT2
train the tokenizer

BPE Algo:
- List the bytes [0-255]
- Count the frequencies 
- merge the most common pairs and rename an index, (116, 104) -> 256
- iterate

The indices of the sentence is shrinking because of the merge

Assignment 1 will be improving the naive BPE

https://github.com/stanford-cs336/assignment1-basics/tree/main?tab=readme-ov-file 