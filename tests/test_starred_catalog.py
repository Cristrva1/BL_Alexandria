"""The dated stars snapshot must resolve to stable, distinct catalog identities."""

import json
from pathlib import Path

from repo_intelligence.core.catalog import load_catalog
from repo_intelligence.guides.render import _local_ids

ROOT = Path(__file__).resolve().parents[1]


def test_verified_stars_resolve_to_their_github_identity():
    snapshot_path = sorted((ROOT / "reports").glob("github-stars-*.json"))[-1]
    snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    catalog = load_catalog(ROOT)
    retired = {r["id"]: r for r in json.loads((ROOT / "data/retired.json").read_text(encoding="utf-8"))["repos"]}
    assert len(snapshot["stars"]) == snapshot["count"]
    assert len({star["github_id"] for star in snapshot["stars"]}) == snapshot["count"]
    for star in snapshot["stars"]:
        if star["catalog_id"] in retired:
            # Removed on purpose after review; the ledger keeps the same GitHub identity.
            assert retired[star["catalog_id"]]["github_id"] == star["github_id"]
            continue
        repo = catalog.get(star["catalog_id"])
        assert repo is not None, star["full_name"]
        assert repo["github_id"] == star["github_id"]
        if repo["gh"].lower() != star["full_name"].lower():
            # A transfer after the snapshot keeps the GitHub id and must be recorded with its evidence.
            github, review = repo.get("descripcion_github") or {}, repo["editorial_review"]
            assert star["full_name"].lower() == (github.get("previous_name_with_owner") or "").lower(), star["full_name"]
            assert repo["gh"].lower() == github["name_with_owner"].lower(), star["full_name"]
            assert min(github["checked_at"], review["checked_at"]) > snapshot["checked_at"], star["full_name"]
            assert f"github.com/{star['full_name'].lower()}/" in (review.get("previous_source") or "").lower(), star["full_name"]
        assert repo["starred_by"] == snapshot["user"]


def test_catalog_does_not_duplicate_or_conflate_github_repositories():
    catalog = load_catalog(ROOT)
    github = [repo for repo in catalog.repos if repo.get("gh") and not repo.get("alias_of")]
    assert len({repo["gh"].lower() for repo in github}) == len(github)
    assert len({repo["github_id"] for repo in github}) == len(github)
    assert catalog.get("manim")["github_id"] != catalog.get("manim-community")["github_id"]
    retired = {r["id"]: r for r in json.loads((ROOT / "data/retired.json").read_text(encoding="utf-8"))["repos"]}
    assert catalog.get("opencode")["github_id"] != retired["opencode-legacy"]["github_id"]


def test_new_star_cards_keep_verifiable_source_provenance():
    snapshot_path = sorted((ROOT / "reports").glob("github-stars-*.json"))[-1]
    snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    catalog = load_catalog(ROOT)
    retired = {r["id"] for r in json.loads((ROOT / "data/retired.json").read_text(encoding="utf-8"))["repos"]}
    for repo_id in snapshot["added_ids"]:
        if repo_id in retired:
            continue
        repo = catalog.get(repo_id)
        assert repo["sources"]["readme_blob_sha"]
        assert repo["sources"]["root_tree_sha"]
        assert repo["how"] and repo["install"] and repo["limits"]
        assert repo["lib"] is False


def test_local_inventory_skips_missing_registered_directories(tmp_path):
    present = tmp_path / "present"
    present.mkdir()
    assert _local_ids([
        {"id": "present", "name": "Present", "path": str(present)},
        {"id": "gone", "name": "Gone", "path": str(tmp_path / "gone")},
    ]) == {"present"}
