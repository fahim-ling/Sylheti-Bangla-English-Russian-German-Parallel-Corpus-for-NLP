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
            "s00001_v01\tAmi okhon zaimugi\tআমি অখন যাইমুগি\tꠀꠝꠤ ꠅꠈꠘ ꠎꠣꠁꠝꠥꠉꠤ\t"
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


if __name__ == "__main__":
    unittest.main()
