# Contoh abstrak per usulan (catatan pribadi)

Hanya untuk kamu baca. **Semua angka di bawah ini karangan**, dibuat supaya kamu bisa membayangkan
bentuk paper kalau memilih usulan tersebut. Jangan pakai angka ini di naskah. Setelah hasil lab
keluar, ganti dengan angka sungguhan dari `reports/`.

Abstrak ditulis dalam bahasa Inggris seperti di jurnal. Nama metode (huruf kapital) hanya usulan
nama dan boleh kamu ganti.

**Angka karangan yang dipakai bersama** (supaya antarabstrak konsisten):

| Dataset | Metrik | Konteks penuh | Baseline terbaik pada 2K token |
|---|---|---|---|
| RepoQA SNF (600 tugas, 6 bahasa, jendela 16K) | pass@1 (BLEU ≥ 0,8) | 0,58 | LongCodeZip 0,51 |
| RepoBench-P | Edit Similarity (ES) | 61,0 | BM25 55,2 |
| LongCodeU (8–32K) | akurasi | 0,44 | RAG embedding 0,39 |
| LCA bug localization | recall file dalam anggaran | – | RAG embedding 0,57 |

Model penjawab: Qwen2.5-Coder-7B-Instruct. Anggaran 2K token = sekitar 8× lebih sedikit dari 16K.

Dataset tiap versi multi mengikuti ROADMAP tabel 2 (kolom berlaku/tidak berlaku masih perkiraan,
dicek saat D1).

---

## S1. BM25 terstruktur

### S1-a (RepoQA saja)

Large language models (LLMs) struggle to locate a specific function in long code contexts, and
feeding the entire repository window is costly. Recent prompt compression methods rely on additional
language models to rank or prune code, which adds computation without guaranteeing better retrieval.
This study presents FIELDRANK, a training-free context selection method that splits each function
into four fields (name, signature, comments, and body), scores each field with BM25 after
identifier-aware tokenization, and combines the field rankings with weighted reciprocal rank fusion
under a fixed token budget. Evaluated on the RepoQA Search-Needle-Function benchmark (600 tasks, six
programming languages) with Qwen2.5-Coder-7B-Instruct, FIELDRANK achieves a pass@1 of 0.57 using
2,048 tokens, matching the full 16K-token context (0.58) with 87% fewer tokens and outperforming
LongCodeZip (0.51) and LLMLingua-2 (0.38) at the same budget, without any extra model calls.

### S1-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Selecting the right parts of a long codebase is central to making LLMs understand code within a
limited context window. Existing approaches either compress code with auxiliary language models or
retrieve chunks with generic text retrieval, and are rarely compared under equal token budgets. This
study presents FIELDRANK, a training-free selection method that treats each function as a
structured document with name, signature, comment, and body fields, scores them with
identifier-aware BM25, and fuses the field rankings with weighted reciprocal rank fusion. Across four
benchmarks (RepoQA function search, RepoBench-P cross-file completion, LongCodeU relation
understanding, and LCA bug localization) at a 2K-token budget, FIELDRANK matches or exceeds the
strongest baseline on all four (RepoQA pass@1 0.57 vs. 0.51; RepoBench-P ES 57.8 vs. 55.2;
LongCodeU accuracy 0.41 vs. 0.39; bug localization recall 0.61 vs. 0.57), showing that structured
lexical selection is a strong and cheap alternative to model-based compression.

---

## S2. LLM memilih dari indeks

### S2-a (RepoQA saja)

Locating a function in a long code context requires deciding which parts of the code are worth
reading. Lexical retrieval misses paraphrased descriptions, while compressing the whole context with
language models is expensive. This study presents INDEXPICK, a two-step approach in which the LLM
first reads a compact index of function signatures and docstrings, selects the most relevant
candidates, and then answers using only the selected functions within a fixed token budget, with the
index cost counted in the budget. On RepoQA Search-Needle-Function (600 tasks), INDEXPICK reaches a
pass@1 of 0.54 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full 16K context,
reducing input tokens by 85% while letting the model itself decide what to read.

### S2-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

LLMs increasingly serve as their own context selectors, but whether this beats cheap retrieval under
equal token budgets remains unclear. This study presents INDEXPICK, which shows the model a compact
index of function signatures and comments, asks it to pick relevant units, and builds the final
context from those units, counting every extra call against the budget. Across RepoQA, RepoBench-P,
LongCodeU, and LCA bug localization at 2K tokens, INDEXPICK improves over the best baseline on
RepoQA (pass@1 0.54 vs. 0.51) and LongCodeU (accuracy 0.42 vs. 0.39), ties on bug localization
(recall 0.57), and trails BM25 on RepoBench-P (ES 54.0 vs. 55.2), indicating that LLM-driven
selection helps most when queries are written in natural language.

---

## S3. Kaskade (S1 menyaring, LLM memilih)

### S3-a (RepoQA saja)

Cheap lexical retrieval is fast but imprecise, while LLM-based selection is precise but expensive
when applied to every function in a long context. This study presents CASCADESEL, a
retrieve-then-select pipeline in which structured BM25 first narrows the code to 20 candidate
functions, and the LLM then chooses the final functions from this short list within a fixed token
budget. On RepoQA Search-Needle-Function (600 tasks, six languages), CASCADESEL attains a pass@1 of
0.60 at 2,048 tokens, exceeding both the full 16K-token context (0.58) and LongCodeZip (0.51), while
using 82% fewer tokens including the selection call.

### S3-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Combining cheap retrieval with selective LLM judgment is a promising way to manage long code
contexts, but its benefit across code tasks has not been measured under equal budgets. This study
presents CASCADESEL, which uses structured BM25 to shortlist candidate functions and an LLM to select
the final context, with all selection tokens counted in the budget. Evaluated on four benchmarks
(RepoQA, RepoBench-P, LongCodeU, and LCA bug localization) at 2K tokens, CASCADESEL outperforms the
strongest baseline on every benchmark (RepoQA pass@1 0.60 vs. 0.51; RepoBench-P ES 56.9 vs. 55.2;
LongCodeU 0.43 vs. 0.39; bug localization recall 0.63 vs. 0.57), demonstrating that a small LLM step
on top of lexical filtering generalizes across code understanding tasks.

---

## S4. Jumlah fungsi adaptif

### S4-a (RepoQA saja)

Context selection methods usually keep a fixed number of code units, wasting tokens on easy queries
and missing evidence on hard ones. This study presents ADAPTK, which decides how many functions to
include from the score margin between top-ranked candidates, keeping fewer functions when the
ranking is confident and more when it is ambiguous. On RepoQA Search-Needle-Function (600 tasks),
ADAPTK reaches a pass@1 of 0.56 with an average of 1,240 tokens, compared with 0.57 for fixed-size
structured retrieval at 2,048 tokens and 0.51 for LongCodeZip, cutting token usage by a further 39%
with almost no loss in accuracy.

### S4-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

A fixed context size is rarely optimal across queries and tasks. This study presents ADAPTK, a
budget-adaptive selection rule that sets the number of included code units from the confidence
margin of the retrieval ranking. Across RepoQA, RepoBench-P, LongCodeU, and LCA bug localization,
ADAPTK keeps the accuracy of the best fixed-budget baseline within one point on all four benchmarks
(RepoQA pass@1 0.56 vs. 0.51; RepoBench-P ES 55.0 vs. 55.2; LongCodeU 0.40 vs. 0.39; recall 0.58
vs. 0.57) while using on average 35% fewer tokens, showing that adaptive context length is a simple
and general efficiency gain.

---

## S5. HyDE kode

### S5-a (RepoQA saja)

Natural language descriptions and source code use different vocabularies, which makes lexical
retrieval miss relevant functions. This study presents HYCODE, which asks the LLM to write a
hypothetical implementation of the described function and uses this draft as the retrieval query
over the long code context, with the draft tokens counted in the budget. On RepoQA
Search-Needle-Function (600 tasks), HYCODE achieves a pass@1 of 0.59 at 2,048 tokens, compared with
0.57 for description-only retrieval, 0.51 for LongCodeZip, and 0.58 for the full 16K context, with
the largest gains on tasks whose descriptions share few words with the target code.

### S5-b (RepoQA, LongCodeU, LCA bug localization)

The vocabulary gap between natural language and code limits retrieval-based context selection.
This study presents HYCODE, which bridges the gap by generating a hypothetical code snippet from the
natural language query and retrieving with it. We evaluate on three benchmarks whose queries are
written in natural language: RepoQA, LongCodeU, and LCA bug localization (RepoBench-P is excluded
because its queries are already code). At a 2K-token budget, HYCODE improves over the strongest
baseline on all three (RepoQA pass@1 0.59 vs. 0.51; LongCodeU 0.42 vs. 0.39; bug localization
recall 0.64 vs. 0.57), with the largest gains for low-overlap queries.

---

## S6. LLM membandingkan dua kandidat

### S6-a (RepoQA saja)

Retrieval rankings often place the correct function in second place when two candidates look
similar. This study presents PAIRCHECK, which detects close calls from the score gap between the top
two candidates and, only in those cases, asks the LLM to compare the pair in both orders before
building the final context. On RepoQA Search-Needle-Function (600 tasks), PAIRCHECK triggers on 23%
of tasks and raises pass@1 from 0.57 to 0.59 at 2,048 tokens, above LongCodeZip (0.51) and the full
16K context (0.58), with an average overhead of only 140 tokens per task.

### S6-b (RepoQA, LCA bug localization)

When retrieval is uncertain between two candidates, a short pairwise judgment by an LLM can correct
the ranking. This study presents PAIRCHECK, which applies order-balanced pairwise comparison only
when the top two candidates have close scores. We evaluate on the two benchmarks that require a
single target unit: RepoQA function search and LCA bug localization. At 2K tokens, PAIRCHECK
improves over the strongest baseline on both (RepoQA pass@1 0.59 vs. 0.51; bug localization recall
0.62 vs. 0.57) while invoking the LLM on fewer than a quarter of queries.

---

## S7. Tetangga graf panggilan

### S7-a (RepoQA saja)

Functions rarely make sense in isolation; their callers and callees often carry the context needed
to recognize them. This study presents CALLEXPAND, which retrieves the top functions with structured
BM25 and then fills the remaining token budget with their direct neighbors in the call graph. On
RepoQA Search-Needle-Function (600 tasks), CALLEXPAND achieves a pass@1 of 0.56 at 2,048 tokens,
compared with 0.51 for LongCodeZip and 0.58 for the full context, and recovers 31% of the failures
of plain retrieval in which the target was ranked just below the cut-off.

### S7-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Code understanding depends on relations between functions, which flat retrieval ignores. This study
presents CALLEXPAND, which augments retrieved functions with their call-graph neighbors under a fixed
token budget. Across RepoQA, RepoBench-P, LongCodeU, and LCA bug localization at 2K tokens,
CALLEXPAND improves over the best baseline on all four (RepoQA 0.56 vs. 0.51; RepoBench-P ES 57.1 vs.
55.2; LongCodeU 0.44 vs. 0.39; recall 0.60 vs. 0.57), with the largest gain on LongCodeU, whose
questions explicitly target inter-function relations.

---

## S8. Pointer (LLM menjawab ID)

Hanya berlaku di RepoQA, karena jawabannya harus berupa salinan fungsi utuh. Versi multi dataset
tidak ada.

### S8-a (RepoQA saja)

When an LLM must reproduce a function from a long context, errors often come from copying rather
than from finding the function. This study presents POINTERQA, in which the model receives
candidate functions labeled with opaque identifiers, answers with the identifier only, and the
system copies the selected function verbatim. On RepoQA Search-Needle-Function (600 tasks), POINTERQA
reaches a pass@1 of 0.63 at 2,048 tokens, above the full 16K-token context (0.58) and LongCodeZip
(0.51), while reducing generated tokens by 95%. We report it separately as a tool-assisted setting,
since the final answer is produced by the system rather than generated by the model.

---

## S9. Kata + makna (hybrid)

### S9-a (RepoQA saja)

Lexical retrieval captures exact identifiers but misses paraphrases, whereas dense code embeddings
capture meaning but miss rare names. This study presents HYFUSE, a hybrid context selection method
that ranks functions with both structured BM25 and a contrastive code embedding model, fuses the two
rankings with reciprocal rank fusion, and fills a fixed token budget function by function. On RepoQA
Search-Needle-Function (600 tasks), HYFUSE achieves a pass@1 of 0.60 at 2,048 tokens, compared with
0.57 for BM25 alone, 0.53 for embedding retrieval alone, 0.51 for LongCodeZip, and 0.58 for the full
16K context.

### S9-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Neither lexical nor dense retrieval alone is reliable across code tasks with different query types.
This study presents HYFUSE, which fuses field-aware BM25 and code embedding rankings at the function
level and packs the result into a fixed token budget. Across four benchmarks (RepoQA, RepoBench-P,
LongCodeU, and LCA bug localization) at 2K tokens, HYFUSE outperforms the strongest baseline on all
four (RepoQA pass@1 0.60 vs. 0.51; RepoBench-P ES 58.3 vs. 55.2; LongCodeU 0.43 vs. 0.39; recall
0.65 vs. 0.57) without any LLM call during selection.

---

## S10. Makna per bidang

### S10-a (RepoQA saja)

Embedding a whole function into a single vector mixes its name, interface, documentation, and
implementation, blurring the signal that matches a natural language description. This study
presents FIELDDENSE, which embeds each field of a function separately and combines the field
similarities with weights tuned on a development split. On RepoQA Search-Needle-Function (600
tasks), FIELDDENSE reaches a pass@1 of 0.56 at 2,048 tokens, compared with 0.53 for whole-function
embedding retrieval, 0.51 for LongCodeZip, and 0.58 for the full 16K context.

### S10-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Dense retrieval for code usually encodes each unit as a single vector. This study presents
FIELDDENSE, a multi-field dense retrieval method that encodes function names, signatures, comments,
and bodies separately and fuses their similarities. Across RepoQA, RepoBench-P, LongCodeU, and LCA
bug localization at 2K tokens, FIELDDENSE improves over whole-function embedding retrieval on all four
and over the strongest baseline on three (RepoQA 0.56 vs. 0.51; LongCodeU 0.41 vs. 0.39; recall 0.60
vs. 0.57), while trailing BM25 on RepoBench-P (ES 54.6 vs. 55.2).

---

## S11. Pandangan bahasa alami dari kode

### S11-a (RepoQA saja)

Natural language queries are matched poorly against raw source code, whose identifiers and syntax
differ from ordinary text. This study presents NLVIEW, which converts each function into a natural
language view by splitting identifiers into words, extracting comments and parameter names, and
removing syntax, then retrieves functions by matching the query against these views. On RepoQA
Search-Needle-Function (600 tasks), NLVIEW achieves a pass@1 of 0.59 at 2,048 tokens, compared with
0.51 for LongCodeZip and 0.58 for the full context, and improves pass@1 by 9 points over raw-code
retrieval on low lexical-overlap queries.

### S11-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

The mismatch between natural language and code is a core obstacle to selecting relevant context
for LLMs. This study presents NLVIEW, a text normalization approach that represents each code unit
as readable natural language before retrieval. Across RepoQA, RepoBench-P, LongCodeU, and LCA bug
localization at 2K tokens, NLVIEW outperforms the strongest baseline on all four benchmarks (RepoQA
pass@1 0.59 vs. 0.51; RepoBench-P ES 56.0 vs. 55.2; LongCodeU 0.42 vs. 0.39; recall 0.66 vs. 0.57),
with the largest gain on bug localization, where issue reports share few words with source code.

---

## S12. Jembatan kosakata dari repo

### S12-a (RepoQA saja)

Descriptions of code often use words that never appear in the code itself, such as "remove" for a
function named `prune`. This study presents VOCABRIDGE, an unsupervised query expansion method that
learns word associations between comments and code identifiers within the same repository using
pointwise mutual information, and expands the query with the strongest associated code terms before
retrieval. On RepoQA Search-Needle-Function (600 tasks), VOCABRIDGE achieves a pass@1 of 0.60 at
2,048 tokens, compared with 0.57 without expansion, 0.51 for LongCodeZip, and 0.58 for the full
context, with gains concentrated on low-overlap queries (+11 points).

### S12-b (RepoQA, LongCodeU, LCA bug localization)

Vocabulary mismatch between natural language and source code limits retrieval-based context
selection. This study presents VOCABRIDGE, which builds a repository-specific translation model from
co-occurring comment and identifier terms and uses it to expand natural language queries. We
evaluate on three benchmarks with natural language queries: RepoQA, LongCodeU, and LCA bug
localization (RepoBench-P is excluded because its queries are code). At 2K tokens, VOCABRIDGE
outperforms the strongest baseline on all three (RepoQA 0.60 vs. 0.51; LongCodeU 0.42 vs. 0.39;
recall 0.67 vs. 0.57), without training data or LLM calls.

---

## S13. Umpan balik semu (PRF)

### S13-a (RepoQA saja)

Short descriptions provide limited evidence for retrieval in long code contexts. This study presents
CODEPRF, which applies pseudo-relevance feedback: it takes the top-ranked functions from a first
retrieval pass, extracts their most informative terms with a relevance model, and reruns retrieval
with the expanded query. On RepoQA Search-Needle-Function (600 tasks), CODEPRF reaches a pass@1 of
0.58 at 2,048 tokens, matching the full 16K context (0.58) and exceeding LongCodeZip (0.51), at the
cost of one additional lexical search.

### S13-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Pseudo-relevance feedback is a classic way to enrich short queries, but it has not been evaluated
for LLM context selection in code. This study presents CODEPRF, which adapts the RM3 relevance model
to function-level code retrieval under a fixed token budget. Across RepoQA, RepoBench-P, LongCodeU,
and LCA bug localization at 2K tokens, CODEPRF improves over the strongest baseline on all four
(RepoQA 0.58 vs. 0.51; RepoBench-P ES 56.4 vs. 55.2; LongCodeU 0.40 vs. 0.39; recall 0.61 vs.
0.57), adding negligible computation.

---

## S14. Resolusi definisi dari kueri kode

Tidak berlaku di RepoQA (kuerinya bahasa alami). Versi satu dataset memakai RepoBench-P.

### S14-a (RepoBench-P saja)

Cross-file code completion fails when the model does not see the definitions of the symbols used in
the unfinished code. This study presents DEFRESOLVE, which parses the code prefix, resolves the
classes and functions it references to their definitions elsewhere in the repository, and places
those definitions in the context within a fixed token budget. On RepoBench-P, DEFRESOLVE achieves an
Edit Similarity of 60.2 and an exact match of 35.1% at 2,048 tokens, compared with 55.2 ES for BM25
retrieval and 61.0 ES for the full context, using 80% fewer tokens.

### S14-b (RepoBench-P, LongCodeU)

LLMs need the definitions behind the symbols they read or write, but retrieval by textual similarity
often misses them. This study presents DEFRESOLVE, a symbol-resolution approach that follows
references in a code query to their definitions and packs them into the context. We evaluate on the
two benchmarks whose queries contain code or explicit relations: RepoBench-P and LongCodeU. At 2K
tokens, DEFRESOLVE outperforms the strongest baseline on both (RepoBench-P ES 60.2 vs. 55.2;
LongCodeU 0.45 vs. 0.39), showing that program analysis complements text retrieval when queries
are code.

---

## S15. Graf + PageRank terpersonalisasi

### S15-a (RepoQA saja)

Retrieval scores treat functions independently, although related functions reinforce each other's
relevance. This study presents GRAPHRANK, which propagates initial retrieval scores over the
function call graph with personalized PageRank and selects functions by the propagated scores under
a fixed token budget. On RepoQA Search-Needle-Function (600 tasks), GRAPHRANK reaches a pass@1 of
0.55 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full context.

### S15-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Code relevance is relational: a function matters partly because of what it calls and what calls it.
This study presents GRAPHRANK, which combines lexical retrieval with personalized PageRank over the
call graph to select context for LLMs. Across RepoQA, RepoBench-P, LongCodeU, and LCA bug
localization at 2K tokens, GRAPHRANK outperforms the strongest baseline on three benchmarks
(RepoQA 0.55 vs. 0.51; LongCodeU 0.45 vs. 0.39; recall 0.60 vs. 0.57) and ties on RepoBench-P (ES
55.3 vs. 55.2).

---

## S16. Fokus utuh + peta tanda tangan + knapsack

### S16-a (RepoQA saja)

Selecting whole functions wastes the token budget on long bodies, while dropping functions removes
the model's view of the codebase. This study presents FOCUSMAP, which keeps the most relevant
functions in full, represents the rest by their signatures as a compact map, and chooses the
combination with a knapsack optimization under a fixed token budget. On RepoQA
Search-Needle-Function (600 tasks), FOCUSMAP achieves a pass@1 of 0.58 at 2,048 tokens, matching the
full 16K context (0.58) and exceeding LongCodeZip (0.51), while showing the model 3.4 times more
functions than whole-function selection.

### S16-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Token budgets force a trade-off between depth (full code of a few units) and breadth (an overview of
many). This study presents FOCUSMAP, a budget allocation method that combines full-text focus units
with a signature map of the remaining code, solved as a knapsack problem. Across RepoQA,
RepoBench-P, LongCodeU, and LCA bug localization at 2K tokens, FOCUSMAP outperforms the strongest
baseline on all four (RepoQA 0.58 vs. 0.51; RepoBench-P ES 58.8 vs. 55.2; LongCodeU 0.43 vs. 0.39;
recall 0.62 vs. 0.57).

---

## S17. Reranker kecil, hanya saat ragu

### S17-a (RepoQA saja)

Cross-encoder rerankers improve retrieval precision but are usually applied to every query, and
their cost is rarely counted. This study presents GATERANK, which invokes a small 0.6B-parameter
reranker only when the first-stage ranking is uncertain and charges its tokens to the same budget as
the context. On RepoQA Search-Needle-Function (600 tasks), GATERANK reaches a pass@1 of 0.59 at
2,048 tokens, equal to an always-on reranker (0.59) while calling it on only 34% of tasks, and above
LongCodeZip (0.51) and the full 16K context (0.58).

### S17-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Reranking is effective but costly when applied uniformly. This study presents GATERANK, an
uncertainty-gated reranking scheme for LLM context selection that calls a small cross-encoder only
for ambiguous rankings and accounts for its cost in the token budget. Across RepoQA, RepoBench-P,
LongCodeU, and LCA bug localization at 2K tokens, GATERANK outperforms the strongest baseline on all
four (RepoQA 0.59 vs. 0.51; RepoBench-P ES 57.5 vs. 55.2; LongCodeU 0.42 vs. 0.39; recall 0.66 vs.
0.57), matching an always-on reranker with 60% fewer reranker calls.

---

## S18. RepoCoder + pengisian anggaran per unit

Hanya berlaku di RepoBench-P (tugas completion). Versi multi dataset tidak ada.

### S18-a (RepoBench-P saja)

Iterative retrieval-generation methods such as RepoCoder improve repository-level completion but
retrieve fixed-size text windows that waste the token budget on partial, unrelated code. This study
presents BUDGETCODER, which keeps RepoCoder's iterative draft-and-retrieve loop but selects whole
functions and fills the budget with a knapsack over full units and signatures. On RepoBench-P,
BUDGETCODER achieves an Edit Similarity of 60.4 and an exact match of 35.8% at 2,048 tokens,
compared with 57.6 ES for the original RepoCoder and 61.0 ES for the full context.

---

## S19. Eskalasi: LLM hanya saat ragu

### S19-a (RepoQA saja)

LLM-assisted context selection is accurate but expensive, while cheap retrieval is sufficient for
most queries. This study presents ESCALATE, a cascaded strategy that answers with cheap structured
retrieval when its ranking is confident and escalates to LLM-based query rewriting or reranking only
when the ranking is uncertain. On RepoQA Search-Needle-Function (600 tasks), ESCALATE achieves a
pass@1 of 0.60 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full context,
while invoking the LLM on only 28% of tasks and spending 71% fewer extra tokens than always-on LLM
selection.

### S19-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Whether LLM-based context selection is worth its cost depends on the query. This study presents
ESCALATE, an uncertainty-gated method that uses cheap retrieval by default and calls the LLM only
for uncertain cases, with all calls counted in the token budget. Across RepoQA, RepoBench-P,
LongCodeU, and LCA bug localization at 2K tokens, ESCALATE outperforms the strongest baseline on all
four (RepoQA 0.60 vs. 0.51; RepoBench-P ES 56.8 vs. 55.2; LongCodeU 0.43 vs. 0.39; recall 0.65 vs.
0.57) and achieves the best accuracy–cost trade-off among all compared methods.

---

## S20. Gabungan (S9 + S11 + S12/S14 + S16 + S19)

### S20-a (RepoQA saja)

Managing long code contexts for LLMs requires retrieving the right functions, bridging the gap
between natural language and code, and spending a limited token budget wisely. This study presents
CTXBRIDGE, a context selection framework that (i) represents code as natural language views, (ii)
expands queries with repository-specific vocabulary links, (iii) fuses lexical and dense rankings,
(iv) allocates the budget between full functions and a signature map, and (v) escalates to an LLM
only when the ranking is uncertain. On RepoQA Search-Needle-Function (600 tasks), CTXBRIDGE achieves
a pass@1 of 0.63 at 2,048 tokens, exceeding the full 16K-token context (0.58) and LongCodeZip (0.51)
with 85% fewer tokens.

### S20-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

LLMs for software tasks need compact, relevant context, but existing compression and retrieval
methods are evaluated on single tasks and seldom under equal budgets. This study presents CTXBRIDGE,
a context selection framework combining natural language views of code, query bridging
(vocabulary links for natural language queries, definition resolution for code queries),
lexical–dense fusion, knapsack budget allocation, and uncertainty-gated LLM escalation. Across four
benchmarks covering function search, cross-file completion, relation understanding, and bug
localization, at a 2K-token budget, CTXBRIDGE outperforms the strongest baseline on all four (RepoQA
pass@1 0.63 vs. 0.51; RepoBench-P ES 60.1 vs. 55.2; LongCodeU 0.46 vs. 0.39; recall 0.69 vs. 0.57),
and ablations show that each component contributes on at least two benchmarks.
