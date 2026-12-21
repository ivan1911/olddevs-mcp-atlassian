"""Tests for project dependency declarations."""

import re
from pathlib import Path


def test_fastmcp_minimum_version_supports_http_transport_and_dcr() -> None:
    """Keep the FastMCP floor at the tested HTTP transport/DCR release."""
    pyproject = Path("pyproject.toml").read_text()

    requirement = re.search(r'"fastmcp(?P<specifiers>[^\"]+)"', pyproject)
    assert requirement is not None

    lower_bound = re.search(
        r"(?:^|,)\s*>=\s*(?P<version>\d+(?:\.\d+)*)",
        requirement.group("specifiers"),
    )
    assert lower_bound is not None

    minimum_version = tuple(
        int(part) for part in lower_bound.group("version").split(".")
    )
    assert minimum_version >= (3, 4, 4)


def test_starlette_minimum_version_includes_host_header_fix() -> None:
    """Ensure Starlette includes the fixed Host header parsing behavior."""
    pyproject = Path("pyproject.toml").read_text()

    requirement = re.search(r'"starlette(?P<specifiers>[^\"]+)"', pyproject)
    assert requirement is not None

    lower_bound = re.search(
        r"(?:^|,)\s*>=\s*(?P<version>\d+(?:\.\d+)*)",
        requirement.group("specifiers"),
    )
    assert lower_bound is not None

    minimum_version = tuple(
        int(part) for part in lower_bound.group("version").split(".")
    )
    assert minimum_version >= (1, 0, 1)


def test_md2conf_markdown_to_html_import_contract() -> None:
    """Guard the md2conf import path used by the Confluence preprocessor.

    ``markdown-to-confluence`` 0.6.7 stopped re-exporting ``markdown_to_html``
    from ``md2conf.converter``, but the function lives in ``md2conf.markdown``
    in every 0.6.x release. Importing it from there keeps the whole declared
    range ``>=0.6.0,<0.7.0`` working, and this test fails loudly if a future
    release moves it again.
    """
    from md2conf.markdown import markdown_to_html

    assert markdown_to_html("# hi").strip() == "<h1>hi</h1>"


def test_atlassian_python_api_is_pinned_before_server_dc_breaking_release() -> None:
    """Keep Confluence Server/DC compatible with the v4 URL layout."""
    pyproject = Path("pyproject.toml").read_text()

    requirement = re.search(r'"atlassian-python-api(?P<specifiers>[^\"]+)"', pyproject)
    assert requirement is not None
    assert "<5.0.0" in requirement.group("specifiers")
