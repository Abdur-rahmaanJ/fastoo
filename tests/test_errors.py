import types

import pytest

from fastoo.api.errors import FastooError, ModuleError
from fastoo.api.module import Module
from fastoo.api.verify import verify_module


def make_module(tmp_path, info_content=None):
    if info_content is not None:
        (tmp_path / "info.toml").write_text(info_content)
    return types.SimpleNamespace(
        path=str(tmp_path / "view.py"),
        info_toml_path=str(tmp_path / "info.toml"),
    )


def test_missing_info_toml(tmp_path):
    with pytest.raises(ModuleError, match="should contain info.toml"):
        verify_module(make_module(tmp_path))


def test_missing_base_section(tmp_path):
    with pytest.raises(ModuleError, match=r"section named \[base\]"):
        verify_module(make_module(tmp_path, "[other]\nx = 1\n"))


def test_missing_url_prefix(tmp_path):
    with pytest.raises(ModuleError, match="url_prefix"):
        verify_module(make_module(tmp_path, "[base]\nother = 1\n"))


def test_valid_info_toml(tmp_path):
    info = verify_module(make_module(tmp_path, '[base]\nurl_prefix = "/bing"\n'))
    assert info["base"]["url_prefix"] == "/bing"


def test_render_outside_set_raises(tmp_path):
    (tmp_path / "info.toml").write_text('[base]\nurl_prefix = "/x"\n')
    module = Module(str(tmp_path / "view.py"), render_own_templates=True)
    assert module.request is None
    with pytest.raises(FastooError, match="module.set"):
        module.render_template("index.html", {})


def test_set_blocks_request_scoped(tmp_path):
    (tmp_path / "info.toml").write_text('[base]\nurl_prefix = "/x"\n')
    module = Module(str(tmp_path / "view.py"), render_own_templates=True)
    sentinel = object()
    with module.set(sentinel):
        assert module.request is sentinel
    assert module.request is None
