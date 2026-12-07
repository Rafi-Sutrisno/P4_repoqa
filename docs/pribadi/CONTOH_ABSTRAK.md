# Contoh abstrak per usulan (catatan pribadi)

Hanya untuk kamu baca. **Semua angka di bawah ini karangan**, dibuat supaya kamu bisa membayangkan
bentuk paper kalau memilih usulan tersebut. Jangan pakai angka ini di naskah. Setelah hasil lab
keluar, ganti dengan angka sungguhan dari `reports/`.

Abstrak ditulis dalam bahasa Inggris seperti di jurnal. Nama metode (huruf kapital) hanya usulan
nama dan boleh kamu ganti.

## Struktur yang diikuti

Mengikuti pola abstrak QMQL (IJAIN 2026). Panjangnya sekitar 170–210 kata, lebih panjang dari QMQL
(±140) karena ada dua kalimat pembuka umum. Kalau batas kata jurnal lebih ketat, pendekkan kalimat 2
atau buang angka baseline yang kurang penting di kalimat hasil.

| # | Bagian | Isi | Spesifik? |
|---|---|---|---|
| 1 | Masalah | LLM dipakai untuk memahami kode; repositori terlalu panjang untuk konteksnya | umum (diparafrase tiap usulan) |
| 2 | Akibat | konteks penuh mahal/menurunkan akurasi, jadi model hanya melihat sebagian kode | umum (diparafrase tiap usulan) |
| 3 | However | kelemahan metode yang ada, yang ditambal usulan ini | khusus tiap usulan |
| 4 | Usulan | "This study presents X (kepanjangan), a … approach that …" + komponennya | spesifik |
| 5 | Evaluasi | versi a: satu dataset + apa yang diuji; versi b: dataset beserta aspeknya | spesifik |
| 6 | Hasil | angka + "particularly for …" | spesifik |

**Aturan klaim:** versi a boleh membuka dengan masalah umum, tetapi kesimpulannya sempit (hanya aspek
yang diuji). Versi b boleh menyimpulkan lebih luas karena diuji di beberapa aspek.

## Aspek pemahaman kode tiap dataset

| Dataset | Aspek | Frasa di abstrak |
|---|---|---|
| RepoQA SNF | menemukan fungsi dari deskripsi | locating functions from descriptions |
| RepoBench-P | melanjutkan kode lintas file | completing code across files |
| LongCodeU | menalar relasi antarfungsi | reasoning about relations between functions |
| LCA bug localization | menghubungkan laporan bug ke file | localizing bugs from issue reports (hanya menilai recall file, tanpa jawaban LLM) |

## Angka karangan yang dipakai bersama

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

Large language models (LLMs) are increasingly used to understand source code, but real software
repositories are far longer than the context these models can use effectively. Providing the entire
repository is costly and often lowers accuracy, so the model must work with a reduced view of the
code. However, existing context reduction methods treat code as flat text and rely on auxiliary
language models to decide what to keep, which adds computation without guaranteeing that the
relevant code survives. This study presents FIELDRANK (Field-aware Ranking), a training-free approach
that uses the structure of code to decide what the model should see within a fixed token budget.
FIELDRANK represents each function by its name, signature, comments, and body, scores each part with
identifier-aware BM25, and combines the scores with weighted reciprocal rank fusion. An experimental
evaluation on the RepoQA Search-Needle-Function benchmark (600 tasks, six programming languages),
which asks the model to locate a function from its description, demonstrates the effectiveness of
the approach. FIELDRANK achieves a pass@1 of 0.57 with 2,048 tokens, matching the full 16K-token
context (0.58) with 87% fewer tokens and exceeding LongCodeZip (0.51), particularly for functions
whose names share words with the description.

### S1-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) are increasingly used to understand source code, but real software
repositories are far longer than the context these models can use effectively. Providing the entire
repository is costly and often lowers accuracy, so the model must work with a reduced view of the
code. However, existing context reduction methods treat code as flat text, either compressing it
with auxiliary language models or retrieving it with generic text search, and they are usually
evaluated on a single task. This study presents FIELDRANK (Field-aware Ranking), a training-free
approach that uses the structure of code to decide what the model should see within a fixed token
budget. FIELDRANK represents each function by its name, signature, comments, and body, scores each
part with identifier-aware BM25, and combines the scores with weighted reciprocal rank fusion. An
experimental evaluation on four benchmarks covering different aspects of code understanding, namely
locating functions (RepoQA), completing code across files (RepoBench-P), reasoning about function
relations (LongCodeU), and localizing bugs (LCA), demonstrates the generality of the approach. At a
2K-token budget, FIELDRANK matches or exceeds the strongest baseline on all four benchmarks (pass@1
0.57 vs. 0.51; ES 57.8 vs. 55.2; accuracy 0.41 vs. 0.39; recall 0.61 vs. 0.57), particularly for
queries that mention identifiers.

---

## S2. LLM memilih dari indeks

### S2-a (RepoQA saja)

Code assistants built on large language models (LLMs) are expected to answer questions about whole
projects, yet a typical repository does not fit into the model's useful context. The model therefore
sees only part of the code, and which part it sees largely determines the quality of its answer.
However, this part is usually chosen by external retrieval or compression methods, while the model
that will use the code has no say in the choice. This study presents INDEXPICK (Index-based
Picking), a two-step approach that lets the LLM choose its own context within a fixed token budget.
INDEXPICK first shows the model a compact index of function signatures and docstrings, asks it to
select the relevant functions, and then builds the context from them, counting the index tokens in
the budget. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages),
which asks the model to locate a function from its description, demonstrates the effectiveness of
the approach. INDEXPICK reaches a pass@1 of 0.54 at 2,048 tokens, exceeding LongCodeZip (0.51) and
approaching the full 16K-token context (0.58) with 85% fewer tokens, particularly for descriptions
that paraphrase the target function.

### S2-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Code assistants built on large language models (LLMs) are expected to answer questions about whole
projects, yet a typical repository does not fit into the model's useful context. The model therefore
sees only part of the code, and which part it sees largely determines the quality of its answer.
However, this part is usually chosen by external retrieval or compression methods, and whether
letting the model choose for itself pays off under equal budgets remains unclear. This study
presents INDEXPICK (Index-based Picking), an approach that lets the LLM choose its own context within
a fixed token budget. INDEXPICK shows the model a compact index of function signatures and comments,
asks it to pick the relevant units, and builds the context from them, counting every extra call in
the budget. An experimental evaluation on four aspects of code understanding, namely locating
functions (RepoQA), completing code across files (RepoBench-P), reasoning about function relations
(LongCodeU), and localizing bugs (LCA), reveals where model-driven selection helps. INDEXPICK improves
over the strongest baseline on RepoQA (pass@1 0.54 vs. 0.51) and LongCodeU (0.42 vs. 0.39), ties on
bug localization (recall 0.57), and trails BM25 on RepoBench-P (ES 54.0 vs. 55.2), indicating that it
helps most when queries are written in natural language.

---

## S3. Kaskade (S1 menyaring, LLM memilih)

### S3-a (RepoQA saja)

Understanding a software project with a large language model (LLM) requires showing the model the
code that matters, while the project as a whole is too large to read at once. Reading everything is
slow and expensive, and reading too little leaves the model guessing. However, cheap lexical
retrieval is fast but imprecise, while LLM-based selection is precise but too expensive to apply to
every function in a large codebase. This study presents CASCADESEL (Cascaded Selection), a
retrieve-then-select approach that combines the strengths of both within a fixed token budget.
CASCADESEL first uses field-aware BM25 to narrow the code down to 20 candidate functions, then asks
the LLM to choose the final functions from this short list. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function from
its description, demonstrates the effectiveness of the approach. CASCADESEL attains a pass@1 of 0.60
at 2,048 tokens, exceeding both the full 16K-token context (0.58) and LongCodeZip (0.51) while using
82% fewer tokens including the selection call, particularly when lexical retrieval ranks the target
second to fifth.

### S3-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Understanding a software project with a large language model (LLM) requires showing the model the
code that matters, while the project as a whole is too large to read at once. Reading everything is
slow and expensive, and reading too little leaves the model guessing. However, cheap retrieval often
ranks the relevant code just below the cut-off, applying an LLM to every code unit is too costly, and
the benefit of combining the two has not been measured across tasks under equal budgets. This study
presents CASCADESEL (Cascaded Selection), a two-stage approach that pairs cheap filtering with LLM
judgment within a fixed token budget. CASCADESEL uses field-aware BM25 to shortlist candidate
functions and an LLM to select the final context, with all selection tokens counted in the budget.
An experimental evaluation on four aspects of code understanding, namely locating functions
(RepoQA), completing code across files (RepoBench-P), reasoning about function relations
(LongCodeU), and localizing bugs (LCA), demonstrates the generality of the approach. CASCADESEL
outperforms the strongest baseline on every benchmark (pass@1 0.60 vs. 0.51; ES 56.9 vs. 55.2;
accuracy 0.43 vs. 0.39; recall 0.63 vs. 0.57), particularly when the first-stage ranking is close.

---

## S4. Jumlah fungsi adaptif

### S4-a (RepoQA saja)

As large language models (LLMs) take on code understanding tasks, the amount of code placed in their
prompt becomes a major driver of both cost and accuracy. Long repositories must be reduced before the
model reads them, and how much to keep is rarely obvious. However, existing selection methods keep a
fixed number of code units for every query, wasting tokens on easy queries and missing evidence on
hard ones. This study presents ADAPTK (Adaptive-k Selection), a budget-adaptive approach that decides
per query how much code the model should read. ADAPTK ranks functions with field-aware BM25 and sets
the number of included functions from the score margin between the top candidates, keeping fewer
when the ranking is confident and more when it is ambiguous. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function from
its description, demonstrates the efficiency of the approach. ADAPTK reaches a pass@1 of 0.56 with
an average of 1,240 tokens, compared with 0.57 for fixed-size selection at 2,048 tokens and 0.51 for
LongCodeZip, cutting token usage by a further 39%, particularly for descriptions that clearly match
one function.

### S4-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

As large language models (LLMs) take on code understanding tasks, the amount of code placed in their
prompt becomes a major driver of both cost and accuracy. Long repositories must be reduced before the
model reads them, and how much to keep is rarely obvious. However, existing selection methods use a
fixed context size, although simple queries need little context and ambiguous ones need more. This
study presents ADAPTK (Adaptive-k Selection), a budget-adaptive approach that decides per query how
much code the model should read. ADAPTK sets the number of included code units from the confidence
margin of the retrieval ranking, so that the context grows only when the ranking is uncertain. An
experimental evaluation on four aspects of code understanding, namely locating functions (RepoQA),
completing code across files (RepoBench-P), reasoning about function relations (LongCodeU), and
localizing bugs (LCA), shows that adaptive context length is a general efficiency gain. ADAPTK stays
within one point of, or above, the best fixed-budget baseline on all four benchmarks (pass@1 0.56 vs.
0.51; ES 55.0 vs. 55.2; accuracy 0.40 vs. 0.39; recall 0.58 vs. 0.57) while using on average 35%
fewer tokens, particularly on tasks with a clear best match.

---

## S5. HyDE kode

### S5-a (RepoQA saja)

Developers often describe code in plain language and expect a large language model (LLM) to connect
that description to the right part of a large codebase. Because whole repositories exceed the
model's effective context, only a selected portion of the code can be shown to it. However,
descriptions and code use different vocabularies, so lexical selection often misses the relevant
code when the description shares few words with it. This study presents HYCODE (Hypothetical Code
Retrieval), a query expansion approach that bridges this vocabulary gap before selecting context.
HYCODE asks the LLM to write a hypothetical implementation of the described code, uses this draft as
the search query, and counts the draft tokens in the same budget. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function
from its description, demonstrates the effectiveness of the approach. HYCODE achieves a pass@1 of
0.59 at 2,048 tokens, compared with 0.57 for description-only retrieval, 0.51 for LongCodeZip, and
0.58 for the full 16K context, particularly for descriptions with low lexical overlap with the
target code.

### S5-b (RepoQA, LongCodeU, LCA bug localization)

Developers often describe code in plain language and expect a large language model (LLM) to connect
that description to the right part of a large codebase. Because whole repositories exceed the
model's effective context, only a selected portion of the code can be shown to it. However, the
vocabulary gap between natural language and code limits this selection, especially when the query
never mentions the identifiers it refers to. This study presents HYCODE (Hypothetical Code
Retrieval), a generation-based query expansion approach for natural-language-driven code
understanding. HYCODE generates a hypothetical code snippet from the query and selects the context
with this snippet under a fixed token budget. An experimental evaluation on three aspects of code
understanding driven by natural language, namely locating functions (RepoQA), reasoning about
function relations (LongCodeU), and localizing bugs (LCA), demonstrates the effectiveness of the
approach; RepoBench-P is excluded because its queries are already code. At a 2K-token budget, HYCODE
improves over the strongest baseline on all three (pass@1 0.59 vs. 0.51; accuracy 0.42 vs. 0.39;
recall 0.64 vs. 0.57), particularly for low-overlap queries.

---

## S6. LLM membandingkan dua kandidat

### S6-a (RepoQA saja)

Many questions about a codebase hinge on a single piece of code, and a large language model (LLM)
can answer them only if that piece is in its context. With repositories far larger than the usable
context, the model is given a short list of candidates instead of the whole project. However,
retrieval rankings often place the correct candidate second when two candidates look similar, and
keeping both wastes the token budget. This study presents PAIRCHECK (Pairwise Checking), a selective
verification approach that resolves such close calls before the context is built. PAIRCHECK detects
uncertain rankings from the score gap between the top two candidates and, only in those cases, asks
the LLM to compare the pair in both orders. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function from
its description, demonstrates the effectiveness of the approach. PAIRCHECK triggers on 23% of tasks
and raises pass@1 from 0.57 to 0.59 at 2,048 tokens, above LongCodeZip (0.51) and the full 16K
context (0.58), with an average overhead of 140 tokens per task, particularly for repositories with
many similarly named functions.

### S6-b (RepoQA, LCA bug localization)

Many questions about a codebase hinge on a single piece of code, and a large language model (LLM)
can answer them only if that piece is in its context. With repositories far larger than the usable
context, the model is given a short list of candidates instead of the whole project. However, when
retrieval is uncertain between two candidates, keeping both wastes the budget and keeping one risks
losing the answer. This study presents PAIRCHECK (Pairwise Checking), a selective verification
approach for code understanding tasks with a single target. PAIRCHECK applies order-balanced
pairwise comparison by the LLM only when the top two candidates have close retrieval scores, and
keeps the winner in the context. An experimental evaluation on two aspects of code understanding
that require exactly one target, namely locating functions (RepoQA) and localizing bugs (LCA),
demonstrates the effectiveness of the approach. At a 2K-token budget, PAIRCHECK improves over the
strongest baseline on both (pass@1 0.59 vs. 0.51; recall 0.62 vs. 0.57) while invoking the LLM on
fewer than a quarter of queries, particularly for near-duplicate candidates.

---

## S7. Tetangga graf panggilan

### S7-a (RepoQA saja)

Source code is not a collection of independent fragments; its meaning emerges from how functions
call and depend on each other. Large language models (LLMs) asked to understand a repository can
read only a limited slice of it at a time. However, most context selection methods rank
code units in isolation and ignore the callers and callees that often carry the information needed
to recognize a function. This study presents CALLEXPAND (Call-graph Expansion), a structure-aware
approach that selects code together with its direct dependencies within a fixed token budget.
CALLEXPAND retrieves the top functions with field-aware BM25 and fills the remaining budget with
their neighbors in a statically extracted call graph. An experimental evaluation on RepoQA
Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function from
its description, demonstrates the effectiveness of the approach. CALLEXPAND achieves a pass@1 of 0.56
at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full 16K context, and recovers
31% of the failures in which the target was ranked just below the cut-off, particularly for small
helper functions.

### S7-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Source code is not a collection of independent fragments; its meaning emerges from how functions
call and depend on each other. Large language models (LLMs) asked to understand a repository can
read only a limited slice of it at a time. However, most context selection methods rank code units
in isolation, so the selected slice often lacks the dependencies that explain the code. This study
presents CALLEXPAND (Call-graph Expansion), a structure-aware approach that selects code together
with its direct dependencies within a fixed token budget. CALLEXPAND augments the functions retrieved
by field-aware BM25 with their call-graph neighbors, so that the context contains both the relevant
code and the code it relies on. An experimental evaluation on four aspects of code understanding,
namely locating functions (RepoQA), completing code across files (RepoBench-P), reasoning about
function relations (LongCodeU), and localizing bugs (LCA), demonstrates the generality of the
approach. CALLEXPAND improves over the best baseline on all four benchmarks (pass@1 0.56 vs. 0.51; ES
57.1 vs. 55.2; accuracy 0.44 vs. 0.39; recall 0.60 vs. 0.57), particularly on LongCodeU, whose
questions explicitly target inter-function relations.

---

## S8. Pointer (LLM menjawab ID)

Hanya berlaku di RepoQA, karena jawabannya harus berupa salinan fungsi utuh. Versi multi dataset
tidak ada.

### S8-a (RepoQA saja)

Large language models (LLMs) are frequently asked to find and return code from large projects, a
task that combines understanding where the code is with reproducing it exactly. Long contexts make
both parts harder, since the model must search through more text and copy longer passages. However,
when the model regenerates code token by token, many errors come from imperfect copying rather than
from failing to find the code, and long outputs add cost. This study presents POINTERQA
(Pointer-based Question Answering), a tool-assisted approach that separates finding from copying.
POINTERQA gives the model candidate functions labeled with opaque identifiers, asks it to answer
with the identifier only, and lets the system copy the selected function verbatim. An experimental
evaluation on RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to
locate and return a function from its description, demonstrates the effectiveness of the approach.
POINTERQA reaches a pass@1 of 0.63 at 2,048 tokens, above the full 16K-token context (0.58) and
LongCodeZip (0.51), while reducing generated tokens by 95%, particularly for long functions. We
report it as a separate tool-assisted setting, since the final answer is copied by the system.

---

## S9. Kata + makna (hybrid)

### S9-a (RepoQA saja)

Code understanding with large language models (LLMs) increasingly happens at the scale of entire
repositories, which rarely fit into the model's effective context. Some form of retrieval is
therefore needed to decide which code the model reads. However, lexical retrieval captures exact
identifiers but misses paraphrases, whereas dense code embeddings capture meaning but miss rare
names. This study presents HYFUSE (Hybrid Fusion), a hybrid context selection approach that combines
both signals within a fixed token budget. HYFUSE ranks functions with field-aware BM25 and with a
contrastive code embedding model, fuses the two rankings with reciprocal rank fusion, and fills the
budget function by function. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks,
six languages), which asks the model to locate a function from its description, demonstrates the
effectiveness of the approach. HYFUSE achieves a pass@1 of 0.60 at 2,048 tokens, compared with 0.57
for BM25 alone, 0.53 for embedding retrieval alone, 0.51 for LongCodeZip, and 0.58 for the full 16K
context, particularly for descriptions that paraphrase the target function.

### S9-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Code understanding with large language models (LLMs) increasingly happens at the scale of entire
repositories, which rarely fit into the model's effective context. Some form of retrieval is
therefore needed to decide which code the model reads. However, neither lexical nor dense retrieval
alone is reliable across tasks with different query types: lexical matching fails on paraphrases,
and dense matching fails on rare identifiers. This study presents HYFUSE (Hybrid Fusion), a hybrid
context selection approach that addresses both failure modes within a fixed token budget. HYFUSE
fuses field-aware BM25 and code embedding rankings at the function level with reciprocal rank
fusion, without any LLM call during selection. An experimental evaluation on four aspects of code
understanding, namely locating functions (RepoQA), completing code across files (RepoBench-P),
reasoning about function relations (LongCodeU), and localizing bugs (LCA), demonstrates the
generality of the approach. HYFUSE outperforms the strongest baseline on all four benchmarks (pass@1
0.60 vs. 0.51; ES 58.3 vs. 55.2; accuracy 0.43 vs. 0.39; recall 0.65 vs. 0.57), particularly on bug
localization, where issue reports mix exact names with free text.

---

## S10. Makna per bidang

### S10-a (RepoQA saja)

To reason about a large codebase, a large language model (LLM) must be given the few code units that
relate to the task at hand, since the full repository exceeds its practical context. Semantic search
over code embeddings has become a popular way to find these units. However, embedding a whole
function into a single vector mixes its name, interface, documentation, and implementation, which
blurs the signal that matches a natural language description. This study presents FIELDDENSE
(Field-wise Dense Retrieval), a multi-field embedding approach that keeps these signals apart when
selecting context. FIELDDENSE embeds each field of a function separately, compares the query with
each field, and combines the similarities with weights tuned on a development split. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages), which asks the
model to locate a function from its description, demonstrates the effectiveness of the approach.
FIELDDENSE reaches a pass@1 of 0.56 at 2,048 tokens, compared with 0.53 for whole-function embedding
retrieval, 0.51 for LongCodeZip, and 0.58 for the full 16K context, particularly for functions with
long bodies.

### S10-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

To reason about a large codebase, a large language model (LLM) must be given the few code units that
relate to the task at hand, since the full repository exceeds its practical context. Semantic search
over code embeddings has become a popular way to find these units. However, such search usually
encodes each code unit as a single vector, so short but informative parts such as names and
comments are diluted by long implementations. This study presents FIELDDENSE (Field-wise Dense
Retrieval), a multi-field dense retrieval approach that keeps these parts apart when selecting
context. FIELDDENSE encodes function names, signatures, comments, and bodies separately and fuses
their similarities into one ranking under a fixed token budget. An experimental evaluation on four
aspects of code understanding, namely locating functions (RepoQA), completing code across files
(RepoBench-P), reasoning about function relations (LongCodeU), and localizing bugs (LCA), shows where
field separation helps. FIELDDENSE improves over whole-function embedding retrieval on all four and
over the strongest baseline on three (pass@1 0.56 vs. 0.51; accuracy 0.41 vs. 0.39; recall 0.60 vs.
0.57), while trailing BM25 on RepoBench-P (ES 54.6 vs. 55.2), particularly where queries are written
in natural language.

---

## S11. Pandangan bahasa alami dari kode

### S11-a (RepoQA saja)

People talk about software in natural language, but the code they ask large language models (LLMs)
about is written in identifiers, keywords, and syntax. When the repository is too large to place in
the prompt, this difference makes it hard to pick the code that a question refers to. However,
existing selection methods match queries against raw code, where identifiers are concatenated and
meaning is spread across names, comments, and parameters. This study presents NLVIEW (Natural
Language View), a text normalization approach that makes code searchable as ordinary text before
selecting context. NLVIEW converts each function into a natural language view by splitting
identifiers into words, extracting comments and parameter names, and removing syntax, and then
matches the query against these views under a fixed token budget. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function
from its description, demonstrates the effectiveness of the approach. NLVIEW achieves a pass@1 of
0.59 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for the full 16K context,
particularly for low-overlap descriptions, where it gains 9 points over raw-code retrieval.

### S11-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

People talk about software in natural language, but the code they ask large language models (LLMs)
about is written in identifiers, keywords, and syntax. When the repository is too large to place in
the prompt, this difference makes it hard to pick the code that a query refers to. However, existing
selection methods match queries against raw code or opaque embeddings, leaving the mismatch between
everyday words and compound identifiers unresolved. This study presents NLVIEW (Natural Language
View), a text normalization approach that reduces this mismatch before selecting context. NLVIEW
represents each code unit as readable natural language built from split identifiers, comments, and
parameter names, and matches queries against these views under a fixed token budget. An
experimental evaluation on four aspects of code understanding, namely locating functions (RepoQA),
completing code across files (RepoBench-P), reasoning about function relations (LongCodeU), and
localizing bugs (LCA), demonstrates the generality of the approach. NLVIEW outperforms the strongest
baseline on all four benchmarks (pass@1 0.59 vs. 0.51; ES 56.0 vs. 55.2; accuracy 0.42 vs. 0.39;
recall 0.66 vs. 0.57), particularly on bug localization, where issue reports share few words with
source code.

---

## S12. Jembatan kosakata dari repo

### S12-a (RepoQA saja)

Every software project develops its own vocabulary, and the words in its code often differ from the
words people use to describe it. For large language models (LLMs) that must understand repositories
too large to read in full, this difference decides whether the relevant code is found at all.
However, lexical selection fails exactly when a description uses words that never appear in the
code, such as "remove" for a function named `prune`, and general synonym resources do not cover
project-specific terms. This study presents VOCABRIDGE (Vocabulary Bridge), an unsupervised query
expansion approach that closes this gap using the repository itself. VOCABRIDGE learns associations
between comment words and code identifiers with pointwise mutual information and expands the query
with the most strongly associated code terms before selecting context. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function
from its description, demonstrates the effectiveness of the approach. VOCABRIDGE achieves a pass@1
of 0.60 at 2,048 tokens, compared with 0.57 without expansion, 0.51 for LongCodeZip, and 0.58 for
the full 16K context, particularly for low-overlap queries, where it gains 11 points.

### S12-b (RepoQA, LongCodeU, LCA bug localization)

Every software project develops its own vocabulary, and the words in its code often differ from the
words people use to describe it. For large language models (LLMs) that must understand repositories
too large to read in full, this difference decides whether the relevant code is found at all.
However, context selection methods rely on the words of the query as given, and general synonym
resources do not cover project-specific terms. This study presents VOCABRIDGE (Vocabulary Bridge), a
repository-specific query expansion approach for natural-language-driven code understanding.
VOCABRIDGE builds a translation model from comment and identifier terms that co-occur in the same
repository and uses it to expand queries, without training data or LLM calls. An experimental
evaluation on three aspects of code understanding driven by natural language, namely locating
functions (RepoQA), reasoning about function relations (LongCodeU), and localizing bugs (LCA),
demonstrates the effectiveness of the approach; RepoBench-P is excluded because its queries are
code. At a 2K-token budget, VOCABRIDGE outperforms the strongest baseline on all three (pass@1 0.60
vs. 0.51; accuracy 0.42 vs. 0.39; recall 0.67 vs. 0.57), particularly for queries whose key terms
never appear in the code.

---

## S13. Umpan balik semu (PRF)

### S13-a (RepoQA saja)

Large language models (LLMs) can only reason about the code they are shown, and in large
repositories that code must be chosen from far more than fits in the prompt. The quality of this
choice depends heavily on how much information the initial query carries. However, short
descriptions provide limited evidence, and a single search pass often ranks the relevant code below
less relevant code. This study presents CODEPRF (Code Pseudo-Relevance Feedback), a query expansion
approach that enriches short queries before selecting context. CODEPRF takes the top-ranked
functions from a first pass, extracts their most informative terms with a relevance model, and
searches again with the expanded query under a fixed token budget. An experimental evaluation on
RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to locate a function
from its description, demonstrates the effectiveness of the approach. CODEPRF reaches a pass@1 of
0.58 at 2,048 tokens, matching the full 16K-token context (0.58) and exceeding LongCodeZip (0.51) at
the cost of one extra lexical search, particularly for descriptions of fewer than 20 words.

### S13-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) can only reason about the code they are shown, and in large
repositories that code must be chosen from far more than fits in the prompt. The quality of this
choice depends heavily on how much information the initial query carries. However, queries are often
short or underspecified, and pseudo-relevance feedback, a classic remedy for this problem in text
retrieval, has not been evaluated for selecting code context for LLMs. This study presents CODEPRF
(Code Pseudo-Relevance Feedback), an adaptation of the RM3 relevance model to function-level context
selection. CODEPRF expands each query with informative terms from the top-ranked functions of a
first pass and searches again under a fixed token budget. An experimental evaluation on four aspects
of code understanding, namely locating functions (RepoQA), completing code across files
(RepoBench-P), reasoning about function relations (LongCodeU), and localizing bugs (LCA),
demonstrates the generality of the approach. CODEPRF improves over the strongest baseline on all four
benchmarks (pass@1 0.58 vs. 0.51; ES 56.4 vs. 55.2; accuracy 0.40 vs. 0.39; recall 0.61 vs. 0.57)
with negligible extra computation, particularly for short queries.

---

## S14. Resolusi definisi dari kueri kode

Tidak berlaku di RepoQA (kuerinya bahasa alami). Versi satu dataset memakai RepoBench-P.

### S14-a (RepoBench-P saja)

Code rarely stands alone: a line that calls a function or creates an object depends on definitions
that may live in other files. Large language models (LLMs) working on such code within a limited
context need those definitions to understand what the code does. However, retrieval by textual
similarity tends to return code that looks like the query rather than the definitions the query
depends on. This study presents DEFRESOLVE (Definition Resolution), a program-analysis approach that
selects the definitions behind the code being written within a fixed token budget. DEFRESOLVE parses
the unfinished code, resolves the classes and functions it references to their definitions elsewhere
in the repository, and places those definitions in the context. An experimental evaluation on
RepoBench-P with Qwen2.5-Coder-7B-Instruct, which asks the model to complete code using other files
of the repository, demonstrates the effectiveness of the approach. DEFRESOLVE achieves an Edit
Similarity of 60.2 and an exact match of 35.1% at 2,048 tokens, compared with 55.2 ES for BM25
retrieval and 61.0 ES for the full context, using 80% fewer tokens, particularly for completions that
call methods of imported classes.

### S14-b (RepoBench-P, LongCodeU)

Code rarely stands alone: a line that calls a function or creates an object depends on definitions
that may live in other files. Large language models (LLMs) working on such code within a limited
context need those definitions to understand what the code does. However, retrieval by textual
similarity often misses these definitions, because the code that defines a symbol rarely looks like
the code that uses it. This study presents DEFRESOLVE (Definition Resolution), a symbol-resolution
approach for code understanding driven by code queries. DEFRESOLVE follows the references in the
query to their definitions in the repository and packs those definitions into the context under a
fixed token budget. An experimental evaluation on two aspects of code understanding whose queries
contain code or explicit relations, namely completing code across files (RepoBench-P) and reasoning
about function relations (LongCodeU), demonstrates the effectiveness of the approach. At a 2K-token
budget, DEFRESOLVE outperforms the strongest baseline on both (ES 60.2 vs. 55.2; accuracy 0.45 vs.
0.39), showing that program analysis complements text retrieval when queries are code, particularly
for references to classes defined in other files.

---

## S15. Graf + PageRank terpersonalisasi

### S15-a (RepoQA saja)

In a software repository, the importance of a piece of code depends on its connections to the rest
of the project as much as on its own content. Large language models (LLMs) can be shown only a
small part of a large repository at once. However, retrieval scores treat functions
independently, although related functions reinforce each other's relevance through calls and shared
data. This study presents GRAPHRANK (Graph-propagated Ranking), a graph-based approach that uses
these connections to select context within a fixed token budget. GRAPHRANK builds the call graph of
the code, propagates the initial retrieval scores over it with personalized PageRank, and selects
functions by the propagated scores. An experimental evaluation on RepoQA Search-Needle-Function
(600 tasks, six languages), which asks the model to locate a function from its description,
demonstrates the effectiveness of the approach. GRAPHRANK reaches a pass@1 of 0.55 at 2,048 tokens,
compared with 0.51 for LongCodeZip and 0.58 for the full 16K context, particularly for target
functions that are called by several highly ranked functions.

### S15-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

In a software repository, the importance of a piece of code depends on its connections to the rest
of the project as much as on its own content. Large language models (LLMs) can be shown only a small
part of a large repository at once. However, most context selection methods score code units in
isolation, ignoring that a function matters partly because of what it calls and what calls it. This
study presents GRAPHRANK (Graph-propagated Ranking), a graph-based approach that captures this
relational relevance when selecting context. GRAPHRANK combines lexical retrieval with personalized
PageRank over the call graph and fills a fixed token budget with the highest propagated scores. An
experimental evaluation on four aspects of code understanding, namely locating functions (RepoQA),
completing code across files (RepoBench-P), reasoning about function relations (LongCodeU), and
localizing bugs (LCA), shows where graph propagation helps. GRAPHRANK outperforms the strongest
baseline on three benchmarks (pass@1 0.55 vs. 0.51; accuracy 0.45 vs. 0.39; recall 0.60 vs. 0.57)
and ties on RepoBench-P (ES 55.3 vs. 55.2), particularly on LongCodeU, whose questions target
relations between functions.

---

## S16. Fokus utuh + peta tanda tangan + knapsack

### S16-a (RepoQA saja)

The context window of a large language model (LLM) is a scarce resource when the input is a large
codebase. Whatever is placed in that window is all the model knows about the project, so its use
must be planned carefully. However, selecting whole functions spends the budget on long bodies,
while dropping functions removes the model's view of the rest of the codebase. This study presents
FOCUSMAP (Focus and Map), a budget allocation approach that balances depth and breadth of the
context. FOCUSMAP keeps the most relevant functions in full, represents the remaining functions by
their signatures as a compact map, and chooses the combination with a knapsack optimization under a
fixed token budget. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six
languages), which asks the model to locate a function from its description, demonstrates the
effectiveness of the approach. FOCUSMAP achieves a pass@1 of 0.58 at 2,048 tokens, matching the full
16K-token context (0.58) and exceeding LongCodeZip (0.51), while showing the model 3.4 times more
functions than whole-function selection, particularly when the target is ranked outside the top
three.

### S16-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

The context window of a large language model (LLM) is a scarce resource when the input is a large
codebase. Whatever is placed in that window is all the model knows about the project, so its use
must be planned carefully. However, existing methods choose either depth, meaning the full code of a
few units, or breadth, meaning an overview of many units, but not both. This study presents
FOCUSMAP (Focus and Map), a budget allocation approach that combines depth and breadth within one
context. FOCUSMAP pairs full-text focus units with a signature map of the remaining code and solves
the allocation as a knapsack problem under a fixed token budget. An experimental evaluation on four
aspects of code understanding, namely locating functions (RepoQA), completing code across files
(RepoBench-P), reasoning about function relations (LongCodeU), and localizing bugs (LCA),
demonstrates the generality of the approach. FOCUSMAP outperforms the strongest baseline on all four
benchmarks (pass@1 0.58 vs. 0.51; ES 58.8 vs. 55.2; accuracy 0.43 vs. 0.39; recall 0.62 vs. 0.57),
particularly on RepoBench-P, where signatures of imported functions guide the completion.

---

## S17. Reranker kecil, hanya saat ragu

### S17-a (RepoQA saja)

Choosing which code to show a large language model (LLM) is central to applying it to large software
projects, because the full project rarely fits in its useful context. More accurate choices usually
require more computation, which competes with the budget for the context itself. However,
cross-encoder rerankers improve selection precision but are usually applied to every query, and
their cost is rarely counted when compared with other methods. This study presents GATERANK (Gated
Reranking), an uncertainty-gated approach that keeps the benefit of reranking at a fraction of its
cost. GATERANK invokes a small 0.6B-parameter reranker only when the first-stage ranking is
uncertain and charges the reranker tokens to the same budget as the context. An experimental
evaluation on RepoQA Search-Needle-Function (600 tasks, six languages), which asks the model to
locate a function from its description, demonstrates the effectiveness of the approach. GATERANK
reaches a pass@1 of 0.59 at 2,048 tokens, equal to an always-on reranker while calling it on only 34%
of tasks, and above LongCodeZip (0.51) and the full 16K context (0.58), particularly for tasks with
several similar candidates.

### S17-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Choosing which code to show a large language model (LLM) is central to applying it to large software
projects, because the full project rarely fits in its useful context. More accurate choices usually
require more computation, which competes with the budget for the context itself. However, reranking
is effective but costly when applied uniformly to every query, and its cost is often ignored when
methods are compared. This study presents GATERANK (Gated Reranking), an uncertainty-gated reranking
approach that spends computation only where the selection is in doubt. GATERANK calls a small
cross-encoder only for ambiguous first-stage rankings and accounts for its cost in the same token
budget as the context. An experimental evaluation on four aspects of code understanding, namely
locating functions (RepoQA), completing code across files (RepoBench-P), reasoning about function
relations (LongCodeU), and localizing bugs (LCA), demonstrates the generality of the approach.
GATERANK outperforms the strongest baseline on all four benchmarks (pass@1 0.59 vs. 0.51; ES 57.5 vs.
55.2; accuracy 0.42 vs. 0.39; recall 0.66 vs. 0.57) and matches an always-on reranker with 60% fewer
reranker calls, particularly on bug localization.

---

## S18. RepoCoder + pengisian anggaran per unit

Hanya berlaku di RepoBench-P (tugas completion). Versi multi dataset tidak ada.

### S18-a (RepoBench-P saja)

Writing code inside an existing project requires knowledge of APIs, classes, and conventions defined
elsewhere in the repository. Large language models (LLMs) that complete code at this scale cannot
read the entire repository and must rely on retrieved context. However, iterative
retrieval-generation methods such as RepoCoder retrieve fixed-size text windows, which waste the
token budget on partial and unrelated code. This study presents BUDGETCODER (Budget-aware
RepoCoder), an iterative retrieval approach that uses the budget at the level of whole code units.
BUDGETCODER keeps RepoCoder's draft-and-retrieve loop but retrieves whole functions instead of
windows and fills the budget with a knapsack over full functions and signatures. An experimental
evaluation on RepoBench-P with Qwen2.5-Coder-7B-Instruct, which asks the model to complete code
using other files of the repository, demonstrates the effectiveness of the approach. BUDGETCODER
achieves an Edit Similarity of 60.4 and an exact match of 35.8% at 2,048 tokens, compared with 57.6
ES for the original RepoCoder and 61.0 ES for the full context, particularly for completions that
span several lines.

---

## S19. Eskalasi: LLM hanya saat ragu

### S19-a (RepoQA saja)

Large language models (LLMs) can help decide which parts of a large codebase they should read, but
every additional model call adds latency and cost. For long repositories, the challenge is to obtain
accurate context without paying this price on every query. However, existing methods apply
LLM-assisted selection either to every query or to none, although cheap retrieval is already
sufficient for most queries. This study presents ESCALATE (Escalation on Uncertainty), a cascaded
approach that spends LLM calls only where they are needed. ESCALATE selects context with cheap
field-aware retrieval when its ranking is confident and escalates to LLM-based query rewriting or
reranking only when the ranking is uncertain, with all extra tokens counted in the budget. An
experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages), which asks the
model to locate a function from its description, demonstrates the effectiveness of the approach.
ESCALATE achieves a pass@1 of 0.60 at 2,048 tokens, compared with 0.51 for LongCodeZip and 0.58 for
the full 16K context, while invoking the LLM on only 28% of tasks and spending 71% fewer extra tokens
than always-on LLM selection, particularly for ambiguous descriptions.

### S19-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Large language models (LLMs) can help decide which parts of a large codebase they should read, but
every additional model call adds latency and cost. For long repositories, the challenge is to obtain
accurate context without paying this price on every query. However, whether LLM-assisted selection
is worth its cost depends on the query, and existing methods apply it either always or never. This
study presents ESCALATE (Escalation on Uncertainty), an uncertainty-gated approach that makes this
decision per query. ESCALATE selects context with cheap retrieval by default, estimates the
uncertainty of its ranking, and calls the LLM only for uncertain cases, with all calls counted in
the token budget. An experimental evaluation on four aspects of code understanding, namely locating
functions (RepoQA), completing code across files (RepoBench-P), reasoning about function relations
(LongCodeU), and localizing bugs (LCA), demonstrates the generality of the approach. ESCALATE
outperforms the strongest baseline on all four benchmarks (pass@1 0.60 vs. 0.51; ES 56.8 vs. 55.2;
accuracy 0.43 vs. 0.39; recall 0.65 vs. 0.57) and achieves the best accuracy–cost trade-off among all
compared methods, particularly for ambiguous queries.

---

## S20. Gabungan (S9 + S11 + S12/S14 + S16 + S19)

### S20-a (RepoQA saja)

Making large language models (LLMs) useful on real software projects means letting them understand
codebases much larger than their effective context. Achieving this requires deciding, for each
query, which code the model sees and how the limited budget is spent. However, effective selection
needs several abilities at once, namely finding the right code, bridging natural language and code,
and allocating the budget wisely, while existing methods address only one at a time. This study
presents CTXBRIDGE (Context Bridge), a context selection framework that addresses these needs
together within a fixed token budget. CTXBRIDGE represents code as natural language views, expands
queries with repository-specific vocabulary links, fuses lexical and dense rankings, allocates the
budget between full functions and a signature map, and escalates to an LLM only when the ranking is
uncertain. An experimental evaluation on RepoQA Search-Needle-Function (600 tasks, six languages),
which asks the model to locate a function from its description, demonstrates the effectiveness of
the approach. CTXBRIDGE achieves a pass@1 of 0.63 at 2,048 tokens, exceeding the full 16K-token
context (0.58) and LongCodeZip (0.51) with 85% fewer tokens, particularly for low-overlap
descriptions.

### S20-b (RepoQA, RepoBench-P, LongCodeU, LCA bug localization)

Making large language models (LLMs) useful on real software projects means letting them understand
codebases much larger than their effective context. Achieving this requires deciding, for each
query, which code the model sees and how the limited budget is spent. However, existing compression
and retrieval methods each address only one cause of failure, are evaluated on single tasks, and are
seldom compared under equal budgets. This study presents CTXBRIDGE (Context Bridge), a context
selection framework that addresses these causes together within a fixed token budget. CTXBRIDGE
combines natural language views of code, query bridging (vocabulary links for natural language
queries and definition resolution for code queries), lexical–dense fusion, knapsack budget
allocation, and uncertainty-gated LLM escalation. An experimental evaluation on four aspects of code
understanding, namely locating functions (RepoQA), completing code across files (RepoBench-P),
reasoning about function relations (LongCodeU), and localizing bugs (LCA), demonstrates the
generality of the approach. CTXBRIDGE outperforms the strongest baseline on all four benchmarks
(pass@1 0.63 vs. 0.51; ES 60.1 vs. 55.2; accuracy 0.46 vs. 0.39; recall 0.69 vs. 0.57), and
ablations show that each component contributes on at least two benchmarks.
