"""Pytest fixtures dedicated to Pango web tests (no Appium dependency)."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.fixture(scope="session")
def pango_settings() -> dict[str, str]:
    """Centralized runtime settings for the Pango suite."""
    return {
        "url": os.getenv("PANGO_URL", "http://localhost:5000"),
        "username": os.getenv("PANGO_USERNAME", "admin"),
        "password": os.getenv("PANGO_PASSWORD", "password"),
        "headless": os.getenv("HEADLESS", "true").lower(),
    }


@pytest.fixture(scope="class")
def browser(request, pango_settings):
    """Create a dedicated Chrome WebDriver session for Pango tests only."""
    options = Options()
    if pango_settings["headless"] == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(0)
    driver.get(pango_settings["url"])

    request.cls.driver = driver
    request.cls.username = pango_settings["username"]
    request.cls.password = pango_settings["password"]
    yield
    driver.quit()
