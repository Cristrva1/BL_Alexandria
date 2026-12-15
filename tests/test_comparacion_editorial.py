"""La comparación editorial del lote de noviembre debe sobrevivir a la reaplicación de sus fuentes."""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BATCH = "drive-2026-11-22"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))["repos"]


def test_summary_definition_and_function_do_not_repeat():
    detail = read("INDICE_IA.detalle.json")
    for entry in read("INDICE_IA.json"):
        if entry["cat"] <= 0 or entry.get("alias_of"):
            continue
        rid = entry["id"]
        card = detail[rid]
        assert not (entry["one"].strip() == card.get("que_es", "").strip() == card.get("que_hace", "").strip()), rid


def test_editorial_comparison_preserves_sources_and_unverified_status():
    detail = read("INDICE_IA.detalle.json")
    sections = read(f"curation/descripciones-4s/48-altas-{BATCH}.json")
    revised = [item for item in read(f"curation/altas/{BATCH}.json") if item.get("que_es")]
    assert len(revised) == 36
    for spec in revised:
        rid = spec["id"]
        card = detail[rid]
        assert len({spec["one"], card["que_es"], card["que_hace"]}) == 3, rid
        for field in ("que_es", "que_hace"):
            assert card[field] == sections[rid][field] == spec[field], rid
        # Una revisión posterior puede ampliar la bibliografía, como en Astryx.
        assert sections[rid]["fuentes"] and set(sections[rid]["fuentes"]) <= set(card["descripcion_fuentes"]), rid
        assert card["descripcion_revision"]["installation_tested"] is False
        assert card["editorial_review"]["note"] in card["limits"], rid
        assert card["avoid_if"] == spec["avoid"], rid
        assert card["first_try"]["execution"] == "proposed_not_executed"
        assert [card["first_try"]["action"], card["first_try"]["success"]] == spec["try"], rid
    for field in ("choose_if", "avoid_if"):
        conditions = [detail[item["id"]][field] for item in revised]
        assert all(condition.strip() for condition in conditions)
        assert len(set(conditions)) == len(revised)
