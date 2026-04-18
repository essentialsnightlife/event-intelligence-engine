import asyncio

from app.services.ocr_service import OCRService


def test_ocr_service_returns_deterministic_text() -> None:
    service = OCRService()

    text = asyncio.run(service.extract_text("./data/sample_posters/mock-poster.png"))

    assert "Mock Poster" in text
    assert "Artist Alpha" in text
