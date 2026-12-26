"""Integration tests for the legacy api."""
from __future__ import annotations

from flake8.api import legacy


def test_legacy_api(tmpdir):
    """A basic end-to-end test for the legacy api reporting errors."""
    with tmpdir.as_cwd():
        t_py = tmpdir.join("t.py")
        t_py.write("import os  # unused import\n")

        style_guide = legacy.get_style_guide()
        report = style_guide.check_files([t_py.strpath])
        assert report.total_errors == 1


def test_legacy_api_multiple_files_preserves_options(tmp_path):
    """Options passed to get_style_guide apply under parallel checking."""
    line = 'x = "' + ("a" * 78) + '"\n'  # 84 chars: > 79, <= 88
    f1 = tmp_path / "f1.py"
    f2 = tmp_path / "f2.py"
    f1.write_text(line)
    f2.write_text(line)

    style_guide = legacy.get_style_guide(max_line_length=88)
    report = style_guide.check_files([str(f1), str(f2)])
    assert report.total_errors == 0
