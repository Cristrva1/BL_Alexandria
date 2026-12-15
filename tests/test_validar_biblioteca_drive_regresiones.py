import json

import pytest

from test_validar_biblioteca_drive import SUB, ficha, library, vb


DATE = "2026-12-09"
RUN = f"grok/{DATE}.md"
BROKEN_ID = "X-1000000000000000000"
VALID_ID = "X-1000000000000000001"


def synthetic_card(fid, **meta):
    return ficha(fid=fid, fuente=f"https://x.com/ejemplo/status/{fid[2:]}", **meta)


def finished_run(*rows):
    return ("estado: terminada\n| id | decision | archivo | nota |\n|---|---|---|---|\n"
            + "".join(f"| {fid} | {decision} | {path} | |\n" for fid, decision, path in rows))


@pytest.mark.parametrize("failure", ["missing", "directory", "invalid_utf8"])
def test_cli_fails_safely_when_private_terms_cannot_be_loaded(tmp_path, capsys, failure):
    private_marker = "MARCADOR_SINTETICO_RESERVADO"
    terms = tmp_path / f"{private_marker}.txt"
    if failure == "directory":
        terms.mkdir()
    elif failure == "invalid_utf8":
        terms.write_bytes(private_marker.encode() + b"\n\xff")
    root = library(tmp_path / "library", [
        synthetic_card(BROKEN_ID, responsable=private_marker),
        synthetic_card(VALID_ID),
    ], {RUN: finished_run((VALID_ID, "nueva", SUB))})
    output = tmp_path / "report.json"

    assert vb.main([str(root), "--corridas-desde", DATE, "--terminos-privados", str(terms),
                    "--json", str(output)]) == 1

    captured = capsys.readouterr()
    raw = output.read_text(encoding="utf-8")
    report = json.loads(raw)
    assert set(report) == {"stats", "errors", "warnings", "to_review", "private_review"}
    assert report["stats"]["fichas"] == 0
    assert len(report["errors"]) == 1
    assert report["errors"][0].startswith("--terminos-privados:")
    assert report["errors"][0] in captured.out
    assert report["warnings"] == report["to_review"] == []
    assert captured.err == ""
    assert private_marker not in captured.out + raw


def test_cli_success_with_readable_private_terms(tmp_path, capsys):
    terms = tmp_path / "terms.txt"
    terms.write_text("\n   VisibleSintetico   \n   ReservadoSintetico\n", encoding="utf-8")
    card = synthetic_card(VALID_ID, _body="VisibleSintetico.\n\n**Notas privadas:**\nReservadoSintetico")
    root = library(tmp_path / "library", [card], {RUN: finished_run((VALID_ID, "nueva", SUB))})
    output = tmp_path / "report.json"

    assert vb.main([str(root), "--corridas-desde", DATE, "--terminos-privados", str(terms),
                    "--json", str(output)]) == 0

    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["errors"] == []
    assert len(report["warnings"]) == 1
    assert "términos privados" in report["warnings"][0]
    assert "ReservadoSintetico" not in report["warnings"][0]
    assert report["to_review"] == []
    assert report["private_review"] == [{
        "run": f"90_Corridas/{RUN}", "id": VALID_ID, "decision": "nueva", "archivo": SUB,
        "estado": "estado: terminada", "valida": True,
    }]
    assert "Fichas a revisar" in capsys.readouterr().out


@pytest.mark.parametrize("broken_card, diagnostic, trailing", [
    pytest.param(synthetic_card(BROKEN_ID, capturado=""), "falta 'capturado'", False, id="capturado"),
    pytest.param(f"## {BROKEN_ID} · Sin bloque\n\nTexto suelto.\n", "falta el bloque ```ficha", False,
                 id="missing-metadata"),
    pytest.param(synthetic_card(BROKEN_ID, _body="**Prompt completo:**\n~~~~text\nBloque sin cerrar."),
                 "bloque de código sin cerrar", True, id="unclosed-prompt"),
])
def test_only_valid_card_is_selected_in_mixed_run(tmp_path, broken_card, diagnostic, trailing):
    valid_card = synthetic_card(VALID_ID, _body="Usa https://github.com/example/tool.")
    cards = [valid_card, broken_card] if trailing else [broken_card, valid_card]
    root = library(tmp_path, cards, {RUN: finished_run((BROKEN_ID, "nueva", SUB), (VALID_ID, "fusion", SUB))})

    report = vb.validate(root, since=DATE)

    assert any(diagnostic in error for error in report.errors)
    assert any("repos en el texto" in warning for warning in report.warnings)
    assert [row["id"] for row in report.to_review] == [VALID_ID]
    assert report.stats["corridas"] == {"nueva": 1, "fusion": 1}


@pytest.mark.parametrize("second_card", [
    pytest.param(synthetic_card(BROKEN_ID), id="complete"),
    pytest.param(f"## {BROKEN_ID} · Copia sin bloque\n\nTexto suelto.\n", id="missing-metadata"),
])
def test_duplicate_id_blocks_both_paths_without_blocking_another_card(tmp_path, second_card):
    other_path = (tmp_path / SUB).with_name("02_Herramientas.md").relative_to(tmp_path).as_posix()
    root = library(tmp_path, [synthetic_card(BROKEN_ID), synthetic_card(VALID_ID)], {
        RUN: finished_run((BROKEN_ID, "nueva", SUB), (BROKEN_ID, "fusion", other_path),
                          (VALID_ID, "nueva", SUB)),
    })
    (root / other_path).write_text("# Herramientas\n\n" + second_card, encoding="utf-8")

    report = vb.validate(root, since=DATE)

    assert any(error.startswith(f"{BROKEN_ID}: ID repetido") for error in report.errors)
    assert [row["id"] for row in report.to_review] == [VALID_ID]


def test_private_content_and_malformed_values_are_not_exported(tmp_path, capsys):
    marker = "DatosSinteticos"
    terms = tmp_path / "terms.txt"
    terms.write_text(marker, encoding="utf8")
    cards = [
        synthetic_card(BROKEN_ID, autor=marker, _body=marker.upper()),
        synthetic_card(VALID_ID, _body="**Notas privadas:**\n" + marker),
        synthetic_card("X-1000000000000000002", responsable=marker, riesgo="otroValor",
                       enlaces=marker, repos=marker).replace("legado:", "otroValor\nlegado:"),
        "## otroValor\n",
    ]
    root = library(tmp_path / "library", cards, {RUN: finished_run(
        (BROKEN_ID, "nueva", SUB), (VALID_ID, "nueva", SUB), ("otroValor", marker, marker))})
    output = tmp_path / "report.json"
    assert vb.main([str(root), "--corridas-desde", DATE, "--terminos-privados", str(terms),
                    "--json", str(output)]) == 1
    captured = capsys.readouterr()
    raw = output.read_text(encoding="utf-8")
    report = json.loads(raw)
    for value in (marker, "otroValor"):
        assert value.lower() not in (captured.out + captured.err + raw).lower()
    assert "PRIV-01" in raw and "2, primera posición" in raw
    assert [row["id"] for row in report["private_review"]] == [BROKEN_ID]
    assert [row["id"] for row in report["to_review"]] == [VALID_ID]
