
import pytest
from pathlib import Path
from selenium import webdriver
from utils.config_reader import ConfigReader


@pytest.fixture
def driver(request):
    browser = ConfigReader.get_config("BROWSER").lower()

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    driver.implicitly_wait(5)

    yield driver

    screenshot_dir = Path(__file__).parent / "Screenshots" / browser
    screenshot_dir.mkdir(parents=True, exist_ok=True)


    test_name = request.node.name
    screenshot_path = screenshot_dir / f"{test_name}.png"

    driver.save_screenshot(str(screenshot_path))

    print(f"\nScreenshot saved: {screenshot_path}")

    driver.quit()
