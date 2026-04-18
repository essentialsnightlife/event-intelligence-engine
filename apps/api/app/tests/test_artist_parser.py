from app.services.artist_parser import ArtistParser


def test_artist_parser_extracts_artists_from_mocked_ocr_text() -> None:
    parser = ArtistParser()
    ocr_text = "\n".join(
        [
            "Friday 12 July 2026",
            "Electric Brixton, London",
            "Artist Alpha",
            "Artist Beta",
            "Special Guest Gamma",
        ]
    )

    artists = parser.parse(ocr_text)

    assert artists == ["Artist Alpha", "Artist Beta", "Special Guest Gamma"]
