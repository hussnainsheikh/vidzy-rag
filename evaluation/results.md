# Retrieval Evaluation

## Knowledge update, 26 December 2026

Same model and thresholds. The knowledge now has 88 reviewed answers (76 before), and the dataset has 68 cases (58 before): 10 new ones about the control bar, the sound and volume, deleted images, page speed and the embed code. "Can I change the player skin?" now expects the skins answer, and "My viewers watch on mute, can they read along with what I say?" also accepts the new answer on watching without sound. Answers and phrasings were adjusted after first runs, so the figures are somewhat optimistic.

| Metric | 68-case dataset | The 58 earlier cases |
| --- | ---: | ---: |
| Top-1 accuracy (supported questions) | 91.1% | 89.1% |
| Recall@3 | 92.9% | 91.3% |
| Recall@5 | 98.2% | 97.8% |
| Supported-query response rate | 94.6% | 93.5% |
| No-answer accuracy | 87.5% | 87.5% |
| False-positive rate | 12.5% | 12.5% |
| Ambiguous-query handling accuracy | 100% | 100% |
| Median retrieval latency | 21.9 ms | 16.6 ms |
| P95 retrieval latency | 31.7 ms | 31.1 ms |

Accuracy by kind on the 68 cases: exact 100%, paraphrase 88%, terminology 92%, ambiguous 100%, out-of-domain 100%, no-answer 80%.

- The one false positive is still "Can Vidzy dub my video into another language?".
- No supported question receives a wrong direct answer. Misses outside the top three: "I want to find out which of two intros keeps people watching longer", "Can people skip straight to the pricing section of my demo video?", "Is there a native Zapier app for Vidzy?" and "Does Vidzy do split testing?".

## Knowledge update, 24 December 2026

Same model and thresholds as the baseline below. The knowledge now has 76 reviewed answers (39 before), and the dataset has 58 cases (26 before): the original 26, with the subtitles question now expecting the captions answer, plus 32 new cases for the features added since September. Some alternative phrasings were added to answers after a first run showed misses (then 8 of the 46 supported questions got no answer, now 4), so the paraphrase figures are somewhat optimistic.

| Metric | 58-case dataset | Original 26 cases |
| --- | ---: | ---: |
| Top-1 accuracy (supported questions) | 84.8% | 100% |
| Recall@3 | 91.3% | 100% |
| Recall@5 | 97.8% | 100% |
| Supported-query response rate | 91.3% | 93.3% |
| No-answer accuracy | 87.5% | 87.5% |
| False-positive rate | 12.5% | 12.5% |
| Ambiguous-query handling accuracy | 100% | 100% |
| Median retrieval latency | 19.9 ms | 16.1 ms |
| P95 retrieval latency | 36.0 ms | 30.0 ms |

Accuracy by kind on the 58 cases: exact 100%, paraphrase 75%, terminology 90%, ambiguous 100%, out-of-domain 100%, no-answer 80%.

- The one false positive in the original 26 is the old "no-transcription" case ("Does Vidzy generate subtitles and transcripts automatically?"): the captions answer now replies, correctly, that Vidzy has no automatic transcription. In the 58-case set that query expects the captions answer.
- The false positive in the 58-case set is "Can Vidzy dub my video into another language?": the chat shows related results led by the captions answer instead of declining.
- No supported question receives a wrong direct answer. Most paraphrases get related results (the reviewed answers as a list) rather than one direct answer: with this model they rarely reach the 0.68 direct-answer threshold.
- Misses outside the top three: "I want to find out which of two intros keeps people watching longer", "Can people skip straight to the pricing section of my demo video?" and "Does Vidzy do split testing?" (the A/B results answer comes first; the main A/B answer is not in the top three).

## Baseline, September 2026

The initial configuration uses `sentence-transformers/all-MiniLM-L6-v2`, normalized embeddings, cosine-scored Chroma retrieval, a `0.68` direct-answer threshold, a `0.35` related-results threshold, a meaningful-term overlap safeguard, and a `0.035` ambiguity margin.

Measured on the 26-case dataset after a warm model load, with the September knowledge:

| Metric | Result |
| --- | ---: |
| Top-1 accuracy (supported questions) | 93.3% |
| Recall@3 | 100% |
| Recall@5 | 100% |
| Supported-query response rate | 93.3% |
| No-answer accuracy | 100% |
| False-positive rate | 0% |
| Ambiguous-query handling accuracy | 100% |
| Median retrieval latency | 22.03 ms |
| P95 retrieval latency | 30.67 ms |

Run `python -m evaluation.evaluate --output evaluation/results.local.json` after indexing to reproduce the benchmark. Latency is machine-dependent.

The dataset is intentionally broader than Phase 1 aliases: it contains exact canonical questions, newly written paraphrases, terminology variations, ambiguous prompts, unrelated prompts, and unsupported-product/no-answer prompts. No LLM is involved in scoring.

The one Top-1 miss is the terminology query “Can an offer message be scheduled over the player?” The correct popup results remain within the top three, but the confidence policy safely declines rather than returning the incorrect top candidate. This is preferable to lowering the threshold and increasing false positives; adding more reviewed popup phrasing is the clearest future improvement.
