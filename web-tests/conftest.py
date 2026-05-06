import os
import shutil
import tempfile
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def make_driver():
    options = Options()
    chrome_bin = os.getenv("CHROME_BIN") or os.getenv("CHROME_PATH")
    if chrome_bin:
        options.binary_location = chrome_bin
    if os.getenv("HEADLESS", "true").lower() != "false":
        options.add_argument("--headless=new")
    profile_dir = tempfile.mkdtemp(prefix="chrome-profile-")
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--remote-debugging-port=0")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.profile_dir = profile_dir
    driver.set_page_load_timeout(60)
    driver.implicitly_wait(0)
    return driver


@pytest.fixture
def driver():
    d = make_driver()
    try:
        yield d
    finally:
        profile_dir = getattr(d, "profile_dir", None)
        d.quit()
        if profile_dir:
            shutil.rmtree(profile_dir, ignore_errors=True)


@pytest.fixture
def fresh_driver():
    d = make_driver()
    try:
        yield d
    finally:
        profile_dir = getattr(d, "profile_dir", None)
        d.quit()
        if profile_dir:
            shutil.rmtree(profile_dir, ignore_errors=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver") or item.funcargs.get("fresh_driver")
    if not browser:
        return

    screenshots_dir = Path("screenshots")
    screenshots_dir.mkdir(exist_ok=True)
    browser.save_screenshot(str(screenshots_dir / f"{item.name}.png"))
