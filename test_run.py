import os
import sys

import run


def test_convert_pdfs_to_markdown_recurses_directories(tmp_path, monkeypatch):
    input_dir = tmp_path / "input"
    output_dir = tmp_path / "output"
    nested_dir = input_dir / "nested"
    nested_dir.mkdir(parents=True)

    top_level_pdf = input_dir / "top.pdf"
    nested_pdf = nested_dir / "child.PDF"
    ignored_file = nested_dir / "notes.txt"

    top_level_pdf.write_bytes(b"%PDF-top")
    nested_pdf.write_bytes(b"%PDF-child")
    ignored_file.write_text("ignore me", encoding="utf-8")

    commands = []

    def fake_run(command, check):
        commands.append((command, check))

    monkeypatch.setattr(run.subprocess, "run", fake_run)

    run.convert_pdfs_to_markdown(os.fspath(input_dir), os.fspath(output_dir))

    assert commands == [
        (
            [
                sys.executable,
                "-m",
                "markitdown",
                os.fspath(top_level_pdf),
                "-o",
                os.fspath(output_dir / "top.md"),
            ],
            True,
        ),
        (
            [
                sys.executable,
                "-m",
                "markitdown",
                os.fspath(nested_pdf),
                "-o",
                os.fspath(output_dir / "nested" / "child.md"),
            ],
            True,
        ),
    ]

    assert (output_dir / "nested").is_dir()