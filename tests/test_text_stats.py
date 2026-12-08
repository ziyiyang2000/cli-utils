from text_stats import compute_stats, main


def test_counts_lines_words_characters():
    stats = compute_stats("one two\nthree\n")
    assert stats == {"lines": 2, "words": 3, "characters": 14}


def test_missing_file_exits_nonzero(capsys):
    assert main(["/no/such/file.txt"]) == 1
    assert "not found" in capsys.readouterr().err


def test_invalid_utf8_is_rejected(tmp_path, capsys):
    path = tmp_path / "bad.txt"
    path.write_bytes(b"hello\xffworld\n")
    assert main([str(path)]) == 1
    assert "not valid UTF-8" in capsys.readouterr().err


def test_prints_stats(tmp_path, capsys):
    path = tmp_path / "note.txt"
    path.write_text("hello world\n", encoding="utf-8")
    assert main([str(path)]) == 0
    out = capsys.readouterr().out
    assert "Lines: 1" in out
    assert "Words: 2" in out
    assert "Characters: 12" in out
