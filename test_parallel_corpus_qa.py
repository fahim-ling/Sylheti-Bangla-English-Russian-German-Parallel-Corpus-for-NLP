import tempfile
import unittest
from pathlib import Path
from parallel_corpus_qa import validate_parallel_tsv


class TestParallelCorpusQA(unittest.TestCase):
    def _write_temp(self, content):
        tmp = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, encoding="utf-8")
        tmp.write(content)
        tmp.close()
        return Path(tmp.name)

    def test_valid_sentence_row(self):
        tsv = (
            "index\tsylheti_romanized\tsylheti_bangla\tsylheti_nagri\t"
            "bangla_standard\tenglish_standard\trussian\tgerman\t"
            "domain\tregister\tdialect_region\tvariant_type\n"
            "s00001_v01\tAmi okhon zaimugi.\tআমি অখন যাইমুগি।\tꠀꠝꠤ ꠅꠈꠘ ꠎꠣꠁꠝꠥꠉꠤ।\t"
            "আমি এখন চলে যাব।\tI will leave now.\tЯ сейчас уйду.\tIch gehe jetzt.\t"
            "Daily_Life\tInformal\tPan-Sylheti\tBase\n"
        )
        path = self._write_temp(tsv)
        rows, errors = validate_parallel_tsv(path, "sentences")
        path.unlink()
        self.assertEqual(rows, 1)
        self.assertEqual(errors, [])

    def test_catches_bad_nagri_and_duplicate(self):
        tsv = (
            "index\tsylheti_romanized\tsylheti_bangla\tsylheti_nagri\t"
            "bangla_standard\tenglish_standard\trussian\tgerman\t"
            "domain\tregister\tpos\tdialect_region\tvariant_type\n"
            "l00073_v01\tBoi\tবই\tꠛꠁ\tবই\tBook\tКнига\tBuch\t"
            "Education_Science\tFormal\tNoun\tPan-Sylheti\tBase\n"
            "l00073_v01\tBoi2\tবই\tBoi\tবই\tBook2\tКнига\tBuch\t"
            "Education_Science\tFormal\tNoun\tPan-Sylheti\tBase\n"
        )
        path = self._write_temp(tsv)
        rows, errors = validate_parallel_tsv(path, "lexicons")
        path.unlink()
        self.assertEqual(rows, 2)
        self.assertEqual(len(errors), 2)
        self.assertIn("l00073_v01", errors[0])

    def test_accepts_new_closed_sets_and_rejects_invalid_tag(self):
        # Verifies newly added domain, pos, and variant_type tags pass, while unknown values fail.
        tsv = (
            "index\tsylheti_romanized\tsylheti_bangla\tsylheti_nagri\t"
            "bangla_standard\tenglish_standard\trussian\tgerman\t"
            "domain\tregister\tpos\tdialect_region\tvariant_type\n"
            "l00090_v01\tSylhet\tসিলেট\tꠍꠤꠟꠐ\tসিলেট\tSylhet\tСилхет\tSylhet\t"
            "Travel_Transport\tColloquial\tProper_Noun\tPan-Sylheti\tBase\n"
            "l00091_v01\t-khan\tখান\tꠈꠣꠘ\tটি/খানা\tClassifier\tКлассификатор\tKlassifikator\t"
            "Social_Emotion\tInformal\tClassifier\tSunamganj\tPragmatic_Nuance\n"
            "l00092_v01\tTest\tটেস্ট\tꠐꠦꠡ꠆ꠐ\tটেস্ট\tTest\tТест\tTest\t"
            "Invalid_Domain\tInformal\tNoun\tPan-Sylheti\tIdiomatic_Figurative\n"
        )
        path = self._write_temp(tsv)
        rows, errors = validate_parallel_tsv(path, "lexicons")
        path.unlink()
        self.assertEqual(rows, 3)
        self.assertEqual(len(errors), 1)
        self.assertIn("Invalid_Domain", errors[0])
        self.assertIn("l00092_v01", errors[0])

    def test_catches_sentence_case_punctuation_and_nfc(self):
        # Decomposed 'é' (e + combining acute) fails NFC check; lowercase start & missing '.' fail sentence checks.
        decomposed_e = "e\u0301"
        tsv = (
            "index\tsylheti_romanized\tsylheti_bangla\tsylheti_nagri\t"
            "bangla_standard\tenglish_standard\trussian\tgerman\t"
            "domain\tregister\tdialect_region\tvariant_type\n"
            f"s00099_v01\tamra {decomposed_e}si.\tআমি ভালো।\tꠀꠝꠤ ꠜꠣꠟꠣ।\t"
            "আমি ভালো আছি।\tI am well\tЯ хорошо.\tMir geht es gut.\t"
            "Daily_Life\tColloquial\tPan-Sylheti\tBase\n"
        )
        path = self._write_temp(tsv)
        rows, errors = validate_parallel_tsv(path, "sentences")
        path.unlink()
        self.assertEqual(rows, 1)
        self.assertEqual(len(errors), 3)
        self.assertTrue(any("not Unicode NFC" in e for e in errors))
        self.assertTrue(any("capital letter" in e for e in errors))
        self.assertTrue(any("ending punctuation" in e for e in errors))


if __name__ == "__main__":
    unittest.main()