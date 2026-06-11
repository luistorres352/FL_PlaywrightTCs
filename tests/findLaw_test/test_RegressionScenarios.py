import pytest
from playwright.sync_api import Page, sync_playwright
from robot.api import logger
import sys

from resources.main import Main


class TestRegressionScenarios:
    def _trace(self, message: str) -> None:
        print(message, file=sys.stderr, flush=True)

    def conditional_basic_selenium_test_setup(self, page: Page, request: pytest.FixtureRequest, vertical: str = "smb") -> Main:
        """
        Conditional Basic Selenium Test Setup:
        - Simplified migration helper that only calls the normal setup.

        *Arguments:*
        - vertical - Vertical value passed into Basic Selenium Test Setup.
        """
        logger.info("Starting conditional setup Basic Selenium Test Setup (test helper)")
        environment = request.config.getoption("--environment") or "uat"
        browser_name = request.config.getoption("--browser") or "chrome"
        self._trace("[TRACE] entering conditional_basic_selenium_test_setup")
        resources: Main = Main(page=page, context={"ENVIRONMENT": environment, "browser": browser_name, "BROWSER": browser_name})
        resources.load_dependent_resources()
        self._trace("[TRACE] loaded dependent resources")
        resources.run_step("Basic Selenium Test Setup", vertical)
        self._trace("[TRACE] completed Basic Selenium Test Setup")
        return resources

    def _run_and_continue(self, resources: Main, step_name: str) -> None:
        try:
            resources.run_step(step_name)
        except Exception as exc:
            self._trace(f"[TRACE] failing in {step_name}: {exc}")
            raise AssertionError(f"Step did not move forward: {step_name}: {exc}") from exc

    def _run_required(self, resources: Main, step_name: str) -> None:
        resources.run_step(step_name)

    @pytest.mark.tags("desktop", "regressionScenarios")
    @pytest.mark.timeout(1800)
    def test_create_a_quote_without_products(self, request: pytest.FixtureRequest) -> None:
        """create_a_quote_without_products - MIGRATED

        https://squash.internetbrands.com/test-case-workspace/test-case-folder/418660/content?anchor=dashboard
        """
        with sync_playwright() as playwright:
            self._trace("[TRACE] launching browser")
            browser = playwright.chromium.launch(headless=False)
            self._trace("[TRACE] browser launched")
            page: Page = browser.new_page()
            self._trace("[TRACE] page created")
            resources: Main = self.conditional_basic_selenium_test_setup(page=page, request=request)
            self._trace("[TRACE] setup helper returned")
            test_status = "PASS"

            try:
                findlaw_group = "Active Users"
                findlaw_profile = "Ball, Bill"
                self._trace(f"[TRACE] starting login flow group={findlaw_group} profile={findlaw_profile}")
                self._run_required(resources, "Login As Findlaw User Setup")
                self._trace("[TRACE] login flow complete")
                self._trace("[TRACE] creating account")
                self._run_and_continue(resources, "Create An Account For Findlaw")
                self._trace("[TRACE] creating contact")
                self._run_and_continue(resources, "Create A Contact For Findlaw")
                self._trace("[TRACE] creating opportunity")
                self._run_and_continue(resources, "Create An Opportunity For Findlaw")
                self._trace("[TRACE] creating source system account")
                self._run_and_continue(resources, "Create Source System Account For Findlaw")
                self._trace("[TRACE] creating quote")
                self._run_and_continue(resources, "Create A Quote For Findlaw")
            except Exception:
                test_status = "FAIL"
                raise
            finally:
                self._trace("[TRACE] tearing down")
                resources.set_var("TEST STATUS", test_status)
                try:
                    resources.run_step("Basic Selenium Test Teardown")
                finally:
                    self._trace("[TRACE] closing browser")
                    browser.close()

    @pytest.mark.tags("desktop", "regressionScenarios")
    @pytest.mark.timeout(1800)
    def test_create_a_quote_with_non_inventory_products(self, request: pytest.FixtureRequest) -> None:
        """create_a_quote_with_non_inventory_products - MIGRATED

        https://squash.internetbrands.com/test-case-workspace/test-case-folder/418660/content?anchor=dashboard
        """
        with sync_playwright() as playwright:
            self._trace("[TRACE] launching browser")
            browser = playwright.chromium.launch(headless=False)
            self._trace("[TRACE] browser launched")
            page: Page = browser.new_page()
            self._trace("[TRACE] page created")
            resources: Main = self.conditional_basic_selenium_test_setup(page=page, request=request)
            self._trace("[TRACE] setup helper returned")
            test_status = "PASS"

            try:
                findlaw_group = "Active Users"
                findlaw_profile = "Ball, Bill"
                self._trace(f"[TRACE] starting login flow group={findlaw_group} profile={findlaw_profile}")
                self._run_required(resources, "Login As Findlaw User Setup")
                self._trace("[TRACE] login flow complete")
                self._trace("[TRACE] creating account")
                self._run_and_continue(resources, "Create An Account For Findlaw")
                self._trace("[TRACE] creating contact")
                self._run_and_continue(resources, "Create A Contact For Findlaw")
                self._trace("[TRACE] creating opportunity")
                self._run_and_continue(resources, "Create An Opportunity For Findlaw")
                self._trace("[TRACE] creating source system account")
                self._run_and_continue(resources, "Create Source System Account For Findlaw")
                self._trace("[TRACE] creating quote")
                self._run_and_continue(resources, "Create A Quote For Findlaw")
                self._trace("[TRACE] adding non inventory products")
                resources.run_step(
                    "Add Non Inventory Products To The Quote For Findlaw",
                    "SUPER LAWYERS PREMIUM ONLINE ATTORNEY PROFILE",
                )
            except Exception:
                test_status = "FAIL"
                raise
            finally:
                self._trace("[TRACE] tearing down")
                resources.set_var("TEST STATUS", test_status)
                try:
                    resources.run_step("Basic Selenium Test Teardown")
                finally:
                    self._trace("[TRACE] closing browser")
                    browser.close()

    @pytest.mark.tags("desktop", "regressionScenarios")
    @pytest.mark.timeout(1800)
    def test_create_a_quote_with_multiple_non_inventory_products(self, request: pytest.FixtureRequest) -> None:
        """create_a_quote_with_multiple_non_inventory_products - MIGRATED

        https://squash.internetbrands.com/test-case-workspace/test-case-folder/418660/content?anchor=dashboard
        """
        with sync_playwright() as playwright:
            self._trace("[TRACE] launching browser")
            browser = playwright.chromium.launch(headless=False)
            self._trace("[TRACE] browser launched")
            page: Page = browser.new_page()
            self._trace("[TRACE] page created")
            resources: Main = self.conditional_basic_selenium_test_setup(page=page, request=request)
            self._trace("[TRACE] setup helper returned")
            test_status = "PASS"

            try:
                findlaw_group = "Active Users"
                findlaw_profile = "Ball, Bill"
                self._trace(f"[TRACE] starting login flow group={findlaw_group} profile={findlaw_profile}")
                self._run_required(resources, "Login As Findlaw User Setup")
                self._trace("[TRACE] login flow complete")
                self._trace("[TRACE] creating account")
                self._run_and_continue(resources, "Create An Account For Findlaw")
                self._trace("[TRACE] creating contact")
                self._run_and_continue(resources, "Create A Contact For Findlaw")
                self._trace("[TRACE] creating opportunity")
                self._run_and_continue(resources, "Create An Opportunity For Findlaw")
                self._trace("[TRACE] creating source system account")
                self._run_and_continue(resources, "Create Source System Account For Findlaw")
                self._trace("[TRACE] creating quote")
                self._run_and_continue(resources, "Create A Quote For Findlaw")
                self._trace("[TRACE] adding multiple non inventory products")
                resources.run_step(
                    "Add Non Inventory Products To The Quote For Findlaw",
                    [
                        "SUPER LAWYERS PREMIUM ONLINE ATTORNEY PROFILE",
                        "FINDLAW WEBSITE 100",
                    ],
                )
            except Exception:
                test_status = "FAIL"
                raise
            finally:
                self._trace("[TRACE] tearing down")
                resources.set_var("TEST STATUS", test_status)
                try:
                    resources.run_step("Basic Selenium Test Teardown")
                finally:
                    self._trace("[TRACE] closing browser")
                    browser.close()

    @pytest.mark.tags("desktop", "regressionScenarios")
    @pytest.mark.timeout(1800)
    def test_create_account_contact_opportunity(self, request: pytest.FixtureRequest) -> None:
        """create_account_contact_opportunity - Simple workflow

        Creates account, contact, and opportunity without proceeding to quote.
        """
        with sync_playwright() as playwright:
            self._trace("[TRACE] launching browser")
            browser = playwright.chromium.launch(headless=False)
            self._trace("[TRACE] browser launched")
            page: Page = browser.new_page()
            self._trace("[TRACE] page created")
            resources: Main = self.conditional_basic_selenium_test_setup(page=page, request=request)
            self._trace("[TRACE] setup helper returned")
            test_status = "PASS"

            try:
                findlaw_group = "Active Users"
                findlaw_profile = "Ball, Bill"
                self._trace(f"[TRACE] starting login flow group={findlaw_group} profile={findlaw_profile}")
                self._run_required(resources, "Login As Findlaw User Setup")
                self._trace("[TRACE] login flow complete")
                self._trace("[TRACE] creating account")
                self._run_and_continue(resources, "Create An Account For Findlaw")
                self._trace("[TRACE] creating contact")
                self._run_and_continue(resources, "Create A Contact For Findlaw")
                self._trace("[TRACE] creating opportunity")
                self._run_and_continue(resources, "Create An Opportunity For Findlaw")
            except Exception:
                test_status = "FAIL"
                raise
            finally:
                self._trace("[TRACE] tearing down")
                resources.set_var("TEST STATUS", test_status)
                try:
                    resources.run_step("Basic Selenium Test Teardown")
                finally:
                    self._trace("[TRACE] closing browser")
                    browser.close()

    @pytest.mark.tags("desktop", "regressionScenarios")
    @pytest.mark.timeout(1800)
    def test_create_account_source_system(self, request: pytest.FixtureRequest) -> None:
        """create_account_source_system - Extended workflow

        Creates account, contact, opportunity, and source system account without proceeding to quote.
        """
        with sync_playwright() as playwright:
            self._trace("[TRACE] launching browser")
            browser = playwright.chromium.launch(headless=False)
            self._trace("[TRACE] browser launched")
            page: Page = browser.new_page()
            self._trace("[TRACE] page created")
            resources: Main = self.conditional_basic_selenium_test_setup(page=page, request=request)
            self._trace("[TRACE] setup helper returned")
            test_status = "PASS"

            try:
                findlaw_group = "Active Users"
                findlaw_profile = "Ball, Bill"
                self._trace(f"[TRACE] starting login flow group={findlaw_group} profile={findlaw_profile}")
                self._run_required(resources, "Login As Findlaw User Setup")
                self._trace("[TRACE] login flow complete")
                self._trace("[TRACE] creating account")
                self._run_and_continue(resources, "Create An Account For Findlaw")
                self._trace("[TRACE] creating contact")
                self._run_and_continue(resources, "Create A Contact For Findlaw")
                self._trace("[TRACE] creating opportunity")
                self._run_and_continue(resources, "Create An Opportunity For Findlaw")
                self._trace("[TRACE] creating source system account")
                self._run_and_continue(resources, "Create Source System Account For Findlaw")
            except Exception:
                test_status = "FAIL"
                raise
            finally:
                self._trace("[TRACE] tearing down")
                resources.set_var("TEST STATUS", test_status)
                try:
                    resources.run_step("Basic Selenium Test Teardown")
                finally:
                    self._trace("[TRACE] closing browser")
                    browser.close()