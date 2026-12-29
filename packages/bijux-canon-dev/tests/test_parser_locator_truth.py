"""Coverage and drift checks for independent parser locator truth."""

from __future__ import annotations

from copy import deepcopy
import hashlib
from pathlib import Path

import pytest

from bijux_canon_dev.corpus.parser_locator_truth import (
    PDF_EXTRACTOR,
    load_truth,
    qualify_pdf_extraction,
    truth_identity,
    validate_truth,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
PORTFOLIO_ROOT = REPO_ROOT / "examples/document-formats"
TRUTH_PATH = PORTFOLIO_ROOT / "locator-truth.jsonl"


def _records() -> list[dict[str, object]]:
    return load_truth(TRUTH_PATH)


def _validate(records: list[dict[str, object]]) -> dict[str, object]:
    return validate_truth(
        records,
        portfolio_path=PORTFOLIO_ROOT / "sources.jsonl",
        output_root=PORTFOLIO_ROOT,
        lock_path=PORTFOLIO_ROOT / "corpus.lock.json",
    )


def _reidentify(record: dict[str, object]) -> None:
    record["truth_identity_sha256"] = truth_identity(record)


def test_real_truth_covers_every_required_source_and_role() -> None:
    records = _records()
    result = _validate(records)
    assert result == {
        "lock_identity_sha256": (
            "9a0b63f5222b44bb571e8c2ed95b0a1b2abb1e508ac0d6e2ff5aae2fba6366c9"
        ),
        "record_count": 34,
        "source_count": 7,
        "truth_set_sha256": (
            "b8b8a20a382311044124761cb9cf752350ab2f7acb1b05f943e1f5dfea2aaa40"
        ),
    }
    assert len({record["truth_id"] for record in records}) == 34


def test_truth_validation_is_restart_stable() -> None:
    records = _records()
    assert _validate(records) == _validate(load_truth(TRUTH_PATH))


def test_exact_text_hash_drift_is_rejected() -> None:
    records = deepcopy(_records())
    record = next(item for item in records if item["format_id"] == "markdown")
    record["exact_text"] = f"{record['exact_text']} changed"
    _reidentify(record)
    with pytest.raises(RuntimeError, match="exact-text hash mismatch"):
        _validate(records)


def test_resolvable_locator_drift_is_rejected() -> None:
    records = deepcopy(_records())
    record = next(
        item
        for item in records
        if item["parser_source_id"] == "parser-text-real"
        and item["block_role"] == "list-item"
    )
    record["locator"] = {"line_end": 74, "line_start": 74}
    _reidentify(record)
    with pytest.raises(RuntimeError, match="does not resolve exact text"):
        _validate(records)


def test_missing_required_semantic_role_is_rejected() -> None:
    records = [
        record
        for record in _records()
        if record["truth_id"] != "parser-docx-real::table-cell"
    ]
    with pytest.raises(RuntimeError, match="role coverage mismatch"):
        _validate(records)


def test_pdf_truth_is_page_and_extractor_bound() -> None:
    records = _records()
    pdf_records = [record for record in records if record["format_id"] == "pdf-digital"]
    assert {record["block_role"] for record in pdf_records} == {
        "title",
        "abstract",
        "section-heading",
        "body-paragraph",
        "reference",
    }
    for record in pdf_records:
        locator = record["locator"]
        assert isinstance(locator, dict)
        assert locator["extractor"] == PDF_EXTRACTOR


def test_ocr_truth_is_typed_refusal_without_invented_text() -> None:
    record = next(item for item in _records() if item["format_id"] == "ocr-required")
    assert record["expected_outcome"] == "ocr-required"
    assert record["exact_text"] is None
    assert record["exact_text_sha256"] is None
    assert record["locator"] == {
        "height": 3648,
        "unit": "pixel",
        "width": 4886,
        "x": 0,
        "y": 0,
    }


def test_pdf_qualification_retains_independent_reviewed_text() -> None:
    records = deepcopy(_records())
    record = next(item for item in records if item["format_id"] == "pdf-digital")
    qualification = record["extraction_qualification"]
    assert isinstance(qualification, dict)
    qualification["reviewed_exact_text"] = "different scientific claim"
    _reidentify(record)
    with pytest.raises(RuntimeError, match="PDF reviewed text drift"):
        _validate(records)


def test_pdf_qualification_cannot_be_omitted() -> None:
    records = deepcopy(_records())
    record = next(item for item in records if item["format_id"] == "pdf-digital")
    del record["extraction_qualification"]
    _reidentify(record)
    with pytest.raises(RuntimeError, match="PDF extraction qualification is missing"):
        _validate(records)


def _pdf_extraction_record() -> dict[str, object]:
    page = "Heading\nReviewed text\nEnding"
    record: dict[str, object] = {
        "format_id": "pdf-digital",
        "exact_text": "Reviewed text",
        "exact_text_sha256": hashlib.sha256(b"Reviewed text").hexdigest(),
        "reviewed_on": "2026-08-21",
        "extraction_qualification": {
            "reviewed_exact_text": "Reviewed text",
            "reviewed_exact_text_sha256": hashlib.sha256(b"Reviewed text").hexdigest(),
            "qualified_on": "2026-11-15",
        },
        "locator": {
            "extractor": "pypdf-7.0.0-page-extract-text",
            "page_number": 1,
            "page_text_sha256": hashlib.sha256(page.encode()).hexdigest(),
            "text_start": 8,
            "text_end": 21,
        },
    }
    _reidentify(record)
    return record


def test_pdf_requalification_preserves_original_review_and_extraction() -> None:
    record = _pdf_extraction_record()
    original = deepcopy(record)
    result = qualify_pdf_extraction(
        record,
        previous_page_text="Heading\nReviewed text\nEnding",
        page_text="Heading\nReviewed  text\nEnding",
        qualified_on="2026-12-28",
    )
    assert record == original
    assert result["reviewed_on"] == original["reviewed_on"]
    qualification = result["extraction_qualification"]
    assert qualification["reviewed_exact_text"] == "Reviewed text"
    assert qualification["previous_extraction"] == original
    assert result["exact_text"] == "Reviewed  text"
    assert result["locator"]["text_start"] == 8
    assert result["locator"]["text_end"] == 22
    assert result["truth_identity_sha256"] == truth_identity(result)


@pytest.mark.parametrize(
    "page_text",
    ["Heading\nAltered text\nEnding", "Changed\nReviewed text\nEnding"],
)
def test_pdf_requalification_refuses_non_whitespace_page_changes(
    page_text: str,
) -> None:
    with pytest.raises(RuntimeError, match="whitespace-only"):
        qualify_pdf_extraction(
            _pdf_extraction_record(),
            previous_page_text="Heading\nReviewed text\nEnding",
            page_text=page_text,
            qualified_on="2026-12-28",
        )


def test_pdf_requalification_refuses_unverified_previous_page() -> None:
    with pytest.raises(RuntimeError, match="previous PDF extraction identity"):
        qualify_pdf_extraction(
            _pdf_extraction_record(),
            previous_page_text="Forged\nReviewed text\nEnding",
            page_text="Heading\nReviewed  text\nEnding",
            qualified_on="2026-12-28",
        )


def test_pdf_requalification_preserves_repeated_text_character_position() -> None:
    record = _pdf_extraction_record()
    previous = "Reviewed text\nReviewed text"
    record["locator"] = {
        "extractor": "pypdf-7.0.0-page-extract-text",
        "page_number": 1,
        "page_text_sha256": hashlib.sha256(previous.encode()).hexdigest(),
        "text_start": 14,
        "text_end": 27,
    }
    _reidentify(record)
    result = qualify_pdf_extraction(
        record,
        previous_page_text=previous,
        page_text="Reviewed  text\nReviewed  text",
        qualified_on="2026-12-29",
    )
    assert result["locator"]["text_start"] == 15
    assert result["locator"]["text_end"] == 29
