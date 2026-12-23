import main


def test_words_are_listed_once_in_story_order():
    assert main.find_words("<noun> <name> <noun> <time of day>") == ["<noun>", "<name>", "<time of day>"]


def test_every_repeat_is_replaced():
    assert main.fill("<name> saw <name>.", {"<name>": "Ada"}) == "Ada saw Ada."


def test_runs_from_another_folder(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.input", lambda prompt: "X")
    main.main()
    out = capsys.readouterr().out
    assert "Once upon a time in a X land" in out
    assert "<" not in out
