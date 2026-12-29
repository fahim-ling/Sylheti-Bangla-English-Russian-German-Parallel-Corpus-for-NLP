import csv
import sys
import unicodedata
from pathlib import Path

SENTENCES_COLS = [
    "index", "sylheti_romanized", "sylheti_bangla", "sylheti_nagri",
    "bangla_standard", "english_standard", "russian", "german",
    "domain", "register", "dialect_region", "variant_type",
]

LEXICONS_COLS = [
    "index", "sylheti_romanized", "sylheti_bangla", "sylheti_nagri",
    "bangla_standard", "english_standard", "russian", "german",
    "domain", "register", "pos", "dialect_region", "variant_type",
]

TEXT_COLS = [
    "sylheti_romanized", "sylheti_bangla", "sylheti_nagri",
    "bangla_standard", "english_standard", "russian", "german",
]

LATIN_CYRILLIC_COLS = [
    "sylheti_romanized", "english_standard", "russian", "german",
]

VALID_END_PUNCT = {".", "।", "?", "!"}

CORE_REQUIRED = [
    "index", "sylheti_romanized", "sylheti_bangla",
    "bangla_standard", "english_standard",
]

# Controlled closed-set values for corpus metadata columns.
# Blank cells ("") remain valid because unverified fields are left empty rather than guessed.
ALLOWED_DOMAINS = {
    "General", "Daily_Life", "Time_Calendar", "Food_Hospitality",
    "Nature_Environment", "Culture_Folklore", "Religion_Spirituality",
    "Health_Medicine", "Commerce_Economy", "Education_Science",
    "Governance_Law", "Technology_Media", "Social_Emotion",
    "Travel_Transport",
}

ALLOWED_REGISTERS = {
    "Informal", "Colloquial", "Honorific", "Formal",
    "Code_Switched", "Literary_Nagri",
}

ALLOWED_POS = {
    "Noun", "Pronoun", "Verb", "Adjective", "Adverb", "Postposition",
    "Conjunction", "Determiner", "Numeral", "Particle", "Interjection",
    "Ideophone", "Proper_Noun", "Classifier",
}

ALLOWED_DIALECT_REGIONS = {
    "Pan-Sylheti", "Sylhet_Sadar", "Sunamganj", "Habiganj",
    "Moulvibazar", "Barak_Valley", "Diaspora_UK",
}

ALLOWED_VARIANT_TYPES = {
    "Base", "Regional_Lexical", "Phonological", "Morphological",
    "Register_Honorific", "Loan_Interference", "Pragmatic_Nuance",
    "Idiomatic_Figurative",
}

CLOSED_SET_RULES = {
    "domain": ALLOWED_DOMAINS,
    "register": ALLOWED_REGISTERS,
    "pos": ALLOWED_POS,
    "dialect_region": ALLOWED_DIALECT_REGIONS,
    "variant_type": ALLOWED_VARIANT_TYPES,
}


def has_unicode_range(text, start, end):
    return any(start <= ord(ch) <= end for ch in text)


def detect_table_type(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        header = next(reader, [])
    if header == LEXICONS_COLS:
        return "lexicons"
    if header == SENTENCES_COLS:
        return "sentences"
    return None


def validate_parallel_tsv(file_path, table_type):
    expected_cols = SENTENCES_COLS if table_type == "sentences" else LEXICONS_COLS
    errors = []
    seen_ids = set()
    seen_pairs = set()
    total_rows = 0

    with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if reader.fieldnames != expected_cols:
            errors.append(f"Header mismatch. Expected {len(expected_cols)} columns.")
            return total_rows, errors

        for line_num, row in enumerate(reader, start=2):
            total_rows += 1
            if None in row or any(v is None for v in row.values()):
                errors.append(f"Line {line_num}: column count mismatch")
                continue

            row_id = row["index"].strip()
            loc = f"Line {line_num} ({row_id})" if row_id else f"Line {line_num}"

            for col in CORE_REQUIRED:
                if not row[col].strip():
                    errors.append(f"{loc}: missing '{col}'")

            if row_id in seen_ids:
                errors.append(f"{loc}: duplicate index '{row_id}'")
            seen_ids.add(row_id)

            pair_key = (row["sylheti_romanized"].strip().lower(), row["english_standard"].strip().lower())
            if all(pair_key):
                if pair_key in seen_pairs:
                    errors.append(f"{loc}: duplicate parallel pair")
                seen_pairs.add(pair_key)

            nagri = row["sylheti_nagri"].strip()
            if nagri and not has_unicode_range(nagri, 0xA800, 0xA82F):
                errors.append(f"{loc}: 'sylheti_nagri' missing U+A800-U+A82F characters")

            rus = row["russian"].strip()
            if rus and not has_unicode_range(rus, 0x0400, 0x04FF):
                errors.append(f"{loc}: 'russian' missing Cyrillic characters")

            # Checks Unicode NFC normalization across all text columns.
            for col in TEXT_COLS:
                val = row[col]
                if val and val != unicodedata.normalize("NFC", val):
                    errors.append(f"{loc}: '{col}' is not Unicode NFC normalized")

            # Checks sentence-initial capitalization and ending punctuation (sentences only).
            if table_type == "sentences":
                for col in TEXT_COLS:
                    val = row[col].strip()
                    if not val:
                        continue
                    if val[-1] not in VALID_END_PUNCT:
                        errors.append(f"{loc}: '{col}' missing ending punctuation")
                    if col in LATIN_CYRILLIC_COLS and val[0].isalpha() and val[0].islower():
                        errors.append(f"{loc}: '{col}' should start with a capital letter")

            # Checks non-empty controlled metadata values against the locked closed sets.
            for col, allowed_values in CLOSED_SET_RULES.items():
                if col in row:
                    val = row[col].strip()
                    if val and val not in allowed_values:
                        errors.append(f"{loc}: invalid '{col}' value '{val}'")

    return total_rows, errors


if __name__ == "__main__":
    if len(sys.argv) == 3:
        targets = [(sys.argv[1], Path(sys.argv[2]))]
    else:
        # Auto-detects matching .tsv files in data/ first, then in the repository root
        here = Path(__file__).resolve().parent
        search_dirs = [here / "data", here]
        candidates = []
        for directory in search_dirs:
            if directory.is_dir():
                candidates.extend(sorted(directory.glob("*.tsv")))
        targets = []
        for tsv_file in candidates:
            detected = detect_table_type(tsv_file)
            if detected:
                targets.append((detected, tsv_file))

    if not targets:
        print("No matching parallel corpus .tsv files found in data/ or repository root.")
        sys.exit(1)

    has_errors = False
    for table_name, path in targets:
        rows, issues = validate_parallel_tsv(path, table_name)
        print(f"Checked {rows} rows in {path.relative_to(Path(__file__).resolve().parent) if path.is_relative_to(Path(__file__).resolve().parent) else path.name} ({table_name})")
        if issues:
            has_errors = True
            for issue in issues:
                print(" -", issue)
        else:
            print(" -> Passed 5-way parallel corpus QA.")

    if has_errors:
        sys.exit(1)