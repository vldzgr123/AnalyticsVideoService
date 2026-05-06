from __future__ import annotations

from pathlib import Path

from analytics_video_service.cli import run


HEADER = "title,ctr,retention_rate,views,likes,avg_watch_time"


def write_csv(path: Path, rows: list[str]) -> None:
    path.write_text("\n".join([HEADER, *rows]), encoding="utf-8")


def test_clickbait_report_uses_all_files_and_sorts_by_ctr(
    tmp_path: Path, capsys
) -> None:
    first_file = tmp_path / "stats1.csv"
    second_file = tmp_path / "stats2.csv"
    write_csv(
        first_file,
        [
            "Обычный ролик,9.5,82,31500,890,8.9",
            "Кликбейт на 22 процента,22.5,28,128700,3150,3.1",
            "Лучший кликбейт,25.0,22,254000,8900,2.5",
        ],
    )
    write_csv(
        second_file,
        [
            "Средний кликбейт,20.5,32,95400,2870,3.6",
            "Высокое удержание,24.0,41,187500,5210,2.3",
            "Кликбейт на 24 процента,24.0,21,187500,5210,2.3",
        ],
    )

    exit_code = run(
        ["--files", str(first_file), str(second_file), "--report", "clickbait"]
    )

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "title" in captured.out
    assert "ctr" in captured.out
    assert "retention_rate" in captured.out
    assert "Обычный ролик" not in captured.out
    assert "Высокое удержание" not in captured.out

    assert captured.out.index("Лучший кликбейт") < captured.out.index(
        "Кликбейт на 24 процента"
    )
    assert captured.out.index("Кликбейт на 24 процента") < captured.out.index(
        "Кликбейт на 22 процента"
    )
    assert captured.out.index("Кликбейт на 22 процента") < captured.out.index(
        "Средний кликбейт"
    )


def test_clickbait_report_uses_strict_thresholds(tmp_path: Path, capsys) -> None:
    stats_file = tmp_path / "stats.csv"
    write_csv(
        stats_file,
        [
            "CTR ровно 15,15,20,1000,100,2.0",
            "Удержание ровно 40,16,40,1000,100,2.0",
            "Подходит под отчет,16,39.9,1000,100,2.0",
        ],
    )

    exit_code = run(["--files", str(stats_file), "--report", "clickbait"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Подходит под отчет" in captured.out
    assert "CTR ровно 15" not in captured.out
    assert "Удержание ровно 40" not in captured.out


def test_unknown_report_returns_error(capsys) -> None:
    exit_code = run(["--files", "stats1.csv", "--report", "unknown"])

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Unknown report 'unknown'" in captured.err


def test_missing_file_returns_error(capsys) -> None:
    exit_code = run(["--files", "missing.csv", "--report", "clickbait"])

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "File not found" in captured.err
