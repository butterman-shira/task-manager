from app.activity_log import ActivityLog


def test_log_is_read_and_bad_lines_are_skipped(tmp_path):
    log_file = tmp_path / "requests.log"
    log_file.write_text(
        "2026-12-28 19:05:10,123 | anonymous | GET | /projects | 401\n"
        "this line is broken\n"
        "2026-12-28 19:05:31,456 | manager1 | GET | /projects | 200\n",
        encoding="utf-8",
    )
    log = ActivityLog(log_file)

    assert len(log) == 2
    assert [entry["user"] for entry in log] == ["anonymous", "manager1"]