"""Regression checks for the proved score rule and open placement bounds."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

TIER1 = [
    REPO_ROOT / "README.md",
    REPO_ROOT / "PROOF.md",
    REPO_ROOT / "docs" / "RESULTS.md",
    REPO_ROOT / "docs" / "current_headline_results.md",
]

SCOPED_PUBLIC_DOCS = [
    REPO_ROOT / "README.md",
    REPO_ROOT / "PROOF.md",
    REPO_ROOT / "docs" / "RESULTS.md",
    REPO_ROOT / "docs" / "core" / "RECURSIVE_PRIME_WALK.md",
    REPO_ROOT / "docs" / "PRIME_GAP_GENERATOR.md",
    REPO_ROOT / "docs" / "core" / "LEFTMOST_MINIMUM_DIVISOR_RULE.md",
    REPO_ROOT / "docs" / "current_headline_results.md",
    REPO_ROOT / "research" / "04-bounded-compression" / "README.md",
    REPO_ROOT / "research" / "04-bounded-compression" / "docs" / "square_branch_reduction.md",
    REPO_ROOT / "research" / "04-bounded-compression" / "docs" / "square_branch_blocker_acceptance.md",
    REPO_ROOT / "research" / "04-bounded-compression" / "docs" / "prefix_attainment_theorem_target.md",
    REPO_ROOT / "research" / "04-bounded-compression" / "docs" / "findings" / "README.md",
    REPO_ROOT / "research" / "00-index" / "continuity" / "ACTIVE_TARGET.md",
    REPO_ROOT / "research" / "00-index" / "continuity" / "START_HERE.md",
]

def normalized(path):
    return " ".join(path.read_text(encoding="utf-8").lower().split())


def test_status_in_public_documents():
    for path in SCOPED_PUBLIC_DOCS:
        text = normalized(path).replace("**", "")
        assert "bounded compression" in text and "prime-square proximity" in text, path
        assert "remain open" in text, path
        for phrase in (
            "universal bounded compression is proved",
            "universal bounded compression holds",
            "square branch is proved",
            "prime-square proximity theorem closes",
            "the bounded walker is backed by a proved theorem",
        ):
            assert phrase not in text, (path, phrase)


def test_public_summaries_distinguish_fixed_and_growing_cutoffs():
    for path in TIER1:
        text = normalized(path)
        assert "134" in text and "128" in text, path
        assert "finite" in text and "c(q)" in text, path
        assert "maximizer" in text, path


def test_proof_dependencies():
    proof = normalized(REPO_ROOT / "PROOF.md")
    headline, rest = proof.split("## downstream riemann-hypothesis reading", 1)
    assert "no finite base" in headline
    assert "universal bounded compression and prime-square proximity remain open" in headline
    assert "raw gap" in rest.split("## what this proof establishes", 1)[0]
    earlier = proof.split("## earlier integers", 1)[1].split("## supplementary comparisons", 1)[0]
    for phrase in ("short divisor-average lemma", "strict convexity", "1-b(k,w)", "w < 2k"):
        assert phrase in earlier
    for phrase in ("595,339", "53,258", "542,081", "1,099", "134", "1589", "83^2 - 2"):
        assert phrase in proof
    status = proof.split("## document status", 1)[1]
    assert "maximizer theorem" in status and "next-prime theorem" in status
    assert "withdrawn" in status and "prime-square proximity" in status


def test_conditional_lean_mirror_is_labeled():
    notes = normalized(REPO_ROOT / "docs/proof-enhancements/lean-readiness.md")
    for hypothesis in ("EarlierSideClosed", "SquareBranchCapacityContra",
                       "AnalyticUBCClosure", "ResidualK128Holds"):
        assert hypothesis.lower() in notes


def test_website_separates_statuses():
    for name in ("index.html", "about.html", "laws.html", "glossary.html"):
        page = normalized(REPO_ROOT / "website" / name)
        assert "bounded compression" in page and "open" in page, name
        assert "three universal pillars" not in page, name
        assert "proved bound on selected-witness offset" not in page, name
