import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,720")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver

    driver.quit()


def test_homepage_loads(browser, live_server):
    browser.get(live_server.url)

    assert "HealthConnect" in browser.page_source


def test_navigation_visible(browser, live_server):
    browser.get(live_server.url)

    navbar = browser.find_element(By.TAG_NAME, "nav")

    assert navbar.is_displayed()


def test_main_heading_visible(browser, live_server):
    browser.get(live_server.url)

    heading = browser.find_element(By.TAG_NAME, "h1")

    assert heading.is_displayed()


def test_mobile_responsive(browser, live_server):
    browser.set_window_size(375, 812)
    browser.get(live_server.url)

    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
    )

    assert browser.execute_script(
        "return document.documentElement.scrollWidth <= window.innerWidth"
    )