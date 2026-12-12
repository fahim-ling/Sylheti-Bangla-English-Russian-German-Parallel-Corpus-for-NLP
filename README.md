# Sylheti-Bangla-English-Russian-German Parallel Corpus for NLP

> [!NOTE]
> **`License: CC BY-NC 4.0`**<br>
> **`Domain : NLP & CL`**<br>
> **`Format : 5-Way Parallel TSV`**

Sylheti (`syl`) carries a distinct tonal system, a long poetic tradition, and its own Syloti Nagri script—yet it still has almost no presence in modern NLP benchmarks. As a native speaker and undergraduate linguistics student, I wanted to build more than a quick bilingual word list: this repository holds the showcase samples, schema rules, and validation scripts for a 5-way parallel corpus aligning Sylheti across three scripts with **Bangla, English, Russian, and German**.

> 🚨 **NOTICE: FULL DATASET IS HOSTED ON HUGGING FACE (GATED ACCESS)**  
> To prevent automated scraping and unauthorized commercial training, the complete production corpus is hosted under gated access on Hugging Face. This GitHub repository provides 50+ showcase rows per file so you can inspect the schema and test validation scripts first.
>
> **[🔗 Access the Full Dataset on Hugging Face](https://www.google.com/search?q=https%3A%2F%2Fhuggingface.co%2Fdatasets%2Ffahim-ling%2FSylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP)**

## 📌 Project Overview

Sylheti has very limited structured digital resources for modern NLP. This project builds a clean, UTF-8 parallel corpus mapping Romanized Sylheti, Bangla-script Sylheti, and traditional Syloti Nagri (`ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ`) alongside Standard Bangla, English, Russian, and German. It is designed to support machine translation, cross-lingual tokenizers, and regional dialect analysis.

## 🚨 Usage & Attribution Notice

Aligning idioms, syntax, and Syloti Nagri orthography across five languages requires careful manual verification.

**Please respect the licensing terms:**
- Attribute the author (**Fahim Ahmed / Ahmed, Fahim**) when using, adapting, or citing this corpus.
- Commercial redistribution or using this dataset to train proprietary commercial models is prohibited under the **CC BY-NC 4.0** license.

## 📂 Repository Contents & Dataset Structure

This GitHub repository holds **showcase samples (50+ entries per file)** and QA validation scripts in the root directory, while the full corpus is hosted on Hugging Face:

- **`parallel_sentences_showcase.tsv`**: 50 sample parallel sentences across 5 languages (**12 columns**).
- **`lexicons_showcase.tsv`**: 50+ sample vocabulary entries with POS and dialect metadata (**13 columns**).
- **`parallel_corpus_qa.py` & `test_parallel_corpus_qa.py`**: Python validation script and unit tests for TSV schema integrity and closed-set metadata checks.
- **`parallel_sentences.tsv`** *(Hugging Face)*: Full sentence-level alignment (12 columns).
- **`lexicons.tsv`** *(Hugging Face)*: Full vocabulary mapping and dialect variants (13 columns).

### 📐 Data Schema & Integrity

- **File Format:** Strict UTF-8 **TSV (Tab-Separated Values)** with lowercase `snake_case` column headers so commas inside multilingual sentences never break column boundaries.
- **Pure Semantic Key (PSK) Indexing:**
  - **Lexicons (`lXXXXX_vXX`):** `lXXXXX` identifies the lexical concept/synset, and `vXX` identifies the Sylheti variant or synonym.
  - **Parallel Sentences (`sXXXXX_vXX`):** `sXXXXX` identifies the sentence equivalence group, and `vXX` identifies alternative Sylheti expressions.
- **Controlled Linguistic Annotation Metadata:** Rows use closed-set annotation columns (left completely empty `\t\t` if unverified; `pos` is included in `lexicons.tsv` only):
  - **`domain` (12):** `General`, `Daily_Life`, `Time_Calendar`, `Food_Hospitality`, `Nature_Environment`, `Culture_Folklore`, `Religion_Spirituality`, `Health_Medicine`, `Commerce_Economy`, `Education_Science`, `Governance_Law`, or `Technology_Media`.
  - **`register` (6):** `Informal`, `Colloquial`, `Honorific`, `Formal`, `Code_Switched`, or `Literary_Nagri`.
  - **`pos` (12, `lexicons` only):** `Noun`, `Pronoun`, `Verb`, `Adjective`, `Adverb`, `Postposition`, `Conjunction`, `Determiner`, `Numeral`, `Particle`, `Interjection`, or `Ideophone`.
  - **`dialect_region` (7):** `Pan-Sylheti`, `Sylhet_Sadar`, `Sunamganj`, `Habiganj`, `Moulvibazar`, `Barak_Valley`, or `Diaspora_UK`.
  - **`variant_type` (6):** `Base`, `Regional_Lexical`, `Phonological`, `Morphological`, `Register_Honorific`, or `Loan_Interference`.
- **Blank Cells Over Guessed Data:** Missing or unverified fields simply stay empty (`\t\t`) rather than being filled with guessed translations.

### 📊 Data Preview (Lexicons & Sentence Structure)

**Lexicon Schema Preview (`lexicons_showcase.tsv` — 13 Columns):**

| index | sylheti_romanized | sylheti_bangla | sylheti_nagri | bangla_standard | english_standard | russian | german | domain | register | pos | dialect_region | variant_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **l00010_v01** | *tai* | তাই | ꠔꠣꠁ | সে (স্ত্রীলিঙ্গ) | She | Она | Sie | General | Informal | Pronoun | Pan-Sylheti | Base |

**Parallel Sentence Schema Preview (`parallel_sentences_showcase.tsv` — 12 Columns):**

| index | sylheti_romanized | sylheti_bangla | sylheti_nagri | bangla_standard | english_standard | russian | german | domain | register | dialect_region | variant_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **s00001_v01** | *Tumar nam kita?* | তুমার নাম কিতা? | ꠔꠥꠝꠣꠞ ꠘꠣꠝ ꠇꠤꠔꠣ? | তোমার নাম কী? | What is your name? | Как тебя зовут? | Wie heißt du? | General | Informal | Pan-Sylheti | Base |

## 🚀 Future Roadmap

- **Gradual Corpus Scaling:** Expand sentence and lexicon coverage steadily toward 10,000–20,000+ manually aligned entries.
- **Phonetic & Acoustic Metadata (`phonetic_metadata.tsv`):** Build a linked IPA table via PSK keys (`lXXXXX_vXX` / `sXXXXX_vXX`) to document Sylheti tonogenesis and VOT.
- **Speech & Nagri OCR:** Collect spoken audio for ASR/TTS experiments and explore OCR tooling for historical Syloti Nagri manuscripts.

## 🤝 Contributing

External Pull Requests and direct edits are closed to keep annotations consistent. If you would like research access or want to collaborate, please contact the maintainer directly.

## 🧑‍💻 About the Author

I am **Fahim Ahmed** (cited academically as **Ahmed, Fahim**), a native Sylheti speaker and undergraduate Linguistics student at **Kursk State University, Russia**. You can view my other NLP and linguistics projects on my [portfolio](https://fahim-ling.github.io/).

## 📜 License

This dataset is licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. You may share and adapt it for **non-commercial purposes** with attribution. Commercial rights are reserved by **Fahim Ahmed**.

## 📋 Citation

If you use this dataset or schema in your research or software, please cite it as follows:

```bibtex
@misc{ahmed2026sylheti,
  author       = {Ahmed, Fahim},
  title        = {Sylheti-Bangla-English-Russian-German Parallel Corpus for NLP},
  year         = {2026},
  version      = {1.0.0},
  publisher    = {Hugging Face},
  url          = {https://huggingface.co/datasets/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP}
}
```
