from manuscript.config import Settings


def test_reads_environment(monkeypatch):
    monkeypatch.setenv("POSTGRES_DB", "testdb")
    monkeypatch.setenv("POSTGRES_PASSWORD", "s3cret")
    s = Settings(_env_file=None)
    assert s.postgres_db == "testdb"
    assert "testdb" in s.database_url


def test_secrets_not_in_repr(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "sk-should-not-leak")
    s = Settings(_env_file=None)
    assert "sk-should-not-leak" not in repr(s)
