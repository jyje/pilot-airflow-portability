from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


def test_git_sync_copy_matches_the_airflow_baseline() -> None:
    """The cluster's git-sync reads src/dags until its setting is changed."""
    copy = SOURCE / "dags" / "portability.py"

    assert copy.read_bytes() == (SOURCE / "engines/airflow/portability.py").read_bytes()
    assert [path.name for path in copy.parent.glob("*.*")] == [copy.name]
