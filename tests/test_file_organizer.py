from file_organizer import organize_by_extension, main


def test_moves_files_into_extension_folders(tmp_path):
    (tmp_path / "photo.JPG").write_text("img")
    (tmp_path / "notes.txt").write_text("txt")
    (tmp_path / "README").write_text("none")

    moved = organize_by_extension(tmp_path)
    assert "photo.JPG -> jpg/photo.JPG" in moved
    assert "notes.txt -> txt/notes.txt" in moved
    assert "README -> no_extension/README" in moved
    assert (tmp_path / "jpg" / "photo.JPG").exists()
    assert (tmp_path / "no_extension" / "README").exists()


def test_does_not_overwrite_existing_file(tmp_path):
    dest = tmp_path / "pdf"
    dest.mkdir()
    (dest / "doc.pdf").write_text("kept")
    (tmp_path / "doc.pdf").write_text("new")

    moved = organize_by_extension(tmp_path)
    assert moved == ["doc.pdf -> pdf/doc-1.pdf"]
    assert (dest / "doc.pdf").read_text() == "kept"
    assert (dest / "doc-1.pdf").read_text() == "new"


def test_dry_run_creates_nothing(tmp_path):
    (tmp_path / "a.txt").write_text("a")
    moved = organize_by_extension(tmp_path, dry_run=True)
    assert moved == ["[DRY] a.txt -> txt/a.txt"]
    assert (tmp_path / "a.txt").exists()
    assert not (tmp_path / "txt").exists()


def test_skips_dotfiles_unless_requested(tmp_path):
    (tmp_path / ".env").write_text("secret")
    (tmp_path / "ok.md").write_text("ok")

    moved = organize_by_extension(tmp_path)
    assert moved == ["ok.md -> md/ok.md"]
    assert (tmp_path / ".env").exists()

    hidden = organize_by_extension(tmp_path, include_hidden=True)
    assert hidden == [".env -> no_extension/.env"]


def test_invalid_directory_exits_nonzero(capsys):
    assert main(["/definitely/not/a/directory"]) == 1
    assert "not a valid directory" in capsys.readouterr().err
