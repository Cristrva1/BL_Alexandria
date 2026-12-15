"""Ampliación aprobada el 2026-11-16: cada alta por lotes está completa y verificada."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = sorted((ROOT / "curation/expansion-2026-11-16").glob("p*.json"))


def _retired_ids():
    """Retiros aprobados con entrada en el registro (p. ej. torchtune, 2026-12-05), por id."""
    return {r["id"]: r for r in json.loads((ROOT / "data/retired.json").read_text(encoding="utf8"))["repos"]}


def _load():
    compact = json.loads((ROOT / "INDICE_IA.json").read_text(encoding="utf8"))
    detail = json.loads((ROOT / "INDICE_IA.detalle.json").read_text(encoding="utf8"))["repos"]
    return {r["id"]: r for r in compact["repos"]}, detail


def test_every_batch_entry_is_catalogued_with_four_sections_and_sources():
    repos, detail = _load()
    retired = {r["github_id"] for r in json.loads((ROOT / "data/retired.json").read_text(encoding="utf8"))["repos"]}
    retired_ids = _retired_ids()
    seen = set()
    for spec_file in SPECS:
        spec = json.loads(spec_file.read_text(encoding="utf8"))
        for s in spec["repos"]:
            rid = s["id"]
            assert rid not in seen, rid
            seen.add(rid)
            if rid in retired_ids:
                assert retired_ids[rid]["gh"].lower() == s["gh"].lower(), rid
                assert rid not in repos and rid not in detail, rid
                continue
            repo, d = repos[rid], detail[rid]
            assert repo["github_id"] not in retired, rid
            if rid == "camoufox":
                assert repo["gh"] == "daijro/camoucat" and repo["github_id"] == 834082440
                assert d["descripcion_github"]["previous_name_with_owner"] == s["gh"] == "daijro/camoufox"
                assert d["editorial_review"]["previous_source_blob_sha"] == "0753d07ebccd7fe526a0ad8a4fc4cb4b7ba78846"
            else:
                assert repo["gh"].lower() == s["gh"].lower(), rid
            assert (repo["cat"], repo["sub"]) == (s["cat"], s["sub"]), rid
            for field in ("que_es", "que_hace", "como_lo_hace", "descripcion_fuentes", "editorial_review", "practical_examples", "first_try"):
                assert d.get(field), (rid, field)
            assert 3 <= len(d["combina_con"]) <= 6, rid
            assert d["descripcion_revision"]["installation_tested"] is False, rid
            assert d["descripcion_github"]["archived"] is False, rid
            assert d["sources"]["collection"] == "catalog-expansion-2026-11-16", rid
            if s.get("caveat"):
                assert s["caveat"] in d["limits"], rid


def test_alternative_groups_are_symmetric_and_not_combined():
    repos, detail = _load()
    retired_ids = _retired_ids()
    for spec_file in SPECS:
        for group in json.loads(spec_file.read_text(encoding="utf8")).get("alt_groups", []):
            group = [i for i in group if i not in retired_ids]
            for left in group:
                for right in group:
                    if left != right:
                        assert right in repos[left]["alt"], (left, right)
                        assert right not in {c["id"] for c in detail[left]["combina_con"]}, (left, right)
