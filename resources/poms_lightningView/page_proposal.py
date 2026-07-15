import time

from library.robot_resource_base import RobotResourceBase


class PageProposal(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pProposal = "xpath=//span[contains(@class,'proposal-summary__current')]"
        self._variables["loc_text_header_pProposal"] = self.__loc_text_header_pProposal
        self.__locTemplate_link_productFromCatalogueBook_pProposal = "xpath=//div[contains(@class,'main-product-catalog')]//a[normalize-space()='__PRODUCT_NAME__']    # Replace __PRODUCT_NAME__ with product name."
        self._variables["locTemplate_link_productFromCatalogueBook_pProposal"] = self.__locTemplate_link_productFromCatalogueBook_pProposal
        self.__loc_input_searchBar_pProposal = "xpath=//input[@type='search' and @placeholder='Find Products']"
        self._variables["loc_input_searchBar_pProposal"] = self.__loc_input_searchBar_pProposal
        action_text_predicate = (
            "contains(normalize-space(.),'Add to Cart')"
            " or contains(normalize-space(.),'Configure')"
            " or .//span[normalize-space()='Add to Cart']"
            " or .//span[contains(normalize-space(.),'Configure')]"
            " or contains(@ng-click,'catalogProduct.addToCart(')"
            " or @ng-click='catalogProduct.configure()'"
            " or contains(@title,'Add to Cart')"
            " or contains(@title,'Configure')"
            " or contains(@aria-label,'Add to Cart')"
            " or contains(@aria-label,'Configure')"
            " or @value='Add to Cart'"
            " or @value='Configure...'"
        )
        action_control_selector = (
            "self::button"
            " or self::a"
            " or @role='button'"
            " or contains(@class,'ands-btn')"
        )
        visible_guard = "not(contains(@class,'ng-hide')) and (@aria-hidden='false' or not(@aria-hidden))"
        self.__loc_btn_addToCartFirstResult_pProposal = (
            "xpath=((//div[contains(@class,'listing-item')]//*[("
            + action_control_selector
            + ") and ("
            + visible_guard
            + ") and ("
            + action_text_predicate
            + ")])"
            + " | (//*[contains(@class,'listing-item')]//*[("
            + action_control_selector
            + ") and ("
            + visible_guard
            + ") and ("
            + action_text_predicate
            + ")])"
            + " | (//*[("
            + action_control_selector
            + ") and ("
            + visible_guard
            + ") and ("
            + action_text_predicate
            + ")]))[1]"
        )
        self._variables["loc_btn_addToCartFirstResult_pProposal"] = self.__loc_btn_addToCartFirstResult_pProposal
        self.__loc_icon_addToCart_pProposal = "xpath=//md-icon[normalize-space()='shopping_cart' and @aria-label='shopping_cart']"
        self._variables["loc_icon_addToCart_pProposal"] = self.__loc_icon_addToCart_pProposal
        self.__locTemplate_btn_cartPopup_pProposal = "xpath=//div[contains(@class,'mini-cart__container')]//button[normalize-space()='__BUTTON_NAME__']    # Replace __BUTTON_NAME__ with button name."
        self._variables["locTemplate_btn_cartPopup_pProposal"] = self.__locTemplate_btn_cartPopup_pProposal
        self.__locTemplate_btn_cartActionBtns_pProposal = "xpath=//display-actions//button[normalize-space()='__BUTTON_NAME__']    # Replace __BUTTON_NAME__ with button name."
        self._variables["locTemplate_btn_cartActionBtns_pProposal"] = self.__locTemplate_btn_cartActionBtns_pProposal
        self.__loc_progressBarContainer_pProposal = "css=#ngProgress-container"
        self._variables["loc_progressBarContainer_pProposal"] = self.__loc_progressBarContainer_pProposal

    def _find_first_visible_locator_in_any_scope(self, selector: str, timeout_ms: int = 120000):
        """Return the first visible matching locator from the page or any child frame."""
        deadline = time.monotonic() + (timeout_ms / 1000.0)
        while time.monotonic() < deadline:
            scopes = [self.page, *self.page.frames]
            for scope in scopes:
                try:
                    matches = scope.locator(selector)
                    count = min(matches.count(), 20)
                    for index in range(count):
                        loc = matches.nth(index)
                        if loc.is_visible():
                            return loc
                except Exception:
                    continue
            self.page.wait_for_timeout(500)
        raise TimeoutError(f"Selector was not visible in page or frames: {selector}")

    def _wait_visible_in_any_scope(self, selector: str, timeout_ms: int = 120000):
        """Return page/frame scope where selector is visible, or raise timeout."""
        loc = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=timeout_ms)
        return loc.page

    def _wait_progress_bar_to_disappear(self, timeout_ms: int = 240000) -> bool:
        """Best-effort wait until Apttus cart progress bar is no longer visible in any scope."""
        progress_selector = str(self._variables.get("loc_progressBarContainer_pProposal"))
        deadline = time.monotonic() + (timeout_ms / 1000.0)
        while time.monotonic() < deadline:
            any_visible = False
            for scope in [self.page, *self.page.frames]:
                try:
                    progress = scope.locator(progress_selector).first
                    if progress.count() > 0 and progress.is_visible():
                        any_visible = True
                        break
                except Exception:
                    continue
            if not any_visible:
                return True
            self.page.wait_for_timeout(1000)
        return False

    def verify_proposal_page_loaded(self):
        '''Verify Proposal Page Loaded - MIGRATED\nVerifies Proposal Page has loaded.'''
        self._log_keyword_start("Verify Proposal Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pProposal}    60s    The Proposal Page has not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pProposal}", "60s", "The Proposal Page has not loaded.")
        # Apttus proposal/cart may render in one.app with embedded iframe content.
        self.page.wait_for_load_state("domcontentloaded")
        current_url = str(self.page.url or "")
        if "Apttus_Config2__Cart" not in current_url and "apex%2FApttus_Config2__Cart" not in current_url:
            self.page.wait_for_timeout(2000)

        search_selector = str(self._variables.get("loc_input_searchBar_pProposal"))
        header_selector = str(self._variables.get("loc_text_header_pProposal"))
        cart_icon_selector = str(self._variables.get("loc_icon_addToCart_pProposal"))

        # Proposal is considered loaded when any canonical marker is visible in page or child frames.
        for selector in [search_selector, header_selector, cart_icon_selector]:
            try:
                self._wait_visible_in_any_scope(selector, timeout_ms=120000)
                return None
            except Exception:
                continue

        raise AssertionError("The Proposal Page has not loaded (no proposal markers visible in page/frames).")
        return None

    def click_product_from_catalogue_book(self, product_name= None):
        '''Click Product From Catalogue Book - MIGRATED\nClicks a product from the catalogue book in the Proposal Page.\n*Argument(s):*\n- ${product_name} - The name of the product to click.'''
        self._log_keyword_start("Click Product From Catalogue Book")
        self.set_var("product_name", product_name)
        self._log_step("${locator}=    Replace String    ${locTemplate_link_productFromCatalogueBook_pProposal}    __PRODUCT_NAME__    ${product_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_productFromCatalogueBook_pProposal}", "__PRODUCT_NAME__", "${product_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The product '${product_name}' is not visible in the catalogue book on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The product '${product_name}' is not visible in the catalogue book on Proposal Page.")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def input_value_into_search_bar_on_proposal_page(self, value= None):
        '''Input Value Into Search Bar On Proposal Page - MIGRATED\nInputs a value into the search bar on the Proposal Page.\n*Argument(s):*\n- ${value} - The value to input into the search bar.'''
        self._log_keyword_start("Input Value Into Search Bar On Proposal Page")
        self.set_var("value", value)
        self._log_step("Wait Until Element Is Visible    ${loc_input_searchBar_pProposal}    ${WAIT}    The search bar is not visible on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_searchBar_pProposal}", "${WAIT}", "The search bar is not visible on Proposal Page.")
        selector = str(self._variables.get("loc_input_searchBar_pProposal"))
        input_box = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=120000)
        input_box.fill(str(value or ""))
        input_box.press("Enter")
        return None

    def click_add_to_cart_on_first_result_in_proposal_page(self):
        '''Click Add To Cart On First Result In Proposal Page - MIGRATED\nClicks the 'Add to Cart' or 'Configure' button on the first result in the Proposal Page.'''
        self._log_keyword_start("Click Add To Cart On First Result In Proposal Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_addToCartFirstResult_pProposal}    ${WAIT}    The 'Add to Cart/Configure' button on the first result is not visible on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_addToCartFirstResult_pProposal}", "${WAIT}", "The 'Add to Cart/Configure' button on the first result is not visible on Proposal Page.")
        selector = str(self._variables.get("loc_btn_addToCartFirstResult_pProposal"))
        # Product results can render in different wrappers; give the grid a brief settle period.
        self.page.wait_for_timeout(1500)
        try:
            button = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=120000)
            button.click(timeout=30000)
            return None
        except Exception:
            pass

        # Fallback to CSS selectors (works better with open shadow-root content than XPath).
        fallback_selectors = [
            "button[ng-click*='catalogProduct.addToCart(']",
            "button[ng-click='catalogProduct.configure()']",
            "button.ands-btn:has-text('Add to Cart')",
            "button.ands-btn:has-text('Configure')",
            "a[ng-click*='catalogProduct.addToCart(']",
            "a[ng-click='catalogProduct.configure()']",
            "[role='button'][ng-click*='catalogProduct.addToCart(']",
            "[role='button'][ng-click='catalogProduct.configure()']",
        ]
        for fallback in fallback_selectors:
            try:
                button = self._find_first_visible_locator_in_any_scope(fallback, timeout_ms=30000)
                button.click(timeout=30000)
                return None
            except Exception:
                continue

        raise TimeoutError("Unable to find a visible Add to Cart/Configure action control in Proposal results.")
        return None

    def click_add_to_cart_icon_on_proposal_page(self):
        '''Click Add To Cart Icon On Proposal Page - MIGRATED\nClicks the 'Add to Cart' icon on the Proposal Page.'''
        self._log_keyword_start("Click Add To Cart Icon On Proposal Page")
        self._log_step("Wait Until Element Is Visible    ${loc_icon_addToCart_pProposal}    ${WAIT}    The 'Add to Cart' icon is not visible on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_icon_addToCart_pProposal}", "${WAIT}", "The 'Add to Cart' icon is not visible on Proposal Page.")
        selector = str(self._variables.get("loc_icon_addToCart_pProposal"))
        icon = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=120000)
        icon.click(timeout=30000)
        return None

    def click_button_in_cart_popup_on_proposal_page(self, button_name= None):
        '''Click Button In Cart Popup On Proposal Page - MIGRATED\nClicks a button in the cart popup on the Proposal Page.\n*Argument(s):*\n- ${button_name} - The name of the button to click.'''
        self._log_keyword_start("Click Button In Cart Popup On Proposal Page")
        self.set_var("button_name", button_name)
        self._log_step("${locator}=    Replace String    ${locTemplate_btn_cartPopup_pProposal}    __BUTTON_NAME__    ${button_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_cartPopup_pProposal}", "__BUTTON_NAME__", "${button_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The button '${button_name}' is not visible in the cart popup on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The button '${button_name}' is not visible in the cart popup on Proposal Page.")
        selector = str(_result)
        try:
            # User-observed behavior: View Cart appears quickly when it appears at all.
            button = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=10000)
            button.click(timeout=30000)
            return None
        except Exception:
            pass

        # Popup can be skipped by Apttus if cart page opens directly after cart icon click.
        current_url = str(self.page.url or "")
        finalize_selector = str(self.__locTemplate_btn_cartActionBtns_pProposal).replace("__BUTTON_NAME__", "Finalize")

        try:
            self._find_first_visible_locator_in_any_scope(finalize_selector, timeout_ms=10000)
            self.logger.info("[PROPOSAL-CART] View Cart popup not shown; Finalize button visible, continuing.")
            return None
        except Exception:
            pass

        # Fallback: broader View Cart selectors not tied to mini-cart container.
        fallback_view_cart = "xpath=//button[normalize-space()='View Cart'] | //a[normalize-space()='View Cart']"
        try:
            button = self._find_first_visible_locator_in_any_scope(fallback_view_cart, timeout_ms=10000)
            button.click(timeout=30000)
            return None
        except Exception:
            pass

        if "Apttus_Config2__Cart" in current_url or "apex%2FApttus_Config2__Cart" in current_url:
            # We are already in cart context; allow downstream cart actions to proceed.
            self.logger.info("[PROPOSAL-CART] Already in Apttus cart URL, skipping View Cart popup click.")
            return None

        raise TimeoutError(f"View Cart button not visible and cart page not ready: {selector}")
        return None

    def click_action_button_in_cart_on_proposal_page(self, button_name= None):
        '''Click Action Button In Cart On Proposal Page - MIGRATED\nClicks an action button in the cart on the Proposal Page.\n*Argument(s):*\n- ${button_name} - The name of the button to click.'''
        self._log_keyword_start("Click Action Button In Cart On Proposal Page")
        self.set_var("button_name", button_name)
        self._log_step("${locator}=    Replace String    ${locTemplate_btn_cartActionBtns_pProposal}    __BUTTON_NAME__    ${button_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_cartActionBtns_pProposal}", "__BUTTON_NAME__", "${button_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The action button '${button_name}' is not visible in the cart on Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The action button '${button_name}' is not visible in the cart on Proposal Page.")
        selector = str(_result)
        action_name = str(button_name or "").strip()
        if action_name.lower() == "finalize":
            selector = (
                "xpath=//button[@buttonid='id_task_left_finalize' and normalize-space()='Finalize']"
                " | //button[contains(@buttonid,'finalize') and normalize-space()='Finalize']"
                " | //display-actions//button[normalize-space()='Finalize']"
            )
        # Best-effort wait for Apttus cart progress bar; do not block forever if DOM lingers.
        progress_cleared = self._wait_progress_bar_to_disappear(timeout_ms=120000)
        if not progress_cleared:
            self.logger.info("[PROPOSAL-CART] Progress bar still reported by DOM; proceeding with Finalize enabled polling.")
        button = self._find_first_visible_locator_in_any_scope(selector, timeout_ms=240000)

        # Cart can take time to finish calculations; wait for Finalize to become enabled.
        deadline = time.monotonic() + 240
        while time.monotonic() < deadline:
            try:
                if button.is_visible() and button.is_enabled():
                    button.click(timeout=30000)
                    return None
            except Exception:
                pass
            self.page.wait_for_timeout(1000)

        # Last attempt with force after long wait, then fail with explicit reason.
        try:
            button.click(timeout=15000, force=True)
            return None
        except Exception as exc:
            raise TimeoutError("Finalize button did not become enabled in cart page within 240s.") from exc
        return None
