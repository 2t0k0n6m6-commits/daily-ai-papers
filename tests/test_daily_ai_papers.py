"""Unit tests for daily_ai_papers.py."""

import datetime as dt
import unittest

import daily_ai_papers as dap


class TestDailyAIPapers(unittest.TestCase):
    def test_reconstruct_openalex_abstract(self):
        inv = {"Large": [0], "language": [1], "models": [2], "improve": [3], "reasoning.": [4]}
        self.assertEqual(dap.reconstruct_openalex_abstract(inv), "Large language models improve reasoning.")

    def test_normalize_arxiv_id(self):
        self.assertEqual(dap.normalize_arxiv_id("http://arxiv.org/abs/2501.12345v2"), "2501.12345")
        self.assertEqual(dap.normalize_arxiv_id("2502.00001"), "2502.00001")

    def test_merge_papers_deduplicates_by_arxiv_id(self):
        p1 = dap.Paper(
            title="Test Agent Paper",
            abstract="Short abstract",
            url="https://arxiv.org/abs/2501.11111",
            published_at="2026-12-09",
            sources=["Hugging Face Daily Papers"],
            arxiv_id="2501.11111",
            hf_upvotes=80,
        )
        p2 = dap.Paper(
            title="Test Agent Paper",
            abstract="Much longer abstract with more details about autonomous coding agents.",
            url="https://arxiv.org/abs/2501.11111",
            published_at="2026-12-09",
            sources=["arXiv"],
            arxiv_id="2501.11111",
            arxiv_categories=["cs.AI", "cs.SE"],
            comment="Accepted at ICLR 2026 Oral",
        )
        merged = dap.merge_papers([[p1], [p2]])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0].hf_upvotes, 80)
        self.assertEqual(merged[0].comment, "Accepted at ICLR 2026 Oral")
        self.assertEqual(len(merged[0].sources), 2)

    def test_classify_paper_domains(self):
        p_agent = dap.Paper(
            title="Autonomous SWE-Bench Coding Agent with Tool Use",
            abstract="We build an agentic workflow for software engineering.",
            url="https://example.com/1",
            published_at="2026-12-09",
        )
        self.assertEqual(dap.classify_paper(p_agent), "agents_coding")

        p_eff = dap.Paper(
            title="FP4 Quantization and Speculative Decoding for Fast LLM Inference",
            abstract="Optimizing KV-cache and GPU throughput.",
            url="https://example.com/2",
            published_at="2026-12-09",
        )
        self.assertEqual(dap.classify_paper(p_eff), "efficiency_infra")

        p_robo = dap.Paper(
            title="Vision-Language-Action Humanoid Robot Manipulation",
            abstract="Embodied control policy for robotics.",
            url="https://example.com/3",
            published_at="2026-12-09",
        )
        self.assertEqual(dap.classify_paper(p_robo), "robotics_science")

    def test_score_paper_hybrid_ranking(self):
        p_high_if = dap.Paper(
            title="Breakthrough in Scientific AI",
            abstract="Published in Nature.",
            url="https://doi.org/10.1000/test",
            published_at="2026-12-09",
            venue="Nature",
            journal_if=42.5,
            affiliations=["Google DeepMind"],
            sources=["OpenAlex (査読誌)"],
        )
        p_hf = dap.Paper(
            title="Trending HF Preprint",
            abstract="Popular on HF.",
            url="https://arxiv.org/abs/2501.22222",
            published_at="2026-12-09",
            hf_upvotes=60,
            github_stars=300,
            sources=["Hugging Face Daily Papers"],
        )
        p_plain = dap.Paper(
            title="Plain arXiv Submission",
            abstract="Regular submission.",
            url="https://arxiv.org/abs/2501.33333",
            published_at="2026-12-09",
            arxiv_categories=["cs.LG"],
            sources=["arXiv"],
        )
        s_if, b_if = dap.score_paper(p_high_if)
        s_hf, b_hf = dap.score_paper(p_hf)
        s_pl, _ = dap.score_paper(p_plain)

        self.assertGreater(s_if, s_hf)
        self.assertGreater(s_hf, s_pl)
        self.assertIn("IF相当 42.5", b_if)
        self.assertIn("HF Upvotes 60", b_hf)

    def test_select_and_render_markdown(self):
        papers = [
            dap.Paper(
                title=f"Paper {i} on LLM Reasoning and Quantization",
                abstract="We propose a new method and achieve strong results on benchmarks.",
                url=f"https://arxiv.org/abs/2501.000{i:02d}",
                published_at="2026-12-09",
                hf_upvotes=100 - i * 5,
                sources=["Hugging Face Daily Papers"],
            )
            for i in range(6)
        ]
        selected = dap.select_papers(papers, max_items=5)
        self.assertEqual(len(selected), 5)
        md = dap.render_markdown(selected, dt.date(2026, 12, 9), {"openalex": 10, "hf": 20, "arxiv": 30}, False)
        self.assertIn("総合インパクト TOP 3 ハイライト", md)
        self.assertIn("分野別 AI論文一覧", md)


if __name__ == "__main__":
    unittest.main()
