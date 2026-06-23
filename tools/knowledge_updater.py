"""
knowledge_updater.py — Skill #229: Digital Detox & Tech Habit Restructuring
============================================================================
Crawls PubMed, Semantic Scholar, and CrossRef for the latest peer-reviewed
research on digital addiction, screen time mental health, social media dopamine,
and CBT-based tech habit interventions.

Appends scored, deduplicated entries to SECOND-KNOWLEDGE-BRAIN.md.

Schedule: Weekly cron (recommended: Sunday 02:00 local time)
  Linux/Mac crontab: 0 2 * * 0 /usr/bin/python3 /path/to/knowledge_updater.py
  Windows Task Scheduler: weekly trigger, Sunday 02:00

Requirements:
  pip install requests beautifulsoup4 lxml

Usage:
  python knowledge_updater.py
  python knowledge_updater.py --dry-run        # Print entries without writing
  python knowledge_updater.py --max-results 30 # Override default result count
  python knowledge_updater.py --force          # Re-run even if recently run
"""

import argparse
import hashlib
import json
import logging
import os
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional
from urllib.parse import quote_plus

import requests

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SCRIPT_DIR = Path(__file__).parent
SKILL_ROOT = SCRIPT_DIR.parent
KNOWLEDGE_BRAIN_PATH = SKILL_ROOT / "SECOND-KNOWLEDGE-BRAIN.md"
SEEN_HASHES_PATH = SCRIPT_DIR / ".seen_hashes.json"
RUN_LOG_PATH = SCRIPT_DIR / ".last_run.json"

# PubMed E-Utilities (no API key required for ≤3 req/sec)
PUBMED_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
PUBMED_ESEARCH = f"{PUBMED_BASE}/esearch.fcgi"
PUBMED_EFETCH = f"{PUBMED_BASE}/efetch.fcgi"
PUBMED_ESUMMARY = f"{PUBMED_BASE}/esummary.fcgi"

# Semantic Scholar API (free, no key required for basic use)
S2_SEARCH = "https://api.semanticscholar.org/graph/v1/paper/search"
S2_FIELDS = "title,authors,year,abstract,externalIds,venue,citationCount"

# CrossRef (DOI resolution)
CROSSREF_BASE = "https://api.crossref.org/works"

# Search configuration
PUBMED_QUERIES = [
    "digital addiction intervention[Title/Abstract]",
    "screen time mental health randomized[Title/Abstract]",
    "social media dopamine reward[Title/Abstract]",
    "CBT smartphone problematic use[Title/Abstract]",
    "internet gaming disorder treatment[Title/Abstract]",
    "digital detox randomized controlled trial[Title/Abstract]",
    "problematic social media use scale[Title/Abstract]",
    "technoference parenting[Title/Abstract]",
]

SEMANTIC_SCHOLAR_QUERIES = [
    "digital detox intervention wellbeing randomized",
    "problematic social media use CBT therapy",
    "smartphone addiction neuroimaging brain",
    "screen time reduction clinical trial",
    "dopamine social media reward loop",
]

# Scoring weights
RECENCY_WEIGHT = 0.35
RELEVANCE_WEIGHT = 0.50
CITATION_WEIGHT = 0.15

# Keywords for relevance scoring
RELEVANCE_KEYWORDS = {
    "high_value": [
        "digital addiction", "screen time", "social media", "smartphone addiction",
        "internet addiction", "problematic use", "technoference", "digital detox",
        "CBT", "cognitive behavioral", "ACT", "acceptance commitment",
        "dopamine", "reward", "habit", "behavioral intervention", "randomized",
        "mindfulness", "FOMO", "internet gaming disorder",
    ],
    "medium_value": [
        "wellbeing", "mental health", "depression", "anxiety", "sleep",
        "adolescent", "young adult", "attention", "concentration", "relapse",
        "motivation", "behavior change", "self-regulation", "impulse control",
    ],
    "low_value": [
        "technology", "mobile", "online", "digital", "app", "notification",
        "media", "device", "user", "usage", "time",
    ],
}

MAX_RESULTS_PER_QUERY = 10
MAX_AGE_YEARS = 6
MIN_COMPOSITE_SCORE = 0.25
REQUEST_DELAY = 0.35  # seconds between API calls (PubMed rate limit: 3/sec)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(SCRIPT_DIR / "knowledge_updater.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Data Classes
# ---------------------------------------------------------------------------

class Paper:
    """Represents a research paper retrieved from any source."""

    def __init__(
        self,
        title: str,
        authors: list[str],
        year: int,
        venue: str,
        abstract: str,
        doi: Optional[str] = None,
        url: Optional[str] = None,
        citation_count: int = 0,
        source: str = "unknown",
    ):
        self.title = title.strip()
        self.authors = authors
        self.year = year
        self.venue = venue.strip() if venue else ""
        self.abstract = abstract.strip() if abstract else ""
        self.doi = doi.strip() if doi else None
        self.url = url.strip() if url else None
        self.citation_count = citation_count
        self.source = source
        self.composite_score: float = 0.0

    @property
    def identifier(self) -> str:
        """Return DOI if available, else URL, else title-year hash."""
        if self.doi:
            return f"doi:{self.doi}"
        if self.url:
            return f"url:{self.url}"
        return f"title:{self.title[:80]}:{self.year}"

    @property
    def hash(self) -> str:
        return hashlib.sha256(self.identifier.encode("utf-8")).hexdigest()

    @property
    def first_author_surname(self) -> str:
        if not self.authors:
            return "Unknown"
        first = self.authors[0]
        parts = first.split()
        return parts[-1] if parts else first

    @property
    def apa_authors(self) -> str:
        """Format authors in APA style (up to 7, then et al.)."""
        if not self.authors:
            return "Unknown"
        formatted = []
        for author in self.authors[:7]:
            parts = author.split()
            if len(parts) >= 2:
                surname = parts[-1]
                initials = " ".join(p[0] + "." for p in parts[:-1])
                formatted.append(f"{surname}, {initials}")
            else:
                formatted.append(author)
        result = ", ".join(formatted)
        if len(self.authors) > 7:
            result += ", ... et al."
        return result

    def to_table_row(self, row_number: int) -> str:
        doi_link = f"https://doi.org/{self.doi}" if self.doi else (self.url or "N/A")
        authors_short = self.first_author_surname
        if len(self.authors) > 1:
            authors_short += " et al."
        return (
            f"| {row_number} | {self.title[:80]} | {authors_short} | {self.year} "
            f"| {self.venue[:40]} | {doi_link} | Auto-added: {datetime.now().strftime('%Y-%m-%d')} |"
        )

    def to_citation_block(self) -> str:
        doi_str = f"https://doi.org/{self.doi}" if self.doi else (self.url or "N/A")
        abstract_excerpt = self.abstract[:300] + "..." if len(self.abstract) > 300 else self.abstract
        return (
            f"\n**Full citation:** {self.apa_authors} ({self.year}). "
            f"{self.title}. *{self.venue}*. {doi_str}\n"
            f"**Abstract excerpt:** {abstract_excerpt}\n"
            f"**Composite relevance score:** {self.composite_score:.3f} "
            f"(citations: {self.citation_count})\n"
        )


# ---------------------------------------------------------------------------
# Deduplication
# ---------------------------------------------------------------------------

def load_seen_hashes() -> set[str]:
    if SEEN_HASHES_PATH.exists():
        try:
            with open(SEEN_HASHES_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                return set(data.get("hashes", []))
        except (json.JSONDecodeError, KeyError):
            logger.warning("Could not read seen_hashes.json — starting fresh")
    return set()


def save_seen_hashes(hashes: set[str]) -> None:
    with open(SEEN_HASHES_PATH, "w", encoding="utf-8") as f:
        json.dump({"hashes": list(hashes), "last_updated": datetime.now().isoformat()}, f, indent=2)


def is_duplicate(paper: Paper, seen_hashes: set[str]) -> bool:
    return paper.hash in seen_hashes


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def score_recency(year: int) -> float:
    """Score from 0.0 to 1.0 based on publication year. Current year = 1.0."""
    current_year = datetime.now().year
    age = current_year - year
    if age < 0:
        return 1.0
    if age > MAX_AGE_YEARS:
        return 0.0
    # Linear decay from 1.0 (age=0) to 0.0 (age=MAX_AGE_YEARS)
    return max(0.0, 1.0 - (age / MAX_AGE_YEARS))


def score_relevance(paper: Paper) -> float:
    """Score from 0.0 to 1.0 based on keyword matches in title + abstract."""
    text = f"{paper.title} {paper.abstract}".lower()

    score = 0.0
    high_weight = 3.0
    medium_weight = 1.5
    low_weight = 0.5
    max_possible = (
        len(RELEVANCE_KEYWORDS["high_value"]) * high_weight +
        len(RELEVANCE_KEYWORDS["medium_value"]) * medium_weight +
        len(RELEVANCE_KEYWORDS["low_value"]) * low_weight
    )

    for keyword in RELEVANCE_KEYWORDS["high_value"]:
        if keyword.lower() in text:
            score += high_weight
    for keyword in RELEVANCE_KEYWORDS["medium_value"]:
        if keyword.lower() in text:
            score += medium_weight
    for keyword in RELEVANCE_KEYWORDS["low_value"]:
        if keyword.lower() in text:
            score += low_weight

    return min(1.0, score / (max_possible * 0.15))  # normalize: hitting 15% of keywords = 1.0


def score_citations(citation_count: int) -> float:
    """Score from 0.0 to 1.0 using log normalization. 100+ citations = 1.0."""
    if citation_count <= 0:
        return 0.0
    import math
    return min(1.0, math.log10(citation_count + 1) / 2.0)  # log10(101) ≈ 2.0


def compute_composite_score(paper: Paper) -> float:
    recency = score_recency(paper.year)
    relevance = score_relevance(paper)
    citations = score_citations(paper.citation_count)
    return (
        RECENCY_WEIGHT * recency +
        RELEVANCE_WEIGHT * relevance +
        CITATION_WEIGHT * citations
    )


# ---------------------------------------------------------------------------
# PubMed Fetcher
# ---------------------------------------------------------------------------

def pubmed_search(query: str, max_results: int = MAX_RESULTS_PER_QUERY) -> list[str]:
    """Search PubMed and return list of PMIDs."""
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": max_results,
        "retmode": "json",
        "sort": "relevance",
        "datetype": "pdat",
        "mindate": str(datetime.now().year - MAX_AGE_YEARS),
        "maxdate": str(datetime.now().year),
    }
    try:
        response = requests.get(PUBMED_ESEARCH, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        pmids = data.get("esearchresult", {}).get("idlist", [])
        logger.info(f"PubMed query '{query[:60]}...' returned {len(pmids)} PMIDs")
        return pmids
    except requests.RequestException as e:
        logger.error(f"PubMed search failed for query '{query[:40]}': {e}")
        return []


def pubmed_fetch_paper(pmid: str) -> Optional[Paper]:
    """Fetch paper details from PubMed by PMID."""
    params = {
        "db": "pubmed",
        "id": pmid,
        "retmode": "xml",
        "rettype": "abstract",
    }
    try:
        time.sleep(REQUEST_DELAY)
        response = requests.get(PUBMED_EFETCH, params=params, timeout=15)
        response.raise_for_status()
        return _parse_pubmed_xml(response.text, pmid)
    except requests.RequestException as e:
        logger.error(f"PubMed fetch failed for PMID {pmid}: {e}")
        return None


def _parse_pubmed_xml(xml_text: str, pmid: str) -> Optional[Paper]:
    """Parse PubMed XML response into a Paper object."""
    try:
        from xml.etree import ElementTree as ET
        root = ET.fromstring(xml_text)
        article = root.find(".//PubmedArticle")
        if article is None:
            return None

        # Title
        title_el = article.find(".//ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        if not title:
            return None

        # Authors
        authors = []
        for author_el in article.findall(".//Author"):
            last = author_el.findtext("LastName", "")
            fore = author_el.findtext("ForeName", "")
            if last:
                authors.append(f"{fore} {last}".strip() if fore else last)

        # Year
        year_el = article.find(".//PubDate/Year")
        medline_year = article.find(".//MedlineDate")
        year_str = ""
        if year_el is not None:
            year_str = year_el.text or ""
        elif medline_year is not None:
            year_str = (medline_year.text or "")[:4]
        try:
            year = int(year_str[:4])
        except (ValueError, TypeError):
            year = datetime.now().year

        # Journal
        journal_el = article.find(".//Journal/Title")
        venue = journal_el.text if journal_el is not None else ""

        # Abstract
        abstract_parts = article.findall(".//AbstractText")
        abstract = " ".join(
            "".join(el.itertext()).strip() for el in abstract_parts
        )

        # DOI
        doi = None
        for id_el in article.findall(".//ArticleId"):
            if id_el.get("IdType") == "doi":
                doi = id_el.text
                break

        url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"

        return Paper(
            title=title,
            authors=authors,
            year=year,
            venue=venue,
            abstract=abstract,
            doi=doi,
            url=url,
            citation_count=0,  # PubMed doesn't provide citation counts
            source="PubMed",
        )
    except Exception as e:
        logger.error(f"Failed to parse PubMed XML for PMID {pmid}: {e}")
        return None


def fetch_pubmed_papers() -> list[Paper]:
    """Run all PubMed queries and return deduplicated Paper list."""
    all_pmids: set[str] = set()
    for query in PUBMED_QUERIES:
        pmids = pubmed_search(query)
        all_pmids.update(pmids)
        time.sleep(REQUEST_DELAY)

    papers = []
    for pmid in all_pmids:
        paper = pubmed_fetch_paper(pmid)
        if paper and paper.year >= (datetime.now().year - MAX_AGE_YEARS):
            papers.append(paper)
        time.sleep(REQUEST_DELAY)

    logger.info(f"PubMed: fetched {len(papers)} papers from {len(all_pmids)} unique PMIDs")
    return papers


# ---------------------------------------------------------------------------
# Semantic Scholar Fetcher
# ---------------------------------------------------------------------------

def fetch_semantic_scholar_papers() -> list[Paper]:
    """Search Semantic Scholar and return Paper list."""
    papers = []
    seen_s2_ids: set[str] = set()

    for query in SEMANTIC_SCHOLAR_QUERIES:
        try:
            params = {
                "query": query,
                "fields": S2_FIELDS,
                "limit": MAX_RESULTS_PER_QUERY,
            }
            response = requests.get(S2_SEARCH, params=params, timeout=15)
            if response.status_code == 429:
                logger.warning("Semantic Scholar rate limit hit — sleeping 10s")
                time.sleep(10)
                response = requests.get(S2_SEARCH, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()

            for item in data.get("data", []):
                s2_id = item.get("paperId", "")
                if s2_id in seen_s2_ids:
                    continue
                seen_s2_ids.add(s2_id)

                title = item.get("title", "").strip()
                if not title:
                    continue

                year = item.get("year") or datetime.now().year
                if year < (datetime.now().year - MAX_AGE_YEARS):
                    continue

                authors = [
                    a.get("name", "") for a in item.get("authors", []) if a.get("name")
                ]
                venue = item.get("venue", "") or ""
                abstract = item.get("abstract", "") or ""
                external_ids = item.get("externalIds", {}) or {}
                doi = external_ids.get("DOI")
                citation_count = item.get("citationCount", 0) or 0
                url = f"https://www.semanticscholar.org/paper/{s2_id}"

                paper = Paper(
                    title=title,
                    authors=authors,
                    year=int(year),
                    venue=venue,
                    abstract=abstract,
                    doi=doi,
                    url=url,
                    citation_count=citation_count,
                    source="SemanticScholar",
                )
                papers.append(paper)

            time.sleep(REQUEST_DELAY * 3)  # S2 is more sensitive to rate limiting

        except requests.RequestException as e:
            logger.error(f"Semantic Scholar query '{query[:40]}' failed: {e}")

    logger.info(f"Semantic Scholar: fetched {len(papers)} papers")
    return papers


# ---------------------------------------------------------------------------
# Knowledge Brain Updater
# ---------------------------------------------------------------------------

def load_knowledge_brain() -> str:
    if not KNOWLEDGE_BRAIN_PATH.exists():
        logger.error(f"SECOND-KNOWLEDGE-BRAIN.md not found at {KNOWLEDGE_BRAIN_PATH}")
        sys.exit(1)
    return KNOWLEDGE_BRAIN_PATH.read_text(encoding="utf-8")


def get_current_row_count(content: str) -> int:
    """Count existing table rows in the Key Research Papers section."""
    # Count markdown table rows (lines starting with | followed by a digit)
    rows = re.findall(r"^\|\s*\d+\s*\|", content, re.MULTILINE)
    return len(rows)


def append_update_to_knowledge_brain(papers: list[Paper], dry_run: bool = False) -> int:
    """Append new papers to SECOND-KNOWLEDGE-BRAIN.md. Returns count of papers added."""
    content = load_knowledge_brain()
    current_row_count = get_current_row_count(content)

    update_section_header = f"\n### [{datetime.now().strftime('%Y-%m-%d')} Automated Update]\n"
    update_section_header += f"*Source: knowledge_updater.py | Papers added: {len(papers)}*\n\n"

    if papers:
        # Build table rows
        table_header = (
            "| # | Title | Authors | Year | Venue | DOI/Link | Relevance |\n"
            "|---|-------|---------|------|-------|----------|-----------|\n"
        )
        table_rows = ""
        citation_blocks = ""
        for i, paper in enumerate(papers, start=current_row_count + 1):
            table_rows += paper.to_table_row(i) + "\n"
            citation_blocks += paper.to_citation_block() + "\n"

        update_block = update_section_header + table_header + table_rows + citation_blocks
    else:
        update_block = update_section_header + "*No new papers met the relevance threshold this run.*\n"

    # Find the Knowledge Update Log section and append after it
    log_section = "## 7. Knowledge Update Log"
    if log_section not in content:
        log_section = "## Knowledge Update Log"

    if log_section in content:
        # Append before the end of the file, after the existing log entries
        insert_position = content.rfind(log_section)
        # Find the end of the last log entry block
        new_content = content + "\n" + update_block
    else:
        new_content = content + "\n\n## 7. Knowledge Update Log\n" + update_block

    if dry_run:
        logger.info("DRY RUN — would append the following to SECOND-KNOWLEDGE-BRAIN.md:")
        print(update_block[:2000])
        return len(papers)

    KNOWLEDGE_BRAIN_PATH.write_text(new_content, encoding="utf-8")
    logger.info(f"Appended {len(papers)} new entries to SECOND-KNOWLEDGE-BRAIN.md")
    return len(papers)


# ---------------------------------------------------------------------------
# Run Log
# ---------------------------------------------------------------------------

def should_run(force: bool = False) -> bool:
    """Check if enough time has passed since last run (7 days minimum)."""
    if force:
        return True
    if not RUN_LOG_PATH.exists():
        return True
    try:
        with open(RUN_LOG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        last_run = datetime.fromisoformat(data.get("last_run", "2000-01-01"))
        days_since = (datetime.now() - last_run).days
        if days_since < 7:
            logger.info(f"Last run was {days_since} days ago — skipping (use --force to override)")
            return False
    except (json.JSONDecodeError, KeyError, ValueError):
        return True
    return True


def save_run_log(papers_added: int) -> None:
    with open(RUN_LOG_PATH, "w", encoding="utf-8") as f:
        json.dump({
            "last_run": datetime.now().isoformat(),
            "papers_added": papers_added,
        }, f, indent=2)


# ---------------------------------------------------------------------------
# Main Pipeline
# ---------------------------------------------------------------------------

def main(dry_run: bool = False, max_results: int = MAX_RESULTS_PER_QUERY, force: bool = False) -> None:
    logger.info("=" * 60)
    logger.info("Knowledge Updater — Skill #229: Digital Detox")
    logger.info(f"Run started: {datetime.now().isoformat()}")
    logger.info("=" * 60)

    if not should_run(force):
        return

    # Load seen hashes
    seen_hashes = load_seen_hashes()
    logger.info(f"Loaded {len(seen_hashes)} previously seen paper hashes")

    # Fetch from all sources
    logger.info("Fetching from PubMed...")
    pubmed_papers = fetch_pubmed_papers()

    logger.info("Fetching from Semantic Scholar...")
    s2_papers = fetch_semantic_scholar_papers()

    all_papers = pubmed_papers + s2_papers
    logger.info(f"Total papers fetched (before deduplication): {len(all_papers)}")

    # Deduplicate
    new_papers = [p for p in all_papers if not is_duplicate(p, seen_hashes)]
    logger.info(f"New papers (after deduplication): {len(new_papers)}")

    # Score
    for paper in new_papers:
        paper.composite_score = compute_composite_score(paper)

    # Filter by minimum score
    qualified = [p for p in new_papers if p.composite_score >= MIN_COMPOSITE_SCORE]
    logger.info(f"Papers meeting minimum score threshold ({MIN_COMPOSITE_SCORE}): {len(qualified)}")

    # Sort by composite score descending
    qualified.sort(key=lambda p: p.composite_score, reverse=True)

    # Take top N
    top_papers = qualified[:max_results]
    logger.info(f"Top {len(top_papers)} papers selected for addition")

    # Append to knowledge brain
    papers_added = append_update_to_knowledge_brain(top_papers, dry_run=dry_run)

    # Update seen hashes (even on dry run, to avoid re-processing)
    if not dry_run:
        new_hashes = {p.hash for p in qualified}
        seen_hashes.update(new_hashes)
        save_seen_hashes(seen_hashes)
        save_run_log(papers_added)

    logger.info(f"Run complete. Papers added: {papers_added}")
    logger.info("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Update SECOND-KNOWLEDGE-BRAIN.md with latest digital addiction research"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print entries without writing to SECOND-KNOWLEDGE-BRAIN.md",
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=MAX_RESULTS_PER_QUERY,
        help=f"Maximum results per query (default: {MAX_RESULTS_PER_QUERY})",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Run even if last run was within 7 days",
    )
    args = parser.parse_args()

    main(dry_run=args.dry_run, max_results=args.max_results, force=args.force)
