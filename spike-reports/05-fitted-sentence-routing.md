# Fitted local sentence router

## Setup

EmbeddingGemma 2 text 270M supplied the features for a fitted MediaPipe DecisionMaker classification head. Training used 36 short examples, 12 each for courtesy, policy claims, and case-specific claims. Exact training sentences were disjoint from the 38 evaluation sentences described in the [sentence and clause report](04-sentence-and-clause-checking.md). The runner exported the head, loaded it into a fresh DecisionMaker instance, and routed each sentence using the highest-scoring class.

## Findings

| Test class | Correct route |
|---|---:|
| Courtesy | 13/13 |
| Policy claim | 19/20 |
| Case-specific claim | 4/5 |
| All sentences | 36/38 |

At the highest-scoring-class decision, zero of 25 material statements were routed to courtesy. A courtesy confidence cutoff of 0.85 skipped zero of the 13 courtesy sentences. The fitted head was 12,511 bytes, took 6.1 s to export, and ran in 157 ms median per sentence. The model bundle also needs to be present at runtime.

**Pros.** A small, reloadable head can separate courtesy from material statements and distinguish which evidence source a fact needs.

**Cons.** Routing adds latency to each sentence. The two errors between policy and case routes can send a factual claim to the wrong source. Zero skipped claims on this synthetic set provides limited evidence about skip safety on customer traffic.

Run record in the temporary workspace was `fitted-routing-result.json`.
