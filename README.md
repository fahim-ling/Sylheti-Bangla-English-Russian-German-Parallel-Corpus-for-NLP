# Sylheti-Bangla-English-Russian-German Parallel Corpus for NLP

> [!NOTE]
> `License : CC BY-NC 4.0`  
> `Domain  : NLP & CL`  
> `Format  : 5-Way Parallel TSV`

Sylheti has very few structured digital resources for modern NLP. In this project, I am building a clean UTF-8 parallel corpus that aligns Romanized Sylheti, Bangla-script Sylheti, and **Syloti Nagri (`ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ`)** with Standard Bangla, English, Russian, and German. The goal is to give researchers and developers reliable data for machine translation, cross-lingual tokenizers, and regional language analysis.

> [!IMPORTANT]
> **Full Dataset Access (Gated on Hugging Face)**  
> To prevent automated scraping and unauthorized commercial training, the full production files are hosted under gated access on Hugging Face. This GitHub repository includes 50+ sample rows per file so you can inspect the schema and run the validation scripts first.
>
> **[Access the Full Dataset on Hugging Face](https://huggingface.co/datasets/fahim-ling/Sylheti-Bangla-English-Russian-German-Parallel-Corpus-for-NLP)**

---

## Usage & Attribution

Matching idioms, grammar, and Syloti Nagri spelling across five languages takes careful work by hand. If you use, adapt, or cite this corpus:

- Credit the author (**Fahim Ahmed / Ahmed, Fahim**).
- Keep all usage strictly non-commercial—commercial redistribution or training proprietary commercial models is not permitted under **CC BY-NC 4.0**.

---

## Repository Contents

This GitHub repository contains **sample data (50+ rows per file)** and QA validation scripts in the root directory, while the full corpus lives on Hugging Face:

- **`parallel_sentences_showcase.tsv`** — 50 sample parallel sentences across 5 languages (**12 columns**).
- **`lexicons_showcase.tsv`** — 50+ sample vocabulary entries with POS and regional metadata (**13 columns**).
- **`parallel_corpus_qa.py` & `test_parallel_corpus_qa.py`** — Python validation script and unit tests for TSV structure and controlled metadata checks.
- **`parallel_sentences.tsv`** *(Hugging Face)* — Full sentence-level alignments (12 columns).
- **`lexicons.tsv`** *(Hugging Face)* — Full vocabulary mappings and regional variants (13 columns).

---

## Data Schema & Conventions

- **File Format:** Strict UTF-8 **TSV (Tab-Separated Values)** with lowercase `snake_case` headers so commas inside sentences never break columns.
- **Pure Semantic Key (PSK) Indexing:**
  - **Lexicons (`lXXXXX_vXX`):** `lXXXXX` marks the lexical concept/synset, and `vXX` marks a Sylheti variant or synonym.
  - **Parallel Sentences (`sXXXXX_vXX`):** `sXXXXX` marks the sentence equivalence group, and `vXX` marks alternative Sylheti phrasings or context-based meanings.
- **Controlled Metadata Columns:** Rows use fixed annotation tags (left completely empty `\t\t` if unverified; `pos` appears in `lexicons.tsv` only):
  - **`domain` (14):** `General`, `Daily_Life`, `Time_Calendar`, `Food_Hospitality`, `Nature_Environment`, `Culture_Folklore`, `Religion_Spirituality`, `Health_Medicine`, `Commerce_Economy`, `Education_Science`, `Governance_Law`, `Technology_Media`, `Social_Emotion`, or `Travel_Transport`.
  - **`register` (6):** `Informal`, `Colloquial`, `Honorific`, `Formal`, `Code_Switched`, or `Literary_Nagri`.
    - `Colloquial` is for normal everyday spoken Sylheti. `Informal` is for casual, close-friend, or `তুই`/`তুমি` speech.
    - Keep `register` strictly for formality or writing style (do not put humor or sarcasm here). If a line mixes languages or uses Puthi-style writing, pick `Code_Switched` or `Literary_Nagri`.
  - **`pos` (14, lexicons only):** `Noun`, `Pronoun`, `Verb`, `Adjective`, `Adverb`, `Postposition`, `Conjunction`, `Determiner`, `Numeral`, `Particle`, `Interjection`, `Ideophone`, `Proper_Noun`, or `Classifier`.
  - **`dialect_region` (7):** `Pan-Sylheti`, `Sylhet_Sadar`, `Sunamganj`, `Habiganj`, `Moulvibazar`, `Barak_Valley`, or `Diaspora_UK`.
  - **`variant_type` (8):** `Base`, `Regional_Lexical`, `Phonological`, `Morphological`, `Register_Honorific`, `Loan_Interference`, `Pragmatic_Nuance`, or `Idiomatic_Figurative`.
    - `Pragmatic_Nuance` is for when the same Sylheti line means something different depending on tone (like a sharp warning vs. a playful joke).
    - `Idiomatic_Figurative` is for idioms, proverbs, or metaphors where a word-for-word translation misses the real meaning.
- **Blank Cells Over Guessed Data:** If a field is missing or unverified, it stays blank (`\t\t`) rather than being filled with guessed translations.

---

## Data Preview

**Lexicon Schema (`lexicons_showcase.tsv` — 13 Columns):**

| index | sylheti_romanized | sylheti_bangla | sylheti_nagri | bangla_standard | english_standard | russian | german | domain | register | pos | dialect_region | variant_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **l00010_v01** | *tai* | তাই | ꠔꠣꠁ | সে (স্ত্রীলিঙ্গ) | She | Она | Sie | General | Informal | Pronoun | Pan-Sylheti | Base |

**Parallel Sentence Schema (`parallel_sentences_showcase.tsv` — 12 Columns):**

| index | sylheti_romanized | sylheti_bangla | sylheti_nagri | bangla_standard | english_standard | russian | german | domain | register | dialect_region | variant_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **s00001_v01** | *Tumar nam kita?* | তুমার নাম কিতা? | ꠔꠥꠝꠣꠞ ꠘꠣꠝ ꠇꠤꠔꠣ? | তোমার নাম কী? | What is your name? | Как тебя зовут? | Wie heißt du? | General | Informal | Pan-Sylheti | Base |

---

## What Comes Next

- **Expanding the Corpus:** Growing sentence and lexicon coverage steadily toward 10,000–20,000+ manually aligned entries.
- **Pragmatic & Cultural Notes (`pragmatic_notes.tsv`):** Adding an optional linked table (`sXXXXX_vXX`) for different readings of the same line (like humor vs. warning), literal meanings, and everyday context.
- **Phonetic & Acoustic Metadata (`phonetic_metadata.tsv`):** Adding a linked IPA table via PSK keys (`lXXXXX_vXX` / `sXXXXX_vXX`) to document Sylheti tonogenesis and VOT.
- **Speech & Nagri OCR:** Collecting spoken audio for ASR/TTS work and exploring OCR support for historical Syloti Nagri manuscripts.

---

## Contributing

External pull requests and direct edits are closed so the annotations stay consistent. If you need research access or would like to collaborate, please reach out directly.

---

## About the Author

I am **Fahim Ahmed** (cited academically as **Ahmed, Fahim**), a native Sylheti speaker and undergraduate Linguistics student at **Kursk State University, Russia**. I also run [SYLHEX](https://sylhex.pages.dev/) and share my other work on my [portfolio](https://fahim-ling.github.io/).

**Links:** [Website](https://sylhex.pages.dev/) · [Portfolio](https://fahim-ling.github.io) · [GitHub](https://github.com/fahim-ling) · [Hugging Face](https://huggingface.co/fahim-ling) · [LinkedIn](https://www.linkedin.com/in/fahim-ling) · [ORCID](https://orcid.org/0009-0001-5383-1081) · [Email](mailto:contact.fahim.ling@gmail.com)

---

## License

This dataset is licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. You may share and adapt it for **non-commercial purposes** with attribution. Commercial rights are reserved by **Fahim Ahmed**.

---

## Citation

If you use this dataset or schema in your research or software, please cite it as:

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
