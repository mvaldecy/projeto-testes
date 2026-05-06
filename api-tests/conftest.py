import pytest
from pathlib import Path


PUSH_STATE = "window.history.pushState({}, null, unescape(url.href))"
SAFE_PUSH_STATE = "try { window.history.pushState({}, null, url.href) } catch (e) {}"


def _patch_html_report(config):
    report_path = Path(getattr(config.option, "htmlpath", "report.html"))
    if not report_path.exists():
        return

    content = report_path.read_text(encoding="utf-8")
    report_path.write_text(content.replace(PUSH_STATE, SAFE_PUSH_STATE), encoding="utf-8")


def _scenario_from_item(item):
    doc = getattr(item.function, "__doc__", None)
    return " ".join(doc.split()) if doc else item.name


def pytest_html_report_title(report):
    report.title = "API Tests — Petstore"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.nodeid = _scenario_from_item(item)


@pytest.hookimpl(trylast=True)
def pytest_unconfigure(config):
    _patch_html_report(config)




