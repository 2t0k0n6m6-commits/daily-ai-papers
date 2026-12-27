#!/usr/bin/env python3
"""Daily AI Research Papers Collector & Impact Ranker.

Collects recent AI research papers from:
1. OpenAlex API (peer-reviewed high-IF journals & conferences, with 2yr_mean_citedness)
2. Hugging Face Daily Papers API (community-upvoted latest AI preprints)
3. arXiv API (cs.AI, cs.LG, cs.CL, cs.CV, cs.RO latest submissions)

Computes a transparent hybrid Impact Score, classifies papers into 6 domains,
selects top papers (default 15), optionally translates/summarizes into Japanese
via Gemini or OpenAI API if configured, and outputs Markdown + JSON reports.

Uses Python 3.12 standard library only.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field, asdict
import datetime as dt
import html
import json
import math
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")
UTC = dt.timezone.utc

USER_AGENT = "daily-ai-papers/1.0 (https://github.com/2t0k0n6m6-commits/daily-ai-papers; mailto:noreply@github.com)"

# 6 Research Domains
CATEGORIES: list[tuple[str, str, str]] = [
    ("llm_reasoning", "LLM・推論・基盤モデル", "🧠"),
    ("agents_coding", "AIエージェント・コーディング・ツール活用", "🤖"),
    ("multimodal", "マルチモーダル・画像・動画・音声", "🎨"),
    ("efficiency_infra", "推論最適化・ハードウェア・効率計算", "⚡"),
    ("robotics_science", "ロボティクス・科学AI・実世界応用", "🔬"),
    ("safety_eval", "安全性・アライメント・評価・社会影響", "🛡️"),
]

CATEGORY_LABELS: dict[str, tuple[str, str]] = {
    key: (label, emoji) for key, label, emoji in CATEGORIES
}

CATEGORY_KEYWORDS: dict[str, list[str]] = {
    "llm_reasoning": [
        "large language model", "llm", "reasoning", "chain-of-thought", "cot",
        "foundation model", "transformer", "pre-training", "pretraining",
        "post-training", "reinforcement learning", "rlhf", "grpo", "dpo",
        "test-time compute", "scaling law", "long context", "attention",
        "state space", "mamba", "moe", "mixture of experts", "language modeling",
        "mathematical reasoning", "theorem proving", "in-context learning",
    ],
    "agents_coding": [
        "agent", "agentic", "multi-agent", "tool use", "tool-use", "function calling",
        "coding", "code generation", "software engineering", "swe-bench", "debugging",
        "rag", "retrieval-augmented", "retrieval augmented", "memory", "planning",
        "autonomous", "browser", "computer use", "gui agent", "web agent",
        "workflow", "mcp", "orchestration", "program synthesis",
    ],
    "multimodal": [
        "multimodal", "vision-language", "vlm", "image generation", "video generation",
        "diffusion", "flow matching", "text-to-image", "text-to-video", "audio",
        "speech", "3d", "nerf", "gaussian splatting", "world model", "visual",
        "computer vision", "segmentation", "object detection", "ocr", "vqa",
        "omni", "avatar", "text-to-speech", "tts", "asr",
    ],
    "efficiency_infra": [
        "quantization", "pruning", "distillation", "kv cache", "kv-cache",
        "speculative decoding", "flashattention", "inference", "latency",
        "throughput", "compression", "sparsity", "low-rank", "lora",
        "gpu", "cuda", "kernel", "fp8", "fp4", "int4", "hardware", "accelerator",
        "chip", "distributed training", "parallelism", "efficient", "edge ai",
        "on-device", "memory-efficient", "token pruning", "fast",
    ],
    "robotics_science": [
        "robot", "robotics", "embodied", "manipulation", "locomotion", "vla",
        "vision-language-action", "navigation", "humanoid", "control",
        "scientific", "protein", "molecular", "drug discovery", "biology",
        "chemistry", "physics", "material", "materials", "climate", "weather",
        "medical", "clinical", "healthcare", "radiology", "genomics", "dna",
        "rna", "astronomy", "math", "pde", "simulation",
    ],
    "safety_eval": [
        "safety", "alignment", "jailbreak", "red teaming", "red-teaming",
        "hallucination", "interpretability", "mechanistic", "explainability",
        "fairness", "bias", "privacy", "unlearning", "watermark", "copyright",
        "security", "adversarial", "robustness", "benchmark", "evaluation",
        "eval", "toxicity", "deception", "governance", "policy", "ethics",
        "trustworthy", "calibration", "uncertainty", "guardrail",
    ],
}

ARXIV_CAT_HINTS: dict[str, str] = {
    "cs.CL": "llm_reasoning",
    "cs.CV": "multimodal",
    "cs.RO": "robotics_science",
    "cs.SD": "multimodal",
    "eess.AS": "multimodal",
    "cs.CR": "safety_eval",
    "cs.CY": "safety_eval",
    "cs.AR": "efficiency_infra",
    "cs.DC": "efficiency_infra",
    "cs.SE": "agents_coding",
    "q-bio": "robotics_science",
}

TOP_VENUES: dict[str, float] = {
    "nature": 12.0,
    "science": 12.0,
    "cell": 11.0,
    "nature machine intelligence": 11.0,
    "nature communications": 9.0,
    "nature methods": 10.0,
    "nature medicine": 11.0,
    "ieee transactions on pattern analysis": 10.0,
    "tpami": 10.0,
    "jmlr": 9.0,
    "neurips": 9.5,
    "icml": 9.5,
    "iclr": 9.5,
    "cvpr": 9.0,
    "iccv": 8.5,
    "eccv": 8.0,
    "acl": 8.5,
    "emnlp": 8.0,
    "naacl": 7.5,
    "aaai": 7.5,
    "ijcai": 7.5,
    "siggraph": 8.5,
    "icra": 7.5,
    "corl": 7.5,
    "kdd": 7.5,
    "osdi": 8.5,
    "sosp": 8.5,
    "mlsys": 8.0,
}

TOP_ORGS: list[str] = [
    "google", "deepmind", "openai", "anthropic", "meta", "fair", "nvidia",
    "microsoft", "apple", "amazon", "aws", "stanford", "mit", "berkeley",
    "cmu", "carnegie mellon", "eth zurich", "oxford", "cambridge", "tsinghua",
    "peking university", "deepseek", "qwen", "alibaba", "bytedance", "tencent",
    "mistral", "xai", "cohere", "hugging face", "allen institute", "ai2",
    "princeton", "harvard", "caltech", "cornell", "nyu", "toronto", "mila",
]


@dataclass
class Paper:
    title: str
    abstract: str
    url: str
    published_at: str  # YYYY-MM-DD
    pdf_url: str = ""
    sources: list[str] = field(default_factory=list)
    arxiv_id: str = ""
    doi: str = ""
    authors: list[str] = field(default_factory=list)
    affiliations: list[str] = field(default_factory=list)
    venue: str = ""
    journal_if: float = 0.0  # OpenAlex 2yr_mean_citedness
    venue_h_index: int = 0
    cited_by_count: int = 0
    hf_upvotes: int = 0
    github_repo: str = ""
    github_stars: int = 0
    arxiv_categories: list[str] = field(default_factory=list)
    comment: str = ""
    ai_summary: str = ""
    category: str = "llm_reasoning"
    impact_score: float = 0.0
    impact_basis: str = ""
    title_ja: str = ""
    summary_ja: str = ""


def http_get_text(url: str, timeout: int = 25, headers: dict[str, str] | None = None) -> str:
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def http_get_json(url: str, timeout: int = 25, headers: dict[str, str] | None = None) -> object:
    text = http_get_text(url, timeout=timeout, headers=headers)
    return json.loads(text)


def clean_whitespace(text: str) -> str:
    if not text:
        return ""
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def normalize_arxiv_id(raw: str) -> str:
    if not raw:
        return ""
    m = re.search(r"(\d{4}\.\d{4,5})", raw)
    if m:
        return m.group(1)
    m2 = re.search(r"arxiv\.org/(?:abs|pdf)/([^/?#]+)", raw, re.IGNORECASE)
    if m2:
        return re.sub(r"v\d+$", "", m2.group(1))
    return ""


def normalize_doi(raw: str) -> str:
    if not raw:
        return ""
    raw = raw.strip()
    raw = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", raw, flags=re.IGNORECASE)
    return raw.lower()


def normalize_title_key(title: str) -> str:
    t = clean_whitespace(title).lower()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def reconstruct_openalex_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    if not inverted_index or not isinstance(inverted_index, dict):
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in inverted_index.items():
        if not isinstance(idxs, list):
            continue
        for idx in idxs:
            positions.append((idx, word))
    if not positions:
        return ""
    positions.sort(key=lambda x: x[0])
    return clean_whitespace(" ".join(w for _, w in positions))


def fetch_hf_daily_papers(target_date: dt.date, lookback_days: int = 3) -> list[Paper]:
    """Fetch papers from Hugging Face Daily Papers API across recent days."""
    papers: list[Paper] = []
    seen_ids: set[str] = set()

    # Clamp to UTC today so JST (+9h) never queries a future UTC date (which returns 400)
    base_date = min(target_date, dt.datetime.now(UTC).date())

    # Always query latest endpoint first, then date-specific endpoints for lookback
    urls: list[str] = ["https://huggingface.co/api/daily_papers"]
    for delta in range(lookback_days):
        d = base_date - dt.timedelta(days=delta)
        urls.append(f"https://huggingface.co/api/daily_papers?date={d.isoformat()}")

    for url in urls:
        try:
            data = http_get_json(url, timeout=20)
        except Exception as exc:
            print(f"[WARN] HF Daily Papers fetch failed ({url}): {exc}", file=sys.stderr)
            continue
        if not isinstance(data, list):
            continue

        for item in data:
            if not isinstance(item, dict):
                continue
            p_obj = item.get("paper") if isinstance(item.get("paper"), dict) else item
            arxiv_id = normalize_arxiv_id(str(p_obj.get("id", "")))
            title = clean_whitespace(str(item.get("title") or p_obj.get("title") or ""))
            if not title:
                continue
            dedup_key = arxiv_id or normalize_title_key(title)
            if dedup_key in seen_ids:
                continue
            seen_ids.add(dedup_key)

            summary = clean_whitespace(str(item.get("summary") or p_obj.get("summary") or ""))
            ai_summary = clean_whitespace(str(p_obj.get("ai_summary") or item.get("ai_summary") or ""))
            upvotes = int(p_obj.get("upvotes") or item.get("upvotes") or 0)
            published_raw = str(p_obj.get("publishedAt") or item.get("publishedAt") or "")
            published_date = published_raw[:10] if len(published_raw) >= 10 else base_date.isoformat()

            authors: list[str] = []
            for a in p_obj.get("authors") or []:
                if isinstance(a, dict) and a.get("name"):
                    authors.append(clean_whitespace(str(a["name"])))
                elif isinstance(a, str):
                    authors.append(clean_whitespace(a))

            affiliations: list[str] = []
            for org_holder in (p_obj.get("organization"), item.get("organization")):
                if isinstance(org_holder, dict):
                    org_name = org_holder.get("fullname") or org_holder.get("name")
                    if org_name:
                        affiliations.append(clean_whitespace(str(org_name)))

            github_repo = str(p_obj.get("githubRepo") or item.get("githubRepo") or "").strip()
            github_stars = int(p_obj.get("githubStars") or item.get("githubStars") or 0)
            paper_url = f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "https://huggingface.co/papers"
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}" if arxiv_id else ""

            papers.append(
                Paper(
                    title=title,
                    abstract=summary or ai_summary,
                    url=paper_url,
                    published_at=published_date,
                    pdf_url=pdf_url,
                    sources=["Hugging Face Daily Papers"],
                    arxiv_id=arxiv_id,
                    authors=authors[:8],
                    affiliations=list(dict.fromkeys(affiliations)),
                    hf_upvotes=upvotes,
                    github_repo=github_repo,
                    github_stars=github_stars,
                    ai_summary=ai_summary,
                )
            )
    return papers


HIGH_IF_JOURNAL_FEEDS: list[dict[str, object]] = [
    {"name": "Nature Machine Intelligence", "if": 18.8, "url": "https://www.nature.com/natmachintell.rss", "ai_only": True},
    {"name": "Nature", "if": 50.5, "url": "https://www.nature.com/nature.rss", "ai_only": False},
    {"name": "Nature Methods", "if": 36.1, "url": "https://www.nature.com/nmeth.rss", "ai_only": False},
    {"name": "Nature Communications", "if": 14.7, "url": "https://www.nature.com/ncomms.rss", "ai_only": False},
    {"name": "Science Robotics", "if": 26.1, "url": "https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=scirobotics", "ai_only": True},
    {"name": "Science", "if": 44.7, "url": "https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=science", "ai_only": False},
    {"name": "JMLR", "if": 5.1, "url": "https://www.jmlr.org/jmlr.xml", "ai_only": True},
]

AI_GENERAL_FILTER_KEYWORDS: tuple[str, ...] = (
    "artificial intelligence", "machine learning", "deep learning", "neural network",
    "large language model", "foundation model", "transformer", "generative ai",
    "reinforcement learning", "diffusion model", "computer vision", "robotics",
    "autonomous agent", "multimodal", "protein language", "alphafold",
)
AI_WORD_BOUNDARY_RE = re.compile(r"\b(?:ai|llm|llms|vlm|vlms|agi|gpt)\b", re.IGNORECASE)


def is_ai_relevant(text: str) -> bool:
    if not text:
        return False
    lower = text.lower()
    if any(kw in lower for kw in AI_GENERAL_FILTER_KEYWORDS):
        return True
    return bool(AI_WORD_BOUNDARY_RE.search(text))


def strip_html_tags(text: str) -> str:
    if not text:
        return ""
    no_tags = re.sub(r"<[^>]+>", " ", text)
    return clean_whitespace(no_tags)


def fetch_high_if_journal_rss(target_date: dt.date, max_per_feed: int = 8) -> list[Paper]:
    """Fetch recent AI research articles directly from high-IF peer-reviewed journal RSS feeds."""
    papers: list[Paper] = []
    for feed in HIGH_IF_JOURNAL_FEEDS:
        venue_name = str(feed["name"])
        venue_if = float(feed["if"])
        feed_url = str(feed["url"])
        ai_only = bool(feed["ai_only"])
        try:
            xml_text = http_get_text(feed_url, timeout=20)
            root = ET.fromstring(xml_text)
        except Exception as exc:
            print(f"[WARN] High-IF RSS fetch failed ({venue_name}): {exc}", file=sys.stderr)
            continue

        items = root.findall(".//item")
        if not items:
            # Handle RDF / Atom feeds
            items = [el for el in root.iter() if el.tag.endswith("}item") or el.tag.endswith("}entry")]

        count_added = 0
        for item in items:
            if count_added >= max_per_feed:
                break
            title = ""
            link = ""
            desc = ""
            pub_date_raw = ""
            for child in item:
                tag = child.tag.rsplit("}", 1)[-1].lower()
                text = (child.text or "").strip()
                if tag == "title" and not title:
                    title = strip_html_tags(text)
                elif tag == "link" and not link:
                    link = text or child.attrib.get("href", "").strip()
                elif tag in ("description", "summary", "encoded") and len(strip_html_tags(text)) > len(desc):
                    desc = strip_html_tags(text)
                elif tag in ("pubdate", "date", "published", "updated") and not pub_date_raw:
                    pub_date_raw = text

            if not title or not link:
                continue
            # Skip non-research editorial/news blurbs on Nature/Science where obvious
            title_l = title.lower()
            if any(skip in title_l for skip in ("author correction:", "publisher correction:", "retraction note:", "erratum:", "daily briefing:")):
                continue

            if not ai_only and not is_ai_relevant(f"{title} {desc}"):
                continue

            pub_date_str = target_date.isoformat()
            m_iso = re.search(r"(\d{4}-\d{2}-\d{2})", pub_date_raw)
            if m_iso:
                pub_date_str = m_iso.group(1)

            papers.append(
                Paper(
                    title=title,
                    abstract=desc or f"Published in {venue_name} (IF {venue_if}).",
                    url=link,
                    published_at=pub_date_str,
                    sources=[f"高IF査読誌RSS ({venue_name})"],
                    venue=venue_name,
                    journal_if=venue_if,
                )
            )
            count_added += 1
    return papers


def fetch_openalex_high_if_papers(target_date: dt.date, lookback_days: int = 14) -> list[Paper]:
    """Fetch recent peer-reviewed AI journal/conference papers from OpenAlex with 2yr_mean_citedness (IF)."""
    from_date = (target_date - dt.timedelta(days=lookback_days)).isoformat()
    to_date = target_date.isoformat()

    query_params: dict[str, str] = {
        "filter": (
            f"from_publication_date:{from_date},"
            f"to_publication_date:{to_date},"
            "concepts.id:C154945302|C119857082,"
            "primary_location.source.type:journal,"
            "has_abstract:true"
        ),
        "sort": "cited_by_count:desc,publication_date:desc",
        "per-page": "50",
        "mailto": "daily-ai-papers@users.noreply.github.com",
        "select": (
            "id,doi,title,publication_date,abstract_inverted_index,"
            "cited_by_count,primary_location,best_oa_location,open_access,authorships,ids"
        ),
    }
    openalex_key = os.environ.get("OPENALEX_API_KEY", "").strip()
    if openalex_key:
        query_params["api_key"] = openalex_key

    params = urllib.parse.urlencode(query_params)
    url = f"https://api.openalex.org/works?{params}"

    try:
        data = http_get_json(url, timeout=25)
    except Exception as exc:
        print(f"[WARN] OpenAlex works fetch failed: {exc}", file=sys.stderr)
        return []

    results = data.get("results") if isinstance(data, dict) else []
    if not isinstance(results, list) or not results:
        return []

    # Batch-fetch source metrics (2yr_mean_citedness = IF equivalent, h_index)
    source_ids: set[str] = set()
    for w in results:
        pl = w.get("primary_location") or {}
        src = pl.get("source") or {}
        sid = str(src.get("id") or "")
        if sid.startswith("https://openalex.org/S"):
            source_ids.add(sid.rsplit("/", 1)[-1])

    source_metrics: dict[str, tuple[float, int]] = {}
    if source_ids:
        id_list = sorted(source_ids)
        for i in range(0, len(id_list), 40):
            chunk = "|".join(id_list[i : i + 40])
            s_params: dict[str, str] = {
                "filter": f"openalex:{chunk}",
                "per-page": "50",
                "mailto": "daily-ai-papers@users.noreply.github.com",
                "select": "id,display_name,summary_stats",
            }
            if openalex_key:
                s_params["api_key"] = openalex_key
            s_url = "https://api.openalex.org/sources?" + urllib.parse.urlencode(s_params)
            try:
                s_data = http_get_json(s_url, timeout=20)
                for s_item in (s_data.get("results") if isinstance(s_data, dict) else []) or []:
                    sid_short = str(s_item.get("id") or "").rsplit("/", 1)[-1]
                    stats = s_item.get("summary_stats") or {}
                    two_yr = float(stats.get("2yr_mean_citedness") or 0.0)
                    h_idx = int(stats.get("h_index") or 0)
                    source_metrics[sid_short] = (two_yr, h_idx)
            except Exception as exc:
                print(f"[WARN] OpenAlex sources batch fetch failed: {exc}", file=sys.stderr)

    papers: list[Paper] = []
    for w in results:
        title = clean_whitespace(str(w.get("title") or ""))
        if not title:
            continue
        abstract = reconstruct_openalex_abstract(w.get("abstract_inverted_index"))
        if len(abstract) < 60:
            continue

        # Ensure genuine AI/ML relevance (exclude tangentially tagged pure biology/genomics papers)
        if not is_ai_relevant(f"{title} {abstract}"):
            continue

        pl = w.get("primary_location") or {}
        src = pl.get("source") or {}
        venue = clean_whitespace(str(src.get("display_name") or ""))
        sid_short = str(src.get("id") or "").rsplit("/", 1)[-1]
        journal_if, venue_h = source_metrics.get(sid_short, (0.0, 0))

        # Keep only journals with meaningful IF (>= 2.0) or top-venue match
        if journal_if < 2.0 and not any(v in venue.lower() for v in TOP_VENUES):
            continue

        doi = normalize_doi(str(w.get("doi") or ""))
        landing_url = str(pl.get("landing_page_url") or "")
        url_best = f"https://doi.org/{doi}" if doi else (landing_url or str(w.get("id") or ""))

        best_oa = w.get("best_oa_location") or {}
        oa_info = w.get("open_access") or {}
        pdf_url = str(
            best_oa.get("pdf_url")
            or pl.get("pdf_url")
            or oa_info.get("oa_url")
            or ""
        ).strip()

        authors: list[str] = []
        affiliations: list[str] = []
        for auth in (w.get("authorships") or [])[:8]:
            a_obj = auth.get("author") or {}
            if a_obj.get("display_name"):
                authors.append(clean_whitespace(str(a_obj["display_name"])))
            for inst in auth.get("institutions") or []:
                if inst.get("display_name"):
                    affiliations.append(clean_whitespace(str(inst["display_name"])))

        pub_date = str(w.get("publication_date") or target_date.isoformat())[:10]
        cited_by = int(w.get("cited_by_count") or 0)

        papers.append(
            Paper(
                title=title,
                abstract=abstract,
                url=url_best,
                published_at=pub_date,
                pdf_url=pdf_url,
                sources=["OpenAlex (査読誌)"],
                doi=doi,
                authors=authors,
                affiliations=list(dict.fromkeys(affiliations))[:6],
                venue=venue,
                journal_if=round(journal_if, 2),
                venue_h_index=venue_h,
                cited_by_count=cited_by,
            )
        )

    # Sort OpenAlex candidates by IF descending so top-IF papers are prioritized
    papers.sort(key=lambda p: (p.journal_if, p.venue_h_index, p.cited_by_count), reverse=True)
    return papers[:40]


def fetch_arxiv_papers(target_date: dt.date, max_results: int = 60, lookback_days: int = 4) -> list[Paper]:
    """Fetch latest AI papers from arXiv API across cs.AI, cs.LG, cs.CL, cs.CV, cs.RO."""
    query = "cat:cs.AI OR cat:cs.LG OR cat:cs.CL OR cat:cs.CV OR cat:cs.RO"
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "start": "0",
            "max_results": str(max_results),
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"

    try:
        xml_text = http_get_text(url, timeout=25)
    except Exception as exc:
        print(f"[WARN] arXiv API fetch failed: {exc}", file=sys.stderr)
        return []

    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        print(f"[WARN] arXiv XML parse failed: {exc}", file=sys.stderr)
        return []

    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom",
    }
    cutoff_date = target_date - dt.timedelta(days=lookback_days)
    papers: list[Paper] = []

    for entry in root.findall("atom:entry", ns):
        entry_id = clean_whitespace(entry.findtext("atom:id", default="", namespaces=ns))
        arxiv_id = normalize_arxiv_id(entry_id)
        title = clean_whitespace(entry.findtext("atom:title", default="", namespaces=ns))
        summary = clean_whitespace(entry.findtext("atom:summary", default="", namespaces=ns))
        published_raw = clean_whitespace(entry.findtext("atom:published", default="", namespaces=ns))
        if not title or not arxiv_id:
            continue

        pub_date_str = published_raw[:10] if len(published_raw) >= 10 else target_date.isoformat()
        try:
            pub_date = dt.date.fromisoformat(pub_date_str)
            if pub_date < cutoff_date:
                continue
        except ValueError:
            pass

        authors = [
            clean_whitespace(a.findtext("atom:name", default="", namespaces=ns))
            for a in entry.findall("atom:author", ns)
        ]
        authors = [a for a in authors if a][:8]

        categories = [
            c.attrib.get("term", "")
            for c in entry.findall("atom:category", ns)
            if c.attrib.get("term")
        ]
        comment = clean_whitespace(entry.findtext("arxiv:comment", default="", namespaces=ns))
        journal_ref = clean_whitespace(entry.findtext("arxiv:journal_ref", default="", namespaces=ns))

        papers.append(
            Paper(
                title=title,
                abstract=summary,
                url=f"https://arxiv.org/abs/{arxiv_id}",
                published_at=pub_date_str,
                pdf_url=f"https://arxiv.org/pdf/{arxiv_id}",
                sources=["arXiv"],
                arxiv_id=arxiv_id,
                authors=authors,
                venue=journal_ref,
                arxiv_categories=categories,
                comment=comment,
            )
        )
    return papers


def merge_papers(paper_lists: list[list[Paper]]) -> list[Paper]:
    """Deduplicate and merge metadata across HF, OpenAlex, and arXiv."""
    from difflib import SequenceMatcher

    merged: list[Paper] = []
    by_arxiv: dict[str, Paper] = {}
    by_doi: dict[str, Paper] = {}
    by_title: dict[str, Paper] = {}
    by_url: dict[str, Paper] = {}
    title_entries: list[tuple[str, Paper]] = []

    for plist in paper_lists:
        for p in plist:
            t_key = normalize_title_key(p.title)
            u_key = normalize_url_key(p.url) if p.url else ""
            existing: Paper | None = None
            if p.arxiv_id and p.arxiv_id in by_arxiv:
                existing = by_arxiv[p.arxiv_id]
            elif p.doi and p.doi in by_doi:
                existing = by_doi[p.doi]
            elif u_key and u_key in by_url:
                existing = by_url[u_key]
            elif t_key and t_key in by_title:
                existing = by_title[t_key]
            elif t_key and len(t_key) >= 20:
                for prev_key, prev_paper in title_entries:
                    if abs(len(t_key) - len(prev_key)) <= max(8, int(max(len(t_key), len(prev_key)) * 0.2)):
                        if SequenceMatcher(None, t_key, prev_key).ratio() >= 0.88:
                            existing = prev_paper
                            break

            if existing is None:
                merged.append(p)
                if p.arxiv_id:
                    by_arxiv[p.arxiv_id] = p
                if p.doi:
                    by_doi[p.doi] = p
                if u_key:
                    by_url[u_key] = p
                if t_key:
                    by_title[t_key] = p
                    title_entries.append((t_key, p))
            else:
                for s in p.sources:
                    if s not in existing.sources:
                        existing.sources.append(s)
                if not existing.pdf_url and p.pdf_url:
                    existing.pdf_url = p.pdf_url
                if not existing.arxiv_id and p.arxiv_id:
                    existing.arxiv_id = p.arxiv_id
                    by_arxiv[p.arxiv_id] = existing
                if not existing.doi and p.doi:
                    existing.doi = p.doi
                    by_doi[p.doi] = existing
                if len(p.abstract) > len(existing.abstract):
                    existing.abstract = p.abstract
                if p.ai_summary and not existing.ai_summary:
                    existing.ai_summary = p.ai_summary
                if p.journal_if > existing.journal_if:
                    existing.journal_if = p.journal_if
                if p.venue_h_index > existing.venue_h_index:
                    existing.venue_h_index = p.venue_h_index
                if p.venue and not existing.venue:
                    existing.venue = p.venue
                if p.cited_by_count > existing.cited_by_count:
                    existing.cited_by_count = p.cited_by_count
                if p.hf_upvotes > existing.hf_upvotes:
                    existing.hf_upvotes = p.hf_upvotes
                if p.github_repo and not existing.github_repo:
                    existing.github_repo = p.github_repo
                if p.github_stars > existing.github_stars:
                    existing.github_stars = p.github_stars
                if p.comment and not existing.comment:
                    existing.comment = p.comment
                for c in p.arxiv_categories:
                    if c not in existing.arxiv_categories:
                        existing.arxiv_categories.append(c)
                for aff in p.affiliations:
                    if aff not in existing.affiliations:
                        existing.affiliations.append(aff)
                if not existing.authors and p.authors:
                    existing.authors = p.authors
    return merged


def classify_paper(paper: Paper) -> str:
    """Classify paper into one of the 6 domains."""
    title_l = paper.title.lower()
    abs_l = f"{paper.abstract} {paper.ai_summary}".lower()

    scores: dict[str, float] = {key: 0.0 for key, _, _ in CATEGORIES}

    for key, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in title_l:
                scores[key] += 3.0
            elif kw in abs_l:
                scores[key] += 1.0

    for cat in paper.arxiv_categories:
        hint = ARXIV_CAT_HINTS.get(cat) or ARXIV_CAT_HINTS.get(cat.split(".")[0])
        if hint:
            scores[hint] += 1.5

    best_cat = max(scores.items(), key=lambda kv: kv[1])
    if best_cat[1] <= 0.0:
        return "llm_reasoning"
    return best_cat[0]


def score_paper(paper: Paper) -> tuple[float, str]:
    """Compute transparent hybrid Impact Score (0-100) and human-readable basis."""
    score = 0.0
    basis_parts: list[str] = []

    # 1. Journal IF equivalent (OpenAlex 2yr_mean_citedness): up to 45 pts
    if paper.journal_if > 0:
        if_pts = min(45.0, 14.0 * math.log1p(paper.journal_if))
        score += if_pts
        venue_tag = f" ({paper.venue})" if paper.venue else ""
        basis_parts.append(f"IF相当 {paper.journal_if:.1f}{venue_tag}")

    # 2. Community attention (HF Upvotes + GitHub Stars): up to 35 pts
    if paper.hf_upvotes > 0:
        hf_pts = min(30.0, 6.5 * math.log1p(paper.hf_upvotes))
        score += hf_pts
        basis_parts.append(f"HF Upvotes {paper.hf_upvotes}")
    if paper.github_stars > 0:
        gh_pts = min(5.0, 0.8 * math.log1p(paper.github_stars))
        score += gh_pts
        basis_parts.append(f"GitHub ★{paper.github_stars}")

    # 3. Venue / conference prestige from venue or arXiv comment: up to 12 pts
    venue_text = f"{paper.venue} {paper.comment}".lower()
    best_venue_pts = 0.0
    matched_venue = ""
    for v_name, v_pts in TOP_VENUES.items():
        if re.search(rf"\b{re.escape(v_name)}\b", venue_text):
            if v_pts > best_venue_pts:
                best_venue_pts = v_pts
                matched_venue = v_name.upper() if len(v_name) <= 6 else v_name.title()
    if best_venue_pts > 0:
        if any(k in venue_text for k in ("oral", "spotlight", "best paper")):
            best_venue_pts = min(12.0, best_venue_pts + 2.0)
        score += best_venue_pts
        if not paper.journal_if and matched_venue:
            basis_parts.append(f"採択/掲載: {matched_venue}")

    # 4. Top research organization boost: up to 6 pts
    org_text = " ".join(paper.affiliations).lower()
    matched_orgs = [org for org in TOP_ORGS if org in org_text]
    if matched_orgs:
        score += 6.0
        if paper.affiliations:
            basis_parts.append(f"機関: {paper.affiliations[0]}")

    # 5. Citation count boost: up to 5 pts
    if paper.cited_by_count > 0:
        score += min(5.0, 2.0 * math.log1p(paper.cited_by_count))
        basis_parts.append(f"被引用 {paper.cited_by_count}")

    # 6. Multi-source confirmation bonus: +4 pts
    if len(paper.sources) >= 2:
        score += 4.0

    # Baseline for pure arXiv recent submission without external metrics yet
    if score == 0.0:
        score = 10.0
        cat_str = paper.arxiv_categories[0] if paper.arxiv_categories else "arXiv"
        basis_parts.append(f"arXiv新着 ({cat_str})")

    final_score = round(min(100.0, score), 1)
    basis_parts.append(f"統合スコア {final_score}")
    return final_score, " / ".join(basis_parts)


def select_papers(papers: list[Paper], max_items: int = 15) -> list[Paper]:
    """Select top papers ensuring domain coverage while prioritizing impact score."""
    if not papers:
        return []

    for p in papers:
        p.category = classify_paper(p)
        p.impact_score, p.impact_basis = score_paper(p)

    sorted_all = sorted(
        papers,
        key=lambda p: (p.impact_score, p.journal_if, p.hf_upvotes, p.published_at),
        reverse=True,
    )

    selected: list[Paper] = []
    selected_ids: set[int] = set()
    cat_counts: dict[str, int] = {key: 0 for key, _, _ in CATEGORIES}
    journal_count = 0
    journal_cap = max(3, max_items // 2)

    # Pass 1: Guarantee at least 1 top paper per domain if available
    for key, _, _ in CATEGORIES:
        for idx, p in enumerate(sorted_all):
            if idx in selected_ids:
                continue
            if p.category == key:
                if p.journal_if > 0 and journal_count >= journal_cap:
                    continue
                selected.append(p)
                selected_ids.add(idx)
                cat_counts[key] += 1
                if p.journal_if > 0:
                    journal_count += 1
                break
        if len(selected) >= max_items:
            break

    # Pass 2: Fill remaining slots by overall impact score (soft caps per domain & journal ratio)
    per_cat_cap = max(3, math.ceil(max_items / 3))
    for idx, p in enumerate(sorted_all):
        if len(selected) >= max_items:
            break
        if idx in selected_ids:
            continue
        if cat_counts[p.category] >= per_cat_cap:
            continue
        if p.journal_if > 0 and journal_count >= journal_cap:
            continue
        selected.append(p)
        selected_ids.add(idx)
        cat_counts[p.category] += 1
        if p.journal_if > 0:
            journal_count += 1

    # Pass 3: If still below max_items, relax caps
    for idx, p in enumerate(sorted_all):
        if len(selected) >= max_items:
            break
        if idx in selected_ids:
            continue
        selected.append(p)
        selected_ids.add(idx)

    selected.sort(
        key=lambda p: (p.impact_score, p.journal_if, p.hf_upvotes, p.published_at),
        reverse=True,
    )
    return selected


def fallback_short_summary(paper: Paper) -> str:
    """Create a concise 2-3 sentence excerpt when LLM translation is not configured."""
    base = paper.ai_summary or paper.abstract
    base = clean_whitespace(base)
    if not base:
        return "（アブストラクト未取得）"
    sentences = re.split(r"(?<=[.!?])\s+", base)
    excerpt = " ".join(sentences[:2])
    if len(excerpt) > 280:
        excerpt = excerpt[:277].rstrip() + "..."
    return excerpt


GEMINI_FALLBACK_MODELS: tuple[str, ...] = (
    "gemini-3.5-flash-lite",
    "gemini-4-hydrogen",
    "gemini-3.6-flash",
    "gemini-3.8-flash",
    "gemini-2.5-flash",
)


def _call_gemini_api(prompt: str, api_key: str, requested_model: str = "") -> tuple[str, str]:
    """Call Gemini generateContent API with automatic fallback across model candidates on 404."""
    candidates: list[str] = []
    if requested_model.strip():
        candidates.append(requested_model.strip())
    for m in GEMINI_FALLBACK_MODELS:
        if m not in candidates:
            candidates.append(m)

    body = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
        }
    ).encode("utf-8")

    last_error: Exception | None = None
    for idx, model in enumerate(candidates):
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{urllib.parse.quote(model)}:generateContent?key={urllib.parse.quote(api_key)}"
        )
        req = urllib.request.Request(
            url, data=body, headers={"Content-Type": "application/json"}, method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                res_json = json.loads(resp.read().decode("utf-8", errors="replace"))
            raw_text = res_json["candidates"][0]["content"]["parts"][0]["text"]
            return raw_text, model
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code == 404 and idx < len(candidates) - 1:
                print(f"[WARN] Gemini model '{model}' returned 404; trying next candidate.", file=sys.stderr)
                continue
            raise
    assert last_error is not None
    raise last_error


def enrich_with_llm(papers: list[Paper]) -> bool:
    """Optionally translate titles and summarize papers in Japanese via Gemini or OpenAI API."""
    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    openai_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not gemini_key and not openai_key:
        return False

    items_payload = [
        {
            "idx": i,
            "title": p.title,
            "abstract": (p.ai_summary or p.abstract)[:1200],
        }
        for i, p in enumerate(papers)
    ]

    prompt = (
        "以下のAI研究論文リストについて、各論文の自然な日本語タイトル(title_ja)と、"
        "日本語の要点2〜3文(summary_ja: 何を解決し、何が新しく、どんな結果が出たか)を作成し、"
        '必ずJSON配列のみで返してください。形式: [{"idx": 0, "title_ja": "...", "summary_ja": "..."}]\n\n'
        + json.dumps(items_payload, ensure_ascii=False)
    )

    raw_text = ""
    try:
        if gemini_key:
            requested_model = os.environ.get("GEMINI_MODEL", "").strip()
            raw_text, used_model = _call_gemini_api(prompt, gemini_key, requested_model)
            print(f"Translated {len(papers)} papers via Gemini ({used_model}).")
        elif openai_key:
            model = os.environ.get("OPENAI_MODEL", "").strip() or "gpt-4o-mini"
            url = "https://api.openai.com/v1/chat/completions"
            body = json.dumps(
                {
                    "model": model,
                    "temperature": 0.2,
                    "messages": [
                        {"role": "system", "content": "Return valid JSON array only."},
                        {"role": "user", "content": prompt},
                    ],
                }
            ).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=body,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {openai_key}",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                res_json = json.loads(resp.read().decode("utf-8", errors="replace"))
            raw_text = res_json["choices"][0]["message"]["content"]
    except Exception as exc:
        print(f"[WARN] LLM Japanese enrichment skipped due to error: {exc}", file=sys.stderr)
        return False

    try:
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip())
        parsed = json.loads(cleaned)
        if not isinstance(parsed, list):
            return False
        seen_indices: set[int] = set()
        seen_ja_titles: set[str] = set()
        for entry in parsed:
            if not isinstance(entry, dict):
                continue
            idx = entry.get("idx")
            if isinstance(idx, int) and not isinstance(idx, bool) and 0 <= idx < len(papers):
                if idx in seen_indices:
                    continue
                seen_indices.add(idx)
                ja_t = clean_whitespace(str(entry.get("title_ja") or ""))
                ja_key = normalize_title_key(ja_t) if ja_t else ""
                if ja_key and ja_key in seen_ja_titles:
                    continue
                if ja_key:
                    seen_ja_titles.add(ja_key)
                papers[idx].title_ja = ja_t
                papers[idx].summary_ja = clean_whitespace(str(entry.get("summary_ja") or ""))
        return True
    except Exception as exc:
        print(f"[WARN] Failed to parse LLM JSON output: {exc}", file=sys.stderr)
        return False


def escape_md_cell(text: str) -> str:
    """Escape pipes and newlines so Markdown tables never break."""
    return clean_whitespace(text).replace("|", "\\|")


def escape_md_link_text(text: str) -> str:
    return escape_md_cell(text).replace("[", "\\[").replace("]", "\\]")


def get_fulltext_url(p: Paper) -> str:
    """Return the most direct full-text URL (PDF or article body)."""
    if p.pdf_url:
        return p.pdf_url
    if p.arxiv_id:
        return f"https://arxiv.org/pdf/{p.arxiv_id}"
    return p.url


def format_title_cell(p: Paper) -> str:
    direct_url = get_fulltext_url(p)
    if p.title_ja:
        ja = escape_md_link_text(p.title_ja)
        orig = escape_md_cell(p.title)
        return f"[**{ja}**]({direct_url})<br>*{orig}*"
    orig_link = escape_md_link_text(p.title)
    return f"[**{orig_link}**]({direct_url})"


def format_link_cell(p: Paper) -> str:
    direct_url = get_fulltext_url(p)
    is_pdf = bool(p.pdf_url or p.arxiv_id) and (
        direct_url.endswith(".pdf") or "/pdf/" in direct_url
    )
    primary_label = "本文PDF" if is_pdf else "本文"
    if direct_url and p.url and direct_url != p.url:
        return f"[{primary_label}]({direct_url})<br>[詳細]({p.url})"
    return f"[{primary_label}]({direct_url or p.url})"


def render_markdown(
    papers: list[Paper],
    target_date: dt.date,
    source_stats: dict[str, int],
    translated: bool,
) -> str:
    """Render the daily AI papers report in Markdown tables (TOP3 highlight + 6 domains)."""
    lines: list[str] = []
    lines.append(f"# 📚 毎朝のAI論文ダイジェスト（{target_date.isoformat()}）")
    lines.append("")
    high_if_total = source_stats.get("openalex", 0) + source_stats.get("high_if_rss", 0)
    lines.append(
        f"- **選定本数**: {len(papers)}本（候補総数: 高IF査読誌 {high_if_total}件 "
        f"[RSS {source_stats.get('high_if_rss', 0)} / OpenAlex {source_stats.get('openalex', 0)}] / "
        f"HF Daily Papers {source_stats.get('hf', 0)}件 / arXiv {source_stats.get('arxiv', 0)}件）"
    )
    lines.append(
        "- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ "
        "HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）"
    )
    if not translated:
        lines.append("- **要約言語**: 原文アブストラクト抜粋（APIキー未設定時はスキル出力時に日本語化）")
    lines.append("")

    # TOP 3 Highlights Table
    lines.append("## 🏆 総合インパクト TOP 3 ハイライト")
    lines.append("")
    lines.append("| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |")
    lines.append("| :---: | :--- | :--- | :--- | :--- | :---: |")
    for rank, p in enumerate(papers[:3], start=1):
        cat_label, cat_emoji = CATEGORY_LABELS.get(p.category, ("その他", "📄"))
        title_cell = format_title_cell(p)
        summary_cell = escape_md_cell(p.summary_ja or fallback_short_summary(p))
        basis_cell = escape_md_cell(p.impact_basis)
        link_cell = format_link_cell(p)
        lines.append(
            f"| {rank} | {cat_emoji} {cat_label} | {title_cell} | {summary_cell} | {basis_cell} | {link_cell} |"
        )
    lines.append("")

    # 6 Domains Tables
    lines.append("## 📂 分野別 AI論文一覧（各分野内・インパクト順）")
    lines.append("")

    grouped: dict[str, list[Paper]] = {key: [] for key, _, _ in CATEGORIES}
    for p in papers:
        grouped.setdefault(p.category, []).append(p)

    for key, label, emoji in CATEGORIES:
        cat_papers = sorted(
            grouped.get(key, []),
            key=lambda x: (x.impact_score, x.journal_if, x.hf_upvotes),
            reverse=True,
        )
        lines.append(f"### {emoji} {label}（{len(cat_papers)}本）")
        lines.append("")
        if not cat_papers:
            lines.append("- 本日の該当論文はありませんでした。")
            lines.append("")
            continue
        lines.append("| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |")
        lines.append("| :---: | :--- | :--- | :--- | :--- | :---: |")
        for idx, p in enumerate(cat_papers, start=1):
            title_cell = format_title_cell(p)
            summary_cell = escape_md_cell(p.summary_ja or fallback_short_summary(p))
            basis_cell = escape_md_cell(p.impact_basis)
            meta_cell = escape_md_cell(f"{p.published_at}" + (f" / {p.venue}" if p.venue else ""))
            link_cell = format_link_cell(p)
            lines.append(
                f"| {idx} | {title_cell} | {summary_cell} | {basis_cell} | {meta_cell} | {link_cell} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


DEFAULT_SEEN_FILE = Path(__file__).resolve().parent / "seen_papers.json"


def normalize_url_key(url: str) -> str:
    if not url:
        return ""
    return url.strip().lower().split("?", 1)[0].split("#", 1)[0].rstrip("/")


def paper_identity_keys(paper: Paper) -> dict[str, str]:
    doi = normalize_doi(paper.doi)
    if not doi and paper.url and "doi.org/" in paper.url.lower():
        doi = normalize_doi(paper.url)
    arxiv_id = normalize_arxiv_id(paper.arxiv_id or paper.url or paper.pdf_url)
    return {
        "doi": doi,
        "arxiv_id": arxiv_id,
        "url": normalize_url_key(paper.url),
        "title": normalize_title_key(paper.title),
    }


def load_seen_papers(path: Path) -> dict[str, set[str]]:
    empty: dict[str, set[str]] = {"dois": set(), "arxiv_ids": set(), "urls": set(), "titles": set()}
    if not path.exists():
        return empty
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return empty
    if not isinstance(data, dict):
        return empty
    return {
        "dois": {normalize_doi(str(x)) for x in data.get("dois", []) if normalize_doi(str(x))},
        "arxiv_ids": {normalize_arxiv_id(str(x)) for x in data.get("arxiv_ids", []) if normalize_arxiv_id(str(x))},
        "urls": {normalize_url_key(str(x)) for x in data.get("urls", []) if normalize_url_key(str(x))},
        "titles": {str(x).strip().lower() for x in data.get("titles", []) if str(x).strip()},
    }


def is_paper_seen(paper: Paper, seen: dict[str, set[str]]) -> bool:
    keys = paper_identity_keys(paper)
    if keys["doi"] and keys["doi"] in seen["dois"]:
        return True
    if keys["arxiv_id"] and keys["arxiv_id"] in seen["arxiv_ids"]:
        return True
    if keys["url"] and keys["url"] in seen["urls"]:
        return True
    if keys["title"] and keys["title"] in seen["titles"]:
        return True
    return False


def filter_unseen_papers(papers: list[Paper], seen: dict[str, set[str]]) -> tuple[list[Paper], int]:
    unseen = [p for p in papers if not is_paper_seen(p, seen)]
    return unseen, len(papers) - len(unseen)


def save_seen_papers(path: Path, seen: dict[str, set[str]], new_papers: list[Paper]) -> None:
    updated = {k: set(v) for k, v in seen.items()}
    for p in new_papers:
        keys = paper_identity_keys(p)
        if keys["doi"]:
            updated["dois"].add(keys["doi"])
        if keys["arxiv_id"]:
            updated["arxiv_ids"].add(keys["arxiv_id"])
        if keys["url"]:
            updated["urls"].add(keys["url"])
        if keys["title"]:
            updated["titles"].add(keys["title"])
    payload = {
        "updated_at_jst": dt.datetime.now(JST).isoformat(),
        "counts": {k: len(v) for k, v in updated.items()},
        "dois": sorted(updated["dois"]),
        "arxiv_ids": sorted(updated["arxiv_ids"]),
        "urls": sorted(updated["urls"]),
        "titles": sorted(updated["titles"]),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Collect and rank daily AI research papers.")
    parser.add_argument("--date", default="", help="Target date in YYYY-MM-DD (default: today JST)")
    parser.add_argument("--max-items", type=int, default=15, help="Max papers to select (default: 15)")
    parser.add_argument("--hf-days", type=int, default=3, help="Lookback days for HF Daily Papers")
    parser.add_argument("--openalex-days", type=int, default=14, help="Lookback days for OpenAlex journals")
    parser.add_argument("--arxiv-days", type=int, default=4, help="Lookback days for arXiv preprints")
    parser.add_argument("--output", default="output/daily_ai_papers.md", help="Output Markdown path")
    parser.add_argument("--output-json", default="output/daily_ai_papers.json", help="Output JSON path")
    parser.add_argument("--reports-dir", default="", help="Optional directory to save YYYY-MM-DD.md and latest.md")
    parser.add_argument("--seen-file", default=str(DEFAULT_SEEN_FILE), help="Path to seen_papers.json history")
    parser.add_argument("--include-seen", action="store_true", help="Do not exclude previously output papers")
    parser.add_argument("--no-update-seen", action="store_true", help="Do not update seen_papers.json after selection")
    parser.add_argument("--github-summary", action="store_true", help="Write report to GITHUB_STEP_SUMMARY")
    return parser.parse_args(argv)


MONTHLY_ENTRY_RE = re.compile(r"<!-- entry: (\d{4}-\d{2}-\d{2}) -->\n(.*?)\n<!-- /entry -->", re.S)
MONTHLY_REPORT_TITLE = "毎朝のAI論文ダイジェスト"


def update_monthly_report(rep_dir: Path, target_date: dt.date, md_text: str) -> Path:
    """月次ファイル reports/YYYY-MM.md を更新する（最新日付を先頭・同日は上書き）。"""
    path = rep_dir / f"{target_date:%Y-%m}.md"
    entries: dict[str, str] = {}
    if path.exists():
        for m in MONTHLY_ENTRY_RE.finditer(path.read_text(encoding="utf-8")):
            entries[m.group(1)] = m.group(2)
    entries[target_date.isoformat()] = md_text.strip()
    header = f"# {MONTHLY_REPORT_TITLE}（{target_date.year}年{target_date.month}月）\n\n月次アーカイブ（最新日付を先頭に挿入）\n"
    blocks = [
        f"<!-- entry: {d} -->\n{entries[d]}\n<!-- /entry -->"
        for d in sorted(entries, reverse=True)
    ]
    path.write_text(header + "\n\n---\n\n".join([""] + blocks) + "\n", encoding="utf-8")
    return path


def migrate_daily_reports_to_monthly(rep_dir: Path) -> list[Path]:
    """既存の日次レポート reports/YYYY-MM-DD.md を月次ファイルへ統合する（日次は残す）。"""
    touched: set[Path] = set()
    for f in sorted(rep_dir.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md")):
        d = dt.date.fromisoformat(f.stem)
        touched.add(update_monthly_report(rep_dir, d, f.read_text(encoding="utf-8")))
    return sorted(touched)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.date:
        target_date = dt.date.fromisoformat(args.date)
    else:
        target_date = dt.datetime.now(JST).date()

    hf_papers = fetch_hf_daily_papers(target_date, lookback_days=args.hf_days)
    rss_papers = fetch_high_if_journal_rss(target_date)
    openalex_papers = fetch_openalex_high_if_papers(target_date, lookback_days=args.openalex_days)
    arxiv_papers = fetch_arxiv_papers(target_date, lookback_days=args.arxiv_days)

    source_stats = {
        "hf": len(hf_papers),
        "high_if_rss": len(rss_papers),
        "openalex": len(openalex_papers),
        "arxiv": len(arxiv_papers),
    }

    merged = merge_papers([openalex_papers, rss_papers, hf_papers, arxiv_papers])
    seen_path = Path(args.seen_file)
    seen = load_seen_papers(seen_path)
    skipped_seen = 0
    if not args.include_seen:
        merged, skipped_seen = filter_unseen_papers(merged, seen)
        print(
            f"[info] Seen-paper dedup: excluded {skipped_seen} previously output papers ({len(merged)} unseen remaining).",
            file=sys.stderr,
        )

    selected = select_papers(merged, max_items=args.max_items)
    translated = enrich_with_llm(selected)

    markdown = render_markdown(selected, target_date, source_stats, translated)

    out_md = Path(args.output)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(markdown, encoding="utf-8")

    payload = {
        "date": target_date.isoformat(),
        "generated_at_jst": dt.datetime.now(JST).isoformat(),
        "translated": translated,
        "source_stats": source_stats,
        "skipped_seen_count": skipped_seen,
        "count": len(selected),
        "categories": [
            {"key": key, "label": label, "emoji": emoji} for key, label, emoji in CATEGORIES
        ],
        "papers": [asdict(p) for p in selected],
    }
    out_json = Path(args.output_json)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not args.no_update_seen and selected:
        save_seen_papers(seen_path, seen, selected)

    if args.reports_dir:
        rep_dir = Path(args.reports_dir)
        rep_dir.mkdir(parents=True, exist_ok=True)
        (rep_dir / f"{target_date.isoformat()}.md").write_text(markdown, encoding="utf-8")
        update_monthly_report(rep_dir, target_date, markdown)
        (rep_dir / "latest.md").write_text(markdown, encoding="utf-8")

    if args.github_summary:
        summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "").strip()
        if summary_path:
            with open(summary_path, "a", encoding="utf-8") as fh:
                fh.write(markdown)

    print(
        f"Collected {len(selected)} papers for {target_date.isoformat()} "
        f"(HighIF-RSS={source_stats['high_if_rss']}, OpenAlex={source_stats['openalex']}, "
        f"HF={source_stats['hf']}, arXiv={source_stats['arxiv']}, skipped_seen={skipped_seen}, translated={translated})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
