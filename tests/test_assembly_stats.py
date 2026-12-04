import gzip
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from assembly_stats import lengths, summarize

class StatsTests(unittest.TestCase):
    def test_metrics(self):
        self.assertEqual(summarize([4,12,8]), {"contigs":3,"total_bp":24,"longest_contig_bp":12,"N50_bp":12,"L50":1})
    def test_odd_total(self):
        self.assertEqual(summarize([4,3,2])["N50_bp"],3)
        self.assertEqual(summarize([4,3,2])["L50"],2)
    def test_empty(self):
        self.assertEqual(summarize([])["N50_bp"],0)
    def test_fasta_and_gzip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.fa"
            s=">a\nACGT\nAC\n>b\nTT\n"
            p.write_text(s)
            self.assertEqual(lengths(p),[6,2])
            q=Path(d)/"a.fa.gz"
            with gzip.open(q,"wt") as f:
                f.write(s)
            self.assertEqual(lengths(q),[6,2])
    def test_invalid_fasta(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.fa"
            p.write_text("ACGT\n")
            with self.assertRaises(ValueError):
                lengths(p)

if __name__ == "__main__":
    unittest.main()
