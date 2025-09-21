import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # only take screenshot on test failure
    if rep.when == "call" and rep.failed:
        browser = item.funcargs['browser']  # get fixture
        screenshot_file = f"screenshots/{item.name}.png"
        browser.save_screenshot(screenshot_file)

        # attach to HTML report
        if "pytest_html" in item.config.pluginmanager.get_plugins():
            extra = getattr(rep, "extra", [])
            extra.append(pytest_html.extras.image(screenshot_file))
            rep.extra = extra
