"""seen_papers.json による既出論文の重複排除テスト."""

from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

import daily_ai_papers as dap


class TestSeenPapersDedup(unittest.TestCase):
    def test_save_load_and_exclude_by_doi_arxiv_title(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            seen_path = Path(tmp) / "seen_papers.json"
            p1 = dap.Paper(
                title="Accelerating Inverse Materials Design",
                abstract="...",
                url="https://doi.org/10.1038/s42256-026-01334-5",
                published_at="2026-12-10",
                doi="10.1038/s42256-026-01334-5",
            )
            p2 = dap.Paper(
                title="WorldRender Video Modeling",
                abstract="...",
                url="https://arxiv.org/abs/2612.11702",
                published_at="2026-12-10",
                arxiv_id="2612.11702",
            )
            dap.save_seen_papers(seen_path, dap.load_seen_papers(seen_path), [p1, p2])
            seen = dap.load_seen_papers(seen_path)

            # Same DOI, same arXiv (with v2), same title (different URL), and brand new paper
            cand_same_doi = dap.Paper(
                title="Different Title Variant",
                abstract="",
                url="https://nature.com/x",
                published_at="2026-12-11",
                doi="https://doi.org/10.1038/S42256-026-01334-5",
            )
            cand_same_arxiv = dap.Paper(
                title="WorldRender v2",
                abstract="",
                url="https://arxiv.org/abs/2612.11702v2",
                published_at="2026-12-11",
            )
            cand_same_title = dap.Paper(
                title="Accelerating Inverse Materials Design!",
                abstract="",
                url="https://example.com/other",
                published_at="2026-12-11",
            )
            cand_new = dap.Paper(
                title="Brand New Unseen AI Paper",
                abstract="",
                url="https://arxiv.org/abs/2612.99999",
                published_at="2026-12-11",
                arxiv_id="2612.99999",
            )

            unseen, skipped = dap.filter_unseen_papers(
                [cand_same_doi, cand_same_arxiv, cand_same_title, cand_new], seen
            )
            self.assertEqual(skipped, 3)
            self.assertEqual([p.title for p in unseen], ["Brand New Unseen AI Paper"])


if __name__ == "__main__":
    unittest.main()
