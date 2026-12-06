import os

import click
import pytest


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="Requires FIFO support")
def test_lazyfile_fifo_does_not_open_early(tmp_path, monkeypatch):
    fifo = tmp_path / "test_fifo"
    os.mkfifo(fifo)

    def fail_open(*args, **kwargs):
        pytest.fail("FIFO should not be opened during lazy file construction")

    monkeypatch.setattr("builtins.open", fail_open)

    lazy_file = click.utils._LazyFile(fifo, mode="r")

    assert lazy_file._f is None
    assert lazy_file.name == str(fifo)


def test_lazyfile_regular_file_still_opens_early(tmp_path, monkeypatch):
    path = tmp_path / "test_file"
    path.write_text("content")

    real_open = open
    opened = []

    def track_open(*args, **kwargs):
        opened.append(args[0])
        return real_open(*args, **kwargs)

    monkeypatch.setattr("builtins.open", track_open)

    lazy_file = click.utils._LazyFile(path, mode="r")

    assert opened == [path]
    assert lazy_file._f is None
