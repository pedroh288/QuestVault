import re
import unittest
from pathlib import Path

import main


class TesteVersao(unittest.TestCase):
    def test_versao_do_programa_e_a_ultima_do_changelog(self):
        changelog = Path(main.RAIZ, "CHANGELOG.md").read_text(encoding="utf-8")
        versoes = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.MULTILINE)
        self.assertEqual(main.__version__, versoes[0])
