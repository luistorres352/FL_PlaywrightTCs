import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--environment", action="store", default="", help="Target environment name")
    parser.addoption("--browser", action="store", default="", help="Target browser name")
    parser.addoption("--browser_device_config", action="store", default="", help="Browser device configuration")


@pytest.fixture(scope="session")
def environment(request: pytest.FixtureRequest) -> str:
    return request.config.getoption("--environment")


@pytest.fixture(scope="session")
def browser(request: pytest.FixtureRequest) -> str:
    return request.config.getoption("--browser")


@pytest.fixture(scope="session")
def browser_device_config(request: pytest.FixtureRequest) -> str:
    return request.config.getoption("--browser_device_config")