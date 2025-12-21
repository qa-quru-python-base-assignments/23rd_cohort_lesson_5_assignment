import pytest
import selene


@pytest.fixture(scope="function")
def browser():
    selene.browser.config.base_url = "https://demoqa.com"
    selene.browser.driver.maximize_window()
    yield selene.browser
    selene.browser.quit()
