# Contoh abstrak per usulan (catatan pribadi)

Hanya untuk kamu baca. **Semua angka di bawah ini karangan**, dibuat supaya kamu bisa membayangkan
bentuk paper kalau memilih usulan tersebut. Jangan pakai angka ini di naskah. Setelah hasil lab
keluar, ganti dengan angka sungguhan dari `reports/`.

Abstrak ditulis dalam bahasa Inggris seperti di jurnal. Nama metode (huruf kapital) hanya usulan
nama dan boleh kamu ganti.

## Struktur yang diikuti (dari contoh abstrak QMQL, IJAIN 2026)

Setiap abstrak berisi 6 bagian, sekitar 130–150 kata:

| # | Bagian | Contoh kalimat di QMQL |
|---|---|---|
| 1 | Pentingnya masalah | "Translating natural language questions into MongoDB queries is critical for ..." |
| 2 | Tantangan ("However, ...") | "However, semantic ambiguity ... and MongoDB's dynamic schema make this work difficult." |
| 3 | Usulan + kepanjangan nama | "This study presents QMQL (Question to Mongo Query Language), a hybrid approach meant to address these challenges." |
| 4 | Komponen metode | "QMQL combines a Graph Attention Network ... with a Retrieval-Augmented Generation ..." |
| 5 | Evaluasi | "An experimental evaluation on an extended dataset ... demonstrates the effectiveness ..." |
| 6 | Hasil dengan angka + kapan paling unggul | "QMQL achieves ... EMA of 0.89 ... exceeding previous approaches, particularly for ..." |

## Angka karangan yang dipakai bersama

Supaya antarabstrak konsisten:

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

Large language models (LLMs) are increasingly used to understand source code, yet they struggle to
locate a specific function when given a long code context, and processing the entire context is
costly. However, recent prompt compression methods rely on additional language models to rank or
prune code, which adds computation without guaranteeing that the relevant function is kept. This
study presents FIELDRANK (Field-aware Ranking), a training-free context selection approach meant to
address these challenges. FIELDRANK splits each function into four fields (name, signature,
comments, and body), scores each field with BM25 after identifier-aware tokenization, and combines
the field rankings with weighted reciprocal rank fusion to fill a fixed token budget. An
experimental evaluation on the RepoQA Search-Needle-Function benchmark (600 tasks, six programming
languages) with Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach.
FIELDRANK achieves a pass@1 of 0.57 with 2,048 tokens, matching the full 16K-token context (0.58)
with 87% fewer tokens and exceeding LongCodeZip (0.51) and LLMLingua-2 (0.38), particularly for
functions whose names share words with the description.

### S1-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Selecting the right parts of a long codebase is central to making large language models (LLMs)
understand code within a limited context window. However, existing approaches either compress code
with auxiliary language models or retrieve chunks with generic text retrieval, and they are rarely
compared under equal token budgets across different code tasks. This study presents FIELDRANK
(Field-aware Ranking), a training-free context selection approach meant to address these
challenges. FIELDRANK treats each function as a structured document with name, signature, comment,
and body fields, scores the fields with identifier-aware BM25, and fuses the field rankings with
weighted reciprocal rank fusion under a fixed token budget. An experimental evaluation on four
benchmarks, namely RepoQA function search, RepoBench-P cross-file completion, LongCodeU relation
understanding, and LCA bug localization, demonstrates the generality of the approach. At a
2K-token budget, FIELDRANK matches or exceeds the strongest baseline on all four benchmarks (RepoQA
pass@1 0.57 vs. 0.51; RepoBench-P ES 57.8 vs. 55.2; LongCodeU 0.41 vs. 0.39; bug localization recall
0.61 vs. 0.57), particularly for queries that mention identifiers.

---

## S2. LLM memilih dari indeks

### S2-a (RepoQA saja)

Large language models (LLMs) can answer questions about code only when the relevant code is in
their context, which becomes costly for long repositories. However, lexical retrieval misses
descriptions that paraphrase the code, while compressing the whole context with language models
remains expensive and does not let the answering model decide what it needs. This study presents
INDEXPICK (Index-based Picking), a two-step selection approach meant to address these challenges.
INDEXPICK first shows the LLM a compact index of function signatures and docstrings, asks it to
select the most relevant functions, and then builds the final context from the selected functions,
counting the index tokens against the same budget. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages) with Qwen2.5-Coder-7B-Instruct demonstrates the
effectiveness of the proposed approach. INDEXPICK reaches a pass@1 of 0.54 at 2,048 tokens,
exceeding LongCodeZip (0.51) and approaching the full 16K-token context (0.58) with 85% fewer
tokens, particularly for descriptions that paraphrase the target function.

### S2-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) increasingly act as their own context selectors when working with long
codebases. However, whether letting the model choose its context beats cheap retrieval under equal
token budgets remains unclear, especially across tasks with different query types. This study
presents INDEXPICK (Index-based Picking), an LLM-driven selection approach meant to address this
question. INDEXPICK shows the model a compact index of function signatures and comments, asks it to
pick the relevant units, and builds the final context from those units, counting every extra call
against the token budget. An experimental evaluation on four benchmarks, namely RepoQA,
RepoBench-P, LongCodeU, and LCA bug localization, at a 2K-token budget reveals where model-driven
selection helps. INDEXPICK improves over the strongest baseline on RepoQA (pass@1 0.54 vs. 0.51) and
LongCodeU (accuracy 0.42 vs. 0.39), ties on bug localization (recall 0.57), and trails BM25 on
RepoBench-P (ES 54.0 vs. 55.2), indicating that LLM-driven selection helps most when queries are
written in natural language.

---

## S3. Kaskade (S1 menyaring, LLM memilih)

### S3-a (RepoQA saja)

Large language models (LLMs) need relevant code in their context to answer questions about long
repositories, but processing the whole repository is costly. However, cheap lexical retrieval is
fast but imprecise, while LLM-based selection is precise but expensive when applied to every
function in a long context. This study presents CASCADESEL (Cascaded Selection), a
retrieve-then-select approach meant to combine the strengths of both. CASCADESEL first uses
field-aware BM25 to narrow the code down to 20 candidate functions, then asks the LLM to choose the
final functions from this short list, and fills a fixed token budget with the chosen functions. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. CASCADESEL
attains a pass@1 of 0.60 at 2,048 tokens, exceeding both the full 16K-token context (0.58) and
LongCodeZip (0.51) while using 82% fewer tokens including the selection call, particularly when the
target function is ranked second to fifth by lexical retrieval.

### S3-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Managing long code contexts is essential for applying large language models (LLMs) to real
software repositories. However, cheap retrieval often ranks the relevant code just below the cut-off,
while applying an LLM to every code unit is too expensive, and the benefit of combining the two has
not been measured across code tasks under equal budgets. This study presents CASCADESEL (Cascaded
Selection), a two-stage approach meant to address these challenges. CASCADESEL uses field-aware BM25
to shortlist candidate functions and an LLM to select the final context from the shortlist, with all
selection tokens counted in the budget. An experimental evaluation on four benchmarks, namely
RepoQA, RepoBench-P, LongCodeU, and LCA bug localization, at a 2K-token budget demonstrates its
generality. CASCADESEL outperforms the strongest baseline on every benchmark (RepoQA pass@1 0.60 vs.
0.51; RepoBench-P ES 56.9 vs. 55.2; LongCodeU 0.43 vs. 0.39; bug localization recall 0.63 vs. 0.57),
particularly when the first-stage ranking is close.

---

## S4. Jumlah fungsi adaptif

### S4-a (RepoQA saja)

Context selection lets large language models (LLMs) work with long code at a fraction of the cost
of reading the whole context. However, existing selection methods usually keep a fixed number of
code units, wasting tokens on easy queries and missing evidence on hard ones. This study presents
ADAPTK (Adaptive-k Selection), a budget-adaptive approach meant to address this limitation. ADAPTK
ranks functions with field-aware BM25 and decides how many to include from the score margin
between the top-ranked candidates, keeping fewer functions when the ranking is confident and more
when it is ambiguous. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six
languages) with Qwen2.5-Coder-7B-Instruct demonstrates the efficiency of the proposed approach.
ADAPTK reaches a pass@1 of 0.56 with an average of 1,240 tokens, compared with 0.57 for fixed-size
selection at 2,048 tokens and 0.51 for LongCodeZip, cutting token usage by a further 39% with
almost no loss in accuracy, particularly for descriptions that clearly match one function.

### S4-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Token budgets determine both the cost and the accuracy of large language models (LLMs) working with
long code. However, a fixed context size is rarely optimal across queries and tasks: simple queries
need little context, while ambiguous ones need more. This study presents ADAPTK (Adaptive-k
Selection), a budget-adaptive approach meant to address this mismatch. ADAPTK sets the number of
included code units from the confidence margin of the retrieval ranking, so that the context grows
only when the ranking is uncertain. An experimental evaluation on four benchmarks, namely RepoQA,
RepoBench-P, LongCodeU, and LCA bug localization, demonstrates that adaptive context length is a
general efficiency gain. ADAPTK stays within one point of, or above, the best fixed-budget baseline
on all four benchmarks (RepoQA pass@1 0.56 vs. 0.51; RepoBench-P ES 55.0 vs. 55.2; LongCodeU 0.40
vs. 0.39; recall 0.58 vs. 0.57) while using on average 35% fewer tokens, particularly on tasks with
a clear best match.

---

## S5. HyDE kode

### S5-a (RepoQA saja)

Finding a function in a long code context from a natural language description is a core skill for
large language models (LLMs) applied to software. However, descriptions and source code use
different vocabularies, so lexical retrieval often misses the relevant function when the
description shares few words with it. This study presents HYCODE (Hypothetical Code Retrieval), a
query expansion approach meant to bridge this vocabulary gap. HYCODE asks the LLM to write a
hypothetical implementation of the described function, uses this draft as the retrieval query over
the long code context, and counts the draft tokens in the same budget. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages) with Qwen2.5-Coder-7B-Instruct
demonstrates the effectiveness of the proposed approach. HYCODE achieves a pass@1 of 0.59 at 2,048
tokens, compared with 0.57 for description-only retrieval, 0.51 for LongCodeZip, and 0.58 for the
full 16K context, particularly for descriptions with low lexical overlap with the target code.

### S5-b (RepoQA, LongCodeU, LCA bug localization)

Natural language queries about code, such as descriptions, questions, and bug reports, are a common
way to use large language models (LLMs) on software. However, the vocabulary gap between natural
language and code limits retrieval-based context selection, especially when the query never
mentions the identifiers it refers to. This study presents HYCODE (Hypothetical Code Retrieval), a
generation-based query expansion approach meant to bridge this gap. HYCODE generates a hypothetical
code snippet from the natural language query and retrieves the context with this snippet under a
fixed token budget. An experimental evaluation on three benchmarks with natural language queries,
namely RepoQA, LongCodeU, and LCA bug localization (RepoBench-P is excluded because its queries are
already code), demonstrates the effectiveness of the approach. At a 2K-token budget, HYCODE improves
over the strongest baseline on all three (RepoQA pass@1 0.59 vs. 0.51; LongCodeU 0.42 vs. 0.39; bug
localization recall 0.64 vs. 0.57), particularly for low-overlap queries.

---

## S6. LLM membandingkan dua kandidat

### S6-a (RepoQA saja)

Retrieval-based context selection allows large language models (LLMs) to work with long code at a
fraction of the cost. However, retrieval rankings often place the correct function in second place
when two candidates look similar, and keeping both wastes the token budget. This study presents
PAIRCHECK (Pairwise Checking), a selective verification approach meant to resolve such close calls.
PAIRCHECK detects uncertain rankings from the score gap between the top two candidates and, only in
those cases, asks the LLM to compare the pair in both orders before building the final context. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. PAIRCHECK
triggers on 23% of tasks and raises pass@1 from 0.57 to 0.59 at 2,048 tokens, above LongCodeZip
(0.51) and the full 16K context (0.58), with an average overhead of only 140 tokens per task,
particularly for repositories with many similarly named functions.

### S6-b (RepoQA, LCA bug localization)

Many code tasks require large language models (LLMs) to find exactly one relevant unit, such as a
function or a buggy file, in a long codebase. However, when retrieval is uncertain between two
candidates, keeping both wastes the budget and keeping one risks losing the answer. This study
presents PAIRCHECK (Pairwise Checking), a selective verification approach meant to address this
dilemma. PAIRCHECK applies order-balanced pairwise comparison by the LLM only when the top two
candidates have close retrieval scores, and keeps the winner in the context. An experimental
evaluation on the two benchmarks that require a single target unit, namely RepoQA function search
and LCA bug localization, demonstrates the effectiveness of the approach. At a 2K-token budget,
PAIRCHECK improves over the strongest baseline on both (RepoQA pass@1 0.59 vs. 0.51; bug
localization recall 0.62 vs. 0.57) while invoking the LLM on fewer than a quarter of queries,
particularly for near-duplicate candidates.

---

## S7. Tetangga graf panggilan

### S7-a (RepoQA saja)

Large language models (LLMs) need relevant code in their context to reason about long repositories.
However, functions rarely make sense in isolation, and flat retrieval ignores the callers and
callees that often carry the context needed to recognize them. This study presents CALLEXPAND
(Call-graph Expansion), a structure-aware selection approach meant to address this limitation.
CALLEXPAND retrieves the top functions with field-aware BM25 and then fills the remaining token
budget with their direct neighbors in the call graph, extracted statically from the code. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. CALLEXPAND
achieves a pass@1 of 0.56 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full
16K context, and recovers 31% of the failures of plain retrieval in which the target function was
ranked just below the cut-off, particularly for small helper functions.

### S7-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Understanding code requires understanding relations between functions, which is a key challenge
for large language models (LLMs) working with long repositories. However, most context selection
methods rank code units independently and ignore these relations. This study presents CALLEXPAND
(Call-graph Expansion), a structure-aware selection approach meant to address this limitation.
CALLEXPAND augments the functions retrieved by field-aware BM25 with their call-graph neighbors under
a fixed token budget, so that the context contains both the relevant code and its direct
dependencies. An experimental evaluation on four benchmarks, namely RepoQA, RepoBench-P, LongCodeU,
and LCA bug localization, at a 2K-token budget demonstrates its generality. CALLEXPAND improves over
the best baseline on all four (RepoQA 0.56 vs. 0.51; RepoBench-P ES 57.1 vs. 55.2; LongCodeU 0.44
vs. 0.39; recall 0.60 vs. 0.57), particularly on LongCodeU, whose questions explicitly target
inter-function relations.

---

## S8. Pointer (LLM menjawab ID)

Hanya berlaku di RepoQA, karena jawabannya harus berupa salinan fungsi utuh. Versi multi dataset
tidak ada.

### S8-a (RepoQA saja)

Large language models (LLMs) are often asked to locate and reproduce code from long contexts.
However, when the model must regenerate a function token by token, many errors come from imperfect
copying rather than from failing to find the function, and long outputs add cost. This study
presents POINTERQA (Pointer-based Question Answering), a tool-assisted approach meant to separate
finding from copying. POINTERQA gives the model candidate functions labeled with opaque
identifiers, asks it to answer with the identifier only, and lets the system copy the selected
function verbatim. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six
languages) with Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach.
POINTERQA reaches a pass@1 of 0.63 at 2,048 tokens, above the full 16K-token context (0.58) and
LongCodeZip (0.51), while reducing generated tokens by 95%, particularly for long functions. We
report it as a separate tool-assisted setting, since the final answer is copied by the system
rather than generated by the model.

---

## S9. Kata + makna (hybrid)

### S9-a (RepoQA saja)

Retrieving the right function from a long code context is a key step for large language models
(LLMs) working with repositories under limited budgets. However, lexical retrieval captures exact
identifiers but misses paraphrases, whereas dense code embeddings capture meaning but miss rare
names. This study presents HYFUSE (Hybrid Fusion), a hybrid context selection approach meant to
combine both signals. HYFUSE ranks functions with field-aware BM25 and with a contrastive code
embedding model, fuses the two rankings with reciprocal rank fusion, and fills a fixed token budget
function by function. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six
languages) with Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach.
HYFUSE achieves a pass@1 of 0.60 at 2,048 tokens, compared with 0.57 for BM25 alone, 0.53 for
embedding retrieval alone, 0.51 for LongCodeZip, and 0.58 for the full 16K context, particularly for
descriptions that paraphrase the target function.

### S9-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) applied to software must work with codebases far longer than their
useful context. However, neither lexical nor dense retrieval alone is reliable across code tasks with
different query types: lexical matching fails on paraphrases, and dense matching fails on rare
identifiers. This study presents HYFUSE (Hybrid Fusion), a hybrid context selection approach meant
to address both failure modes. HYFUSE fuses field-aware BM25 and code embedding rankings at the
function level with reciprocal rank fusion and packs the result into a fixed token budget, without
any LLM call during selection. An experimental evaluation on four benchmarks, namely RepoQA,
RepoBench-P, LongCodeU, and LCA bug localization, at a 2K-token budget demonstrates its generality.
HYFUSE outperforms the strongest baseline on all four (RepoQA pass@1 0.60 vs. 0.51; RepoBench-P ES
58.3 vs. 55.2; LongCodeU 0.43 vs. 0.39; recall 0.65 vs. 0.57), particularly on bug localization,
where issue reports mix exact names with free text.

---

## S10. Makna per bidang

### S10-a (RepoQA saja)

Dense retrieval is a common way to select relevant code for large language models (LLMs) working
with long contexts. However, embedding a whole function into a single vector mixes its name,
interface, documentation, and implementation, which blurs the signal that matches a natural
language description. This study presents FIELDDENSE (Field-wise Dense Retrieval), a multi-field
embedding approach meant to address this limitation. FIELDDENSE embeds each field of a function
separately, computes the similarity of the query to each field, and combines the field similarities
with weights tuned on a development split before filling a fixed token budget. An experimental
evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. FIELDDENSE reaches
a pass@1 of 0.56 at 2,048 tokens, compared with 0.53 for whole-function embedding retrieval, 0.51
for LongCodeZip, and 0.58 for the full 16K context, particularly for functions with long bodies.

### S10-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Selecting relevant code with dense retrieval is a standard component of systems that apply large
language models (LLMs) to long codebases. However, such systems usually encode each code unit as a
single vector, so short but informative parts such as names and comments are diluted by long
implementations. This study presents FIELDDENSE (Field-wise Dense Retrieval), a multi-field dense
retrieval approach meant to address this dilution. FIELDDENSE encodes function names, signatures,
comments, and bodies separately and fuses their similarities into one ranking under a fixed token
budget. An experimental evaluation on four benchmarks, namely RepoQA, RepoBench-P, LongCodeU, and
LCA bug localization, at a 2K-token budget shows where field separation helps. FIELDDENSE improves
over whole-function embedding retrieval on all four benchmarks and over the strongest baseline on
three (RepoQA 0.56 vs. 0.51; LongCodeU 0.41 vs. 0.39; recall 0.60 vs. 0.57), while trailing BM25 on
RepoBench-P (ES 54.6 vs. 55.2), particularly where queries are written in natural language.

---

## S11. Pandangan bahasa alami dari kode

### S11-a (RepoQA saja)

Large language models (LLMs) are often asked to find code from natural language descriptions in long
repositories. However, raw source code is a poor match for natural language queries, because
identifiers are concatenated, syntax adds noise, and meaning is spread across names, comments, and
parameters. This study presents NLVIEW (Natural Language View), a text normalization approach meant
to make code searchable as ordinary text. NLVIEW converts each function into a natural language
view by splitting identifiers into words, extracting comments and parameter names, and removing
syntax, and then retrieves functions by matching the query against these views under a fixed token
budget. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. NLVIEW achieves a
pass@1 of 0.59 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full 16K
context, particularly for low lexical-overlap descriptions, where it improves pass@1 by 9 points
over raw-code retrieval.

### S11-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Selecting relevant context is essential for large language models (LLMs) to understand long code.
However, the mismatch between natural language and code is a core obstacle: queries use everyday
words, while code uses compound identifiers and syntax. This study presents NLVIEW (Natural Language
View), a text normalization approach meant to reduce this mismatch. NLVIEW represents each code
unit as readable natural language, built from split identifiers, comments, and parameter names, and
retrieves units by matching queries against these views under a fixed token budget. An experimental
evaluation on four benchmarks, namely RepoQA, RepoBench-P, LongCodeU, and LCA bug localization, at a
2K-token budget demonstrates its generality. NLVIEW outperforms the strongest baseline on all four
benchmarks (RepoQA pass@1 0.59 vs. 0.51; RepoBench-P ES 56.0 vs. 55.2; LongCodeU 0.42 vs. 0.39;
recall 0.66 vs. 0.57), particularly on bug localization, where issue reports share few words with
source code.

---

## S12. Jembatan kosakata dari repo

### S12-a (RepoQA saja)

Large language models (LLMs) rely on retrieval to find relevant code when the full repository does
not fit their budget. However, descriptions of code often use words that never appear in the code
itself, such as "remove" for a function named `prune`, so lexical retrieval fails on exactly these
cases. This study presents VOCABRIDGE (Vocabulary Bridge), an unsupervised query expansion approach
meant to close this gap. VOCABRIDGE learns word associations between comments and code identifiers
within the same repository using pointwise mutual information, and expands the query with the most
strongly associated code terms before retrieval. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages) with Qwen2.5-Coder-7B-Instruct demonstrates the
effectiveness of the proposed approach. VOCABRIDGE achieves a pass@1 of 0.60 at 2,048 tokens,
compared with 0.57 without expansion, 0.51 for LongCodeZip, and 0.58 for the full 16K context,
particularly for low-overlap queries, where it gains 11 points.

### S12-b (RepoQA, LongCodeU, LCA bug localization)

Natural language queries are a common way to use large language models (LLMs) on long codebases.
However, vocabulary mismatch between natural language and source code limits retrieval-based context
selection, and general-purpose synonym resources do not cover project-specific terms. This study
presents VOCABRIDGE (Vocabulary Bridge), a repository-specific query expansion approach meant to
address this mismatch. VOCABRIDGE builds a translation model from comment and identifier terms that
co-occur in the same repository and uses it to expand natural language queries, without training
data or LLM calls. An experimental evaluation on three benchmarks with natural language queries,
namely RepoQA, LongCodeU, and LCA bug localization (RepoBench-P is excluded because its queries are
code), demonstrates the effectiveness of the approach. At a 2K-token budget, VOCABRIDGE outperforms
the strongest baseline on all three (RepoQA 0.60 vs. 0.51; LongCodeU 0.42 vs. 0.39; recall 0.67 vs.
0.57), particularly for queries whose key terms never appear in the code.

---

## S13. Umpan balik semu (PRF)

### S13-a (RepoQA saja)

Large language models (LLMs) depend on retrieval to select relevant code from long contexts under a
token budget. However, short descriptions provide limited evidence for retrieval, and a single
search pass often ranks the target function below less relevant ones. This study presents CODEPRF
(Code Pseudo-Relevance Feedback), a query expansion approach meant to enrich such short queries.
CODEPRF takes the top-ranked functions from a first retrieval pass, extracts their most informative
terms with a relevance model, and reruns retrieval with the expanded query before filling a fixed
token budget. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages)
with Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. CODEPRF
reaches a pass@1 of 0.58 at 2,048 tokens, matching the full 16K-token context (0.58) and exceeding
LongCodeZip (0.51), at the cost of one additional lexical search, particularly for descriptions of
fewer than 20 words.

### S13-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Retrieval quality determines how well large language models (LLMs) can use long codebases within a
limited context. However, queries are often short or underspecified, and pseudo-relevance feedback,
a classic remedy for this problem, has not been evaluated for LLM context selection in code. This
study presents CODEPRF (Code Pseudo-Relevance Feedback), an adaptation of the RM3 relevance model
meant to address this gap. CODEPRF expands each query with informative terms from the top-ranked
functions of a first pass and retrieves again at the function level under a fixed token budget. An
experimental evaluation on four benchmarks, namely RepoQA, RepoBench-P, LongCodeU, and LCA bug
localization, at a 2K-token budget demonstrates its generality. CODEPRF improves over the strongest
baseline on all four (RepoQA 0.58 vs. 0.51; RepoBench-P ES 56.4 vs. 55.2; LongCodeU 0.40 vs. 0.39;
recall 0.61 vs. 0.57) with negligible extra computation, particularly for short queries.

---

## S14. Resolusi definisi dari kueri kode

Tidak berlaku di RepoQA (kuerinya bahasa alami). Versi satu dataset memakai RepoBench-P.

### S14-a (RepoBench-P saja)

Repository-level code completion requires large language models (LLMs) to use code defined in
other files. However, completion fails when the model does not see the definitions of the symbols
used in the unfinished code, and retrieval by textual similarity often returns similar-looking code
instead of the definitions themselves. This study presents DEFRESOLVE (Definition Resolution), a
program-analysis approach meant to address this limitation. DEFRESOLVE parses the code prefix,
resolves the classes and functions it references to their definitions elsewhere in the repository,
and places those definitions in the context within a fixed token budget. An experimental evaluation
on RepoBench-P with Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed
approach. DEFRESOLVE achieves an Edit Similarity of 60.2 and an exact match of 35.1% at 2,048
tokens, compared with 55.2 ES for BM25 retrieval and 61.0 ES for the full context, using 80% fewer
tokens, particularly for completions that call methods of imported classes.

### S14-b (RepoBench-P, LongCodeU)

Large language models (LLMs) need the definitions behind the symbols they read or write to
understand code across files. However, retrieval by textual similarity often misses these
definitions, because the code that defines a symbol rarely looks like the code that uses it. This
study presents DEFRESOLVE (Definition Resolution), a symbol-resolution approach meant to address
this limitation. DEFRESOLVE follows the references in a code query to their definitions in the
repository and packs those definitions into the context under a fixed token budget. An experimental
evaluation on the two benchmarks whose queries contain code or explicit relations, namely
RepoBench-P and LongCodeU, demonstrates the effectiveness of the approach. At a 2K-token budget,
DEFRESOLVE outperforms the strongest baseline on both (RepoBench-P ES 60.2 vs. 55.2; LongCodeU 0.45
vs. 0.39), showing that program analysis complements text retrieval when queries are code,
particularly for references to classes defined in other files.

---

## S15. Graf + PageRank terpersonalisasi

### S15-a (RepoQA saja)

Large language models (LLMs) need the right functions in their context to answer questions about
long repositories. However, retrieval scores treat functions independently, although related
functions reinforce each other's relevance through calls and shared data. This study presents
GRAPHRANK (Graph-propagated Ranking), a graph-based selection approach meant to use these
relations. GRAPHRANK builds the call graph of the code, propagates the initial retrieval scores over
it with personalized PageRank, and selects functions by the propagated scores under a fixed token
budget. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. GRAPHRANK reaches
a pass@1 of 0.55 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full 16K
context, particularly for target functions that are called by several highly ranked functions.

### S15-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Applying large language models (LLMs) to long codebases requires selecting the code that matters for
each query. However, code relevance is relational, since a function matters partly because of what
it calls and what calls it, while most selection methods score code units in isolation. This study
presents GRAPHRANK (Graph-propagated Ranking), a graph-based selection approach meant to capture
this relational relevance. GRAPHRANK combines lexical retrieval with personalized PageRank over the
call graph and fills a fixed token budget with the highest propagated scores. An experimental
evaluation on four benchmarks, namely RepoQA, RepoBench-P, LongCodeU, and LCA bug localization, at a
2K-token budget shows where graph propagation helps. GRAPHRANK outperforms the strongest baseline on
three benchmarks (RepoQA 0.55 vs. 0.51; LongCodeU 0.45 vs. 0.39; recall 0.60 vs. 0.57) and ties on
RepoBench-P (ES 55.3 vs. 55.2), particularly on LongCodeU, whose questions target relations between
functions.

---

## S16. Fokus utuh + peta tanda tangan + knapsack

### S16-a (RepoQA saja)

Token budgets force large language models (LLMs) to see only part of a long code context. However,
selecting whole functions wastes the budget on long bodies, while dropping functions removes the
model's view of the rest of the codebase. This study presents FOCUSMAP (Focus and Map), a budget
allocation approach meant to balance depth and breadth. FOCUSMAP keeps the most relevant functions
in full, represents the remaining functions by their signatures as a compact map, and chooses the
combination with a knapsack optimization under a fixed token budget. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages) with Qwen2.5-Coder-7B-Instruct demonstrates
the effectiveness of the proposed approach. FOCUSMAP achieves a pass@1 of 0.58 at 2,048 tokens,
matching the full 16K-token context (0.58) and exceeding LongCodeZip (0.51), while showing the model
3.4 times more functions than whole-function selection, particularly when the target is ranked
outside the top three.

### S16-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) working with long codebases must fit the relevant code into a limited
context. However, token budgets force a trade-off between depth, meaning the full code of a few
units, and breadth, meaning an overview of many units, and existing methods choose only one of the
two. This study presents FOCUSMAP (Focus and Map), a budget allocation approach meant to combine
both. FOCUSMAP combines full-text focus units with a signature map of the remaining code and solves
the allocation as a knapsack problem under a fixed token budget. An experimental evaluation on four
benchmarks, namely RepoQA, RepoBench-P, LongCodeU, and LCA bug localization, at a 2K-token budget
demonstrates its generality. FOCUSMAP outperforms the strongest baseline on all four (RepoQA 0.58
vs. 0.51; RepoBench-P ES 58.8 vs. 55.2; LongCodeU 0.43 vs. 0.39; recall 0.62 vs. 0.57),
particularly on RepoBench-P, where signatures of imported functions guide the completion.

---

## S17. Reranker kecil, hanya saat ragu

### S17-a (RepoQA saja)

Retrieval-based context selection lets large language models (LLMs) work with long code at low
cost. However, cross-encoder rerankers improve retrieval precision but are usually applied to every
query, and their cost is rarely counted when compared with other methods. This study presents
GATERANK (Gated Reranking), an uncertainty-gated reranking approach meant to keep the benefit at a
fraction of the cost. GATERANK invokes a small 0.6B-parameter reranker only when the first-stage
ranking is uncertain and charges the reranker tokens to the same budget as the context. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. GATERANK reaches a
pass@1 of 0.59 at 2,048 tokens, equal to an always-on reranker (0.59) while calling it on only 34%
of tasks, and above LongCodeZip (0.51) and the full 16K context (0.58), particularly for tasks with
several similar candidate functions.

### S17-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) applied to long codebases depend on precise context selection.
However, reranking is effective but costly when applied uniformly to every query, and its cost is
often ignored when methods are compared. This study presents GATERANK (Gated Reranking), an
uncertainty-gated reranking approach meant to address this cost. GATERANK calls a small
cross-encoder only for ambiguous first-stage rankings and accounts for its cost in the same token
budget as the context. An experimental evaluation on four benchmarks, namely RepoQA, RepoBench-P,
LongCodeU, and LCA bug localization, at a 2K-token budget demonstrates its generality. GATERANK
outperforms the strongest baseline on all four (RepoQA 0.59 vs. 0.51; RepoBench-P ES 57.5 vs. 55.2;
LongCodeU 0.42 vs. 0.39; recall 0.66 vs. 0.57) and matches an always-on reranker with 60% fewer
reranker calls, particularly on bug localization, where first-stage rankings are least certain.

---

## S18. RepoCoder + pengisian anggaran per unit

Hanya berlaku di RepoBench-P (tugas completion). Versi multi dataset tidak ada.

### S18-a (RepoBench-P saja)

Repository-level code completion requires large language models (LLMs) to use relevant code from
across a repository. However, iterative retrieval-generation methods such as RepoCoder retrieve
fixed-size text windows, which waste the token budget on partial and unrelated code. This study
presents BUDGETCODER (Budget-aware RepoCoder), an iterative retrieval approach meant to use the
budget more effectively. BUDGETCODER keeps RepoCoder's draft-and-retrieve loop but retrieves whole
functions instead of windows and fills the budget with a knapsack over full functions and
signatures. An experimental evaluation on RepoBench-P with Qwen2.5-Coder-7B-Instruct demonstrates
the effectiveness of the proposed approach. BUDGETCODER achieves an Edit Similarity of 60.4 and an
exact match of 35.8% at 2,048 tokens, compared with 57.6 ES for the original RepoCoder and 61.0 ES
for the full context, particularly for completions that span several lines.

---

## S19. Eskalasi: LLM hanya saat ragu

### S19-a (RepoQA saja)

Selecting the right code is essential for large language models (LLMs) working with long
repositories under limited budgets. However, LLM-assisted context selection is accurate but
expensive, while cheap retrieval is already sufficient for most queries. This study presents
ESCALATE (Escalation on Uncertainty), a cascaded selection approach meant to spend LLM calls only
where they are needed. ESCALATE answers with cheap field-aware retrieval when its ranking is
confident and escalates to LLM-based query rewriting or reranking only when the ranking is
uncertain, with all extra tokens counted in the budget. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages) with Qwen2.5-Coder-7B-Instruct demonstrates the
effectiveness of the proposed approach. ESCALATE achieves a pass@1 of 0.60 at 2,048 tokens,
compared with 0.51 for LongCodeZip and 0.58 for the full 16K context, while invoking the LLM on only
28% of tasks and spending 71% fewer extra tokens than always-on LLM selection, particularly for
ambiguous descriptions.

### S19-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) can help select their own context, but every extra call adds cost.
However, whether LLM-based context selection is worth its cost depends on the query, and existing
methods apply it either always or never. This study presents ESCALATE (Escalation on Uncertainty),
an uncertainty-gated approach meant to make this decision per query. ESCALATE uses cheap retrieval
by default, estimates the uncertainty of its ranking, and calls the LLM only for uncertain cases,
with all calls counted in the token budget. An experimental evaluation on four benchmarks, namely
RepoQA, RepoBench-P, LongCodeU, and LCA bug localization, at a 2K-token budget demonstrates its
generality. ESCALATE outperforms the strongest baseline on all four (RepoQA 0.60 vs. 0.51;
RepoBench-P ES 56.8 vs. 55.2; LongCodeU 0.43 vs. 0.39; recall 0.65 vs. 0.57) and achieves the best
accuracy–cost trade-off among all compared methods, particularly on tasks with ambiguous queries.

---

## S20. Gabungan (S9 + S11 + S12/S14 + S16 + S19)

### S20-a (RepoQA saja)

Managing long code contexts is a key challenge for large language models (LLMs) applied to software
repositories. However, effective context selection requires several abilities at once: retrieving
the right functions, bridging the gap between natural language and code, and spending a limited
token budget wisely, which existing methods address only one at a time. This study presents
CTXBRIDGE (Context Bridge), a context selection framework meant to address these challenges
together. CTXBRIDGE represents code as natural language views, expands queries with
repository-specific vocabulary links, fuses lexical and dense rankings, allocates the budget between
full functions and a signature map, and escalates to an LLM only when the ranking is uncertain. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages) with
Qwen2.5-Coder-7B-Instruct demonstrates the effectiveness of the proposed approach. CTXBRIDGE
achieves a pass@1 of 0.63 at 2,048 tokens, exceeding the full 16K-token context (0.58) and
LongCodeZip (0.51) with 85% fewer tokens, particularly for low-overlap descriptions.

### S20-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) for software tasks need compact and relevant context from codebases
that far exceed their useful window. However, existing compression and retrieval methods are
evaluated on single tasks, seldom under equal budgets, and each addresses only one cause of failure.
This study presents CTXBRIDGE (Context Bridge), a context selection framework meant to address these
causes together. CTXBRIDGE combines natural language views of code, query bridging (vocabulary links
for natural language queries and definition resolution for code queries), lexical–dense fusion,
knapsack budget allocation, and uncertainty-gated LLM escalation. An experimental evaluation on four
benchmarks covering function search, cross-file completion, relation understanding, and bug
localization demonstrates its generality. At a 2K-token budget, CTXBRIDGE outperforms the strongest
baseline on all four (RepoQA pass@1 0.63 vs. 0.51; RepoBench-P ES 60.1 vs. 55.2; LongCodeU 0.46
vs. 0.39; recall 0.69 vs. 0.57), and ablations show that each component contributes on at least two
benchmarks.
