from library.robot_resource_base import RobotResourceBase


class ComponentHeader(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_bth_icon_cHeader = "xpath=//a[div[contains(@class,'tooltip') and .//*[@data-key='__NAME__']]]    # Replace __NAME__ with the name of the icon."
        self._variables["locTemplate_bth_icon_cHeader"] = self.__locTemplate_bth_icon_cHeader
        self.__loc_block_submenu_cHeader = "xpath=//div[contains(@class,'visible')]//div[@role='menu']"
        self._variables["loc_block_submenu_cHeader"] = self.__loc_block_submenu_cHeader
        self.__loc_link_submenuItem_cHeader = "${loc_block_submenu_cHeader}//a[@title='__NAME__']    # Replace __NAME__ with the name of the link."
        self._variables["loc_link_submenuItem_cHeader"] = self.__loc_link_submenuItem_cHeader
        self.__loc_link_logout_cHeader = "xpath=//a[contains(@href,'logout') and contains(text(),'Log out')]"
        self._variables["loc_link_logout_cHeader"] = self.__loc_link_logout_cHeader
        self.__locTemplate_link_barTab_cHeader = "xpath=//a[@href and .//span[.='__NAME__']]    # Replace __NAME__ with tab name."
        self._variables["locTemplate_link_barTab_cHeader"] = self.__locTemplate_link_barTab_cHeader
        self.__loc_icon_appLauncher_cHeader = "xpath=//div[contains(@class,'appLauncher')]//button"
        self._variables["loc_icon_appLauncher_cHeader"] = self.__loc_icon_appLauncher_cHeader
        self.__loc_field_searchApps_cHeader = "xpath=//input[contains(@placeholder,'Search apps')]"
        self._variables["loc_field_searchApps_cHeader"] = self.__loc_field_searchApps_cHeader
        self.__loc_btn_searchAppsViewAll_cHeader = "xpath=//button[text()='View All']"
        self._variables["loc_btn_searchAppsViewAll_cHeader"] = self.__loc_btn_searchAppsViewAll_cHeader
        self.__loc_block_searchAppsList_cHeader = "xpath=//div[contains(@class,'al-menu-dropdown-list')]//a"
        self._variables["loc_block_searchAppsList_cHeader"] = self.__loc_block_searchAppsList_cHeader
        self.__locTemplate_block_searchAppsItem_cHeader = "xpath=//div[contains(@class,'al-menu-dropdown-list')]//a[@data-label='__NAME__']   # Replace '__NAME__' with search apps items displayed in search list, e.g, Invoice Schedulers"
        self._variables["locTemplate_block_searchAppsItem_cHeader"] = self.__locTemplate_block_searchAppsItem_cHeader
        self.__loc_link_logOutAction_cHeader = "css=.action-link"
        self._variables["loc_link_logOutAction_cHeader"] = self.__loc_link_logOutAction_cHeader
        self.__loc_block_appName_cHeader = "xpath=//h1[contains(@class,'app-name')]/span"
        self._variables["loc_block_appName_cHeader"] = self.__loc_block_appName_cHeader
        self.__locTemplate_dropdown_tab_cHeader = "xpath=//div[contains(@class,'oneAppNavContainer')]//*[./a[@title='__NAME__']]//*[@data-key='chevrondown']    # Replace __NAME__ with tab name."
        self._variables["locTemplate_dropdown_tab_cHeader"] = self.__locTemplate_dropdown_tab_cHeader
        self.__locTemplate_option_tab_cHeader = "xpath=//div[@role='menu']//span[.='__NAME__'][not(@class)]    # Replace __NAME__ with option name."
        self._variables["locTemplate_option_tab_cHeader"] = self.__locTemplate_option_tab_cHeader
        self.__loc_button_search_cHeader = "xpath=//button[contains(@class,'search-button')]"
        self._variables["loc_button_search_cHeader"] = self.__loc_button_search_cHeader
        self.__loc_input_searchBar_cHeader = "xpath=//lightning-input[contains(@class,'slds-grow')]//input[@type='search']"
        self._variables["loc_input_searchBar_cHeader"] = self.__loc_input_searchBar_cHeader
        self.__loc_dropdown_all_cHeader = "xpath=//div[@role='none']//lightning-primitive-icon"
        self._variables["loc_dropdown_all_cHeader"] = self.__loc_dropdown_all_cHeader
        self.__loc_field_allDropdown_cHeader = "xpath=//div[@role='combobox']//input"
        self._variables["loc_field_allDropdown_cHeader"] = self.__loc_field_allDropdown_cHeader
        self.__locTemplate_option_allDropdown_cHeader = "xpath=//div[@role='listbox']//lightning-base-combobox-formatted-text[@title='__TYPE__']    # Replace __TYPE__ with Accounts or other option"
        self._variables["locTemplate_option_allDropdown_cHeader"] = self.__locTemplate_option_allDropdown_cHeader
        self.__locTemplate_link_selectedTab_cHeader = "xpath=//*[contains(@class,'active')]//a[.='__TAB__']    # Replace __TAB__ with tab name."
        self._variables["locTemplate_link_selectedTab_cHeader"] = self.__locTemplate_link_selectedTab_cHeader
        self.__loc_img_profile_cHeader = "css=div.profileTrigger"
        self._variables["loc_img_profile_cHeader"] = self.__loc_img_profile_cHeader
        self.__loc_btn_logoutInMenu_cHeader = "css=a[class*='logout uiOutputURL']"
        self._variables["loc_btn_logoutInMenu_cHeader"] = self.__loc_btn_logoutInMenu_cHeader

    def _render_template_locator(self, template: str, key: str, value: str) -> str:
        cleaned = self._normalize_selector(template)
        return cleaned.replace(key, value)

    def get_app_name_in_header(self):
        '''Get App Name In Header - MIGRATED\nGet app name in header.\n*Returns:*\n- ${appName} - App name text.'''
        self._log_keyword_start("Get App Name In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_block_appName_cHeader}")
        locator = self._get_locator(self.__loc_block_appName_cHeader)
        locator.wait_for(state="visible")
        app_name = locator.inner_text().strip()
        self.set_var("appName", app_name)
        return app_name

    def select_specific_app_from_app_search_box_in_header(self, appname= None):
        '''Select Specific App From App Search Box In Header - MIGRATED\nSelect specific app name from app search on in header.\n*Arguments:*\n- ${appName} - App name text.'''
        self._log_keyword_start("Select Specific App From App Search Box In Header")
        self.set_var("appname", appname)
        app_name = "" if appname is None else str(appname)
        actual_app_name = self.get_app_name_in_header()
        self.set_var("actualAppName", actual_app_name)
        if actual_app_name == app_name:
            return None

        self._log_step("Click App Launcher Icon In Header")
        self.click_app_launcher_icon_in_header()
        self._log_step("Search Text In Search Apps Box In Header   ${appName}")
        self.search_text_in_search_apps_box_in_header(app_name)
        self._log_step("Click Designated Search Item In Search Apps List In Header    ${appName}")
        self.click_designated_search_item_in_search_apps_list_in_header(app_name)
        return None

    def click_icon_by_name_in_header(self, txt_name= None):
        '''Click Icon By Name In Header - MIGRATED\nClick specific icon with given in header.\n*Argument:*\n- ${txt_name} - Text of icon name like add/favorite/question/setup/notification.'''
        self._log_keyword_start("Click Icon By Name In Header")
        self.set_var("txt_name", txt_name)
        icon_name = "" if txt_name is None else str(txt_name)
        icon_locator = self._render_template_locator(self.__locTemplate_bth_icon_cHeader, "__NAME__", icon_name)
        self.set_var("bth_icon_cHeader", icon_locator)
        locator = self._get_locator(icon_locator)
        self._log_step("Click Element Using Javascript    ${bth_icon_cHeader}")
        locator.click()
        return None

    def confirm_sub_menu_is_displayed_in_header(self):
        '''Confirm Sub Menu Is Displayed In Header - MIGRATED\nVerify whether sub menu is displayed after click specific icon in the header section.'''
        self._log_keyword_start("Confirm Sub Menu Is Displayed In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_block_submenu_cHeader}    ${WAIT}    The sub menu is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_submenu_cHeader}", "${WAIT}", "The sub menu is not visible.")
        return None

    def click_sub_menu_item_in_header(self, txt_name= None):
        '''Click Sub Menu Item In Header - MIGRATED\nClick sub menu item by name in header section.\n*Argument:*\n- ${txt_name} - Text of sub menu name like Setup/Developer Console.'''
        self._log_keyword_start("Click Sub Menu Item In Header")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_submenuItem_cHeader}    Replace String    ${loc_link_submenuItem_cHeader}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${loc_link_submenuItem_cHeader}", "__NAME__", "${txt_name}")
        self.set_var("link_submenuItem_cHeader", _result)
        self._log_step("Wait Until Element Is Visible     ${link_submenuItem_cHeader}    ${WAIT}    The link '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_submenuItem_cHeader}", "${WAIT}", "The link '${txt_name}' is not visible.")
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${link_submenuItem_cHeader}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${link_submenuItem_cHeader}")
        self._log_step("Click Element    ${link_submenuItem_cHeader}")
        self.run_step("Click Element", "${link_submenuItem_cHeader}")
        return None

    def get_text_of_action_link_in_header(self):
        '''Get Text Of Action Link In Header - MIGRATED\nGet the text of action link in header section.\n*Returns:*\n- ${txt_logout} - The text of logout.'''
        self._log_keyword_start("Get Text Of Action Link In Header")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m   1s    Wait Until Element Is Visible     ${loc_link_logout_cHeader}    ${WAIT}    The logout link is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Visible", "${loc_link_logout_cHeader}", "${WAIT}", "The logout link is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}    ${EMPTY}")
        self.run_step("Return From Keyword If", "not ${isVisible}", "${EMPTY}")
        self._log_step("${txt_logout}    Get Text    ${loc_link_logout_cHeader}")
        _result = self.run_step("Get Text", "${loc_link_logout_cHeader}")
        self.set_var("txt_logout", _result)
        self._log_step("Return From Keyword    ${txt_logout}")
        self.run_step("Return From Keyword", "${txt_logout}")
        return None

    def click_nav_tab_by_name_in_header(self, txt_name= None):
        '''Click Nav Tab By Name In Header - MIGRATED\nClick the nav tab by name with given in header.\n*Argument:*\n- ${txt_name} - Text of nav tab like Home/Accounts/Leads and so on.'''
        self._log_keyword_start("Click Nav Tab By Name In Header")
        self.set_var("txt_name", txt_name)
        tab_name = "" if txt_name is None else str(txt_name)
        tab_locator = self._render_template_locator(self.__locTemplate_link_barTab_cHeader, "__NAME__", tab_name)
        self.set_var("link_barTab_cHeader", tab_locator)

        locator = self._get_locator(tab_locator)
        is_visible = locator.first.is_visible()
        self.set_var("isVisible", is_visible)
        if is_visible:
            self._log_step("Click Element Using Javascript    ${link_barTab_cHeader}")
            locator.click()
        else:
            self._log_step("Select Specific App From App Search Box In Header    ${txt_name}")
            self.select_specific_app_from_app_search_box_in_header(tab_name)
        return None

    def click_app_launcher_icon_in_header(self):
        '''Click App Launcher Icon In Header - MIGRATED\nClick app launcher icon at the left corner in header.'''
        self._log_keyword_start("Click App Launcher Icon In Header")
        self._log_step("Click Element    ${loc_icon_appLauncher_cHeader}")
        self._get_locator(self.__loc_icon_appLauncher_cHeader).click()
        return None

    def confirm_search_apps_box_displayed_in_header(self):
        '''Confirm Search Apps Box Displayed In Header - MIGRATED\nChecks if the Search Apps Box is displayed in header.'''
        self._log_keyword_start("Confirm Search Apps Box Displayed In Header")
        self._log_step("Wait Until Keyword Succeeds    60s    2s    Wait Until Element Is Visible     ${loc_field_searchApps_cHeader}    ${WAIT}    The Search Apps field is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "60s", "2s", "Wait Until Element Is Visible", "${loc_field_searchApps_cHeader}", "${WAIT}", "The Search Apps field is not visible.")
        return None

    def confirm_search_apps_view_all_button_displayed_in_header(self):
        '''Confirm Search Apps View All Button Displayed In Header - MIGRATED\nChecks if the Search Apps View All button is displayed in header.'''
        self._log_keyword_start("Confirm Search Apps View All Button Displayed In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_searchAppsViewAll_cHeader}    ${WAIT}    The Search Apps View All button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_searchAppsViewAll_cHeader}", "${WAIT}", "The Search Apps View All button is not visible.")
        return None

    def confirm_search_apps_list_displayed_in_header(self):
        '''Confirm Search Apps List Displayed In Header - MIGRATED\nChecks if the Search Apps list is displayed in header.'''
        self._log_keyword_start("Confirm Search Apps List Displayed In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_block_searchAppsList_cHeader}    ${WAIT}    The Search Apps list is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_searchAppsList_cHeader}", "${WAIT}", "The Search Apps list is not visible.")
        return None

    def search_text_in_search_apps_box_in_header(self, searchitem= None):
        '''Search Text In Search Apps Box In Header - MIGRATED\nInput text into the Search Apps box in header.\n*Arguments:*\n- ${searchItem} - Search text.'''
        self._log_keyword_start("Search Text In Search Apps Box In Header")
        self.set_var("searchitem", searchitem)
        self._log_step("Wait Until Element Is Visible     ${loc_field_searchApps_cHeader}")
        field = self._get_locator(self.__loc_field_searchApps_cHeader)
        field.wait_for(state="visible")
        self._log_step("Input Text    ${loc_field_searchApps_cHeader}    ${searchItem}")
        field.fill("" if searchitem is None else str(searchitem))
        return None

    def click_designated_search_item_in_search_apps_list_in_header(self, searchitem= None):
        '''Click Designated Search Item In Search Apps List In Header - MIGRATED\nSelect specific search item in the Search Apps list in header.\n*Arguments:*\n- ${searchItem} - Search text to be selected.'''
        self._log_keyword_start("Click Designated Search Item In Search Apps List In Header")
        self.set_var("searchitem", searchitem)
        search_name = "" if searchitem is None else str(searchitem)
        item_locator = self._render_template_locator(self.__locTemplate_block_searchAppsItem_cHeader, "__NAME__", search_name)
        self.set_var("loc_block_searchAppsItem_cHeader", item_locator)
        self._log_step("Wait Until Element Is Visible     ${loc_block_searchAppsItem_cHeader}")
        locator = self._get_locator(item_locator)
        locator.wait_for(state="visible")
        self._log_step("Click Element Using Javascript    ${loc_block_searchAppsItem_cHeader}")
        locator.click()
        return None

    def is_log_out_link_visible_in_header(self):
        '''Is Log Out Link Visible In Header - MIGRATED\nReturens a boolean indicating whether the Log Out As xxx link is visible in header.\n*Returns:*\n- ${isVisible} - (Boolean) True if the Log Out As xxx link is visible, False otherwise.'''
        self._log_keyword_start("Is Log Out Link Visible In Header")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_link_logOutAction_cHeader}    ${WAIT}    The log out link is not visible in header.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_link_logOutAction_cHeader}", "${WAIT}", "The log out link is not visible in header.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword    ${isVisible}")
        self.run_step("Return From Keyword", "${isVisible}")
        return None

    def click_log_out_link_in_header(self):
        '''Click Log Out Link In Header - MIGRATED\nClick the Log Out As xxx link in header.'''
        self._log_keyword_start("Click Log Out Link In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_link_logOutAction_cHeader}    ${WAIT}    The log out link is not visible in header.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_logOutAction_cHeader}", "${WAIT}", "The log out link is not visible in header.")
        self._log_step("Click Element Using Javascript    ${loc_link_logOutAction_cHeader}")
        self.run_step("Click Element Using Javascript", "${loc_link_logOutAction_cHeader}")
        return None

    def click_profile_image_in_header(self):
        '''Click Profile Image In Header - MIGRATED\nClick the Profile image in header.'''
        self._log_keyword_start("Click Profile Image In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_img_profile_cHeader}    ${WAIT}    The Profile image is not visible in header.")
        self.run_step("Wait Until Element Is Visible", "${loc_img_profile_cHeader}", "${WAIT}", "The Profile image is not visible in header.")
        self._log_step("Click Element    ${loc_img_profile_cHeader}")
        self.run_step("Click Element", "${loc_img_profile_cHeader}")
        return None

    def click_log_out_button_in_profile_menu_in_header(self):
        '''Click Log Out Button In Profile Menu In Header - MIGRATED\nClick the Log Out button in profile menu in header.'''
        self._log_keyword_start("Click Log Out Button In Profile Menu In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_logoutInMenu_cHeader}    ${WAIT}    The log out button is not visible in profile menu header.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_logoutInMenu_cHeader}", "${WAIT}", "The log out button is not visible in profile menu header.")
        self._log_step("Click Element    ${loc_btn_logoutInMenu_cHeader}")
        self.run_step("Click Element", "${loc_btn_logoutInMenu_cHeader}")
        return None

    def logout_from_profile_image_in_header(self):
        '''Logout From Profile Image In Header - MIGRATED\nClicks profile menu and logou button to logout.'''
        self._log_keyword_start("Logout From Profile Image In Header")
        self._log_step("Click Profile Image In Header")
        self.run_step("Click Profile Image In Header")
        self._log_step("Click Log Out Button In Profile Menu In Header")
        self.run_step("Click Log Out Button In Profile Menu In Header")
        return None

    def click_dropdown_by_tab_name_in_header(self, txt_name= None):
        '''Click Dropdown By Tab Name In Header - MIGRATED\nClick the dropdown by tab name in header.\n*Argument:*\n- ${txt_name} - Text of nav tab like Accounts/Leads/Opportunities and so on.'''
        self._log_keyword_start("Click Dropdown By Tab Name In Header")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_tab_cHeader}    Replace String    ${locTemplate_dropdown_tab_cHeader}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_tab_cHeader}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_tab_cHeader", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_tab_cHeader}    ${WAIT}    The dropdown of nav bar '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_tab_cHeader}", "${WAIT}", "The dropdown of nav bar '${txt_name}' is not visible.")
        self._log_step("Click Element Using Javascript    ${dropdown_tab_cHeader}")
        self.run_step("Click Element Using Javascript", "${dropdown_tab_cHeader}")
        self._log_step("Sleep    2s    # Wait option loaded")
        self.run_step("Sleep", "2s", "# Wait option loaded")
        return None

    def click_option_by_name_from_dropdown_list_in_header(self, txt_name= None):
        '''Click Option By Name From Dropdown List In Header - MIGRATED\nClick the option by name with given from dropdown list in header.\n*Argument:*\n- ${txt_name} - Text of option name.'''
        self._log_keyword_start("Click Option By Name From Dropdown List In Header")
        self.set_var("txt_name", txt_name)
        self._log_step("${option_tab_cHeader}    Replace String    ${locTemplate_option_tab_cHeader}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_option_tab_cHeader}", "__NAME__", "${txt_name}")
        self.set_var("option_tab_cHeader", _result)
        self._log_step("Wait Until Element Is Visible     ${option_tab_cHeader}    ${WAIT}    The option '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${option_tab_cHeader}", "${WAIT}", "The option '${txt_name}' is not visible.")
        self._log_step("Click Element Using Javascript    ${option_tab_cHeader}")
        self.run_step("Click Element Using Javascript", "${option_tab_cHeader}")
        return None

    def click_all_dropdown_in_header(self):
        '''Click All Dropdown In Header - MIGRATED\nClick all the dropdown in header.'''
        self._log_keyword_start("Click All Dropdown In Header")
        self._log_step("Wait Until Element Is Visible     ${loc_dropdown_all_cHeader}    ${WAIT}    The all dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_all_cHeader}", "${WAIT}", "The all dropdown is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_dropdown_all_cHeader}")
        self.run_step("Click Element Using Javascript", "${loc_dropdown_all_cHeader}")
        return None

    def input_search_type_in_all_dropdown_in_header(self, type= None):
        '''Input Search Type In All Dropdown In Header - MIGRATED\nInput search type in all dropdown in header.\n*Argument:*\n- ${type} - Text or search type, eg, Acounts, Contacts.'''
        self._log_keyword_start("Input Search Type In All Dropdown In Header")
        self.set_var("type", type)
        self._log_step("Wait Until Element Is Visible     ${loc_field_allDropdown_cHeader}    ${WAIT}    The all dropdown filed is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_field_allDropdown_cHeader}", "${WAIT}", "The all dropdown filed is not visible.")
        self._log_step("Input Text     ${loc_field_allDropdown_cHeader}     ${type}")
        self.run_step("Input Text", "${loc_field_allDropdown_cHeader}", "${type}")
        return None

    def select_option_from_all_dropdown_in_header(self, type= None):
        '''Select Option From All Dropdown In Header - MIGRATED\nSelect search type from all dropdown in header.\n*Argument:*\n- ${type} - Text or search type, eg, Acounts, Contacts.'''
        self._log_keyword_start("Select Option From All Dropdown In Header")
        self.set_var("type", type)
        self._log_step("${option_allDropdown_cHeader}    Replace String    ${locTemplate_option_allDropdown_cHeader}    __TYPE__    ${type}")
        _result = self.run_step("Replace String", "${locTemplate_option_allDropdown_cHeader}", "__TYPE__", "${type}")
        self.set_var("option_allDropdown_cHeader", _result)
        self._log_step("Wait Until Keyword Succeeds     1m   2s    Wait Until Element Is Visible     ${option_allDropdown_cHeader}    ${WAIT}    The option is not visible in header.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Wait Until Element Is Visible", "${option_allDropdown_cHeader}", "${WAIT}", "The option is not visible in header.")
        self._log_step("Click Element     ${option_allDropdown_cHeader}")
        self.run_step("Click Element", "${option_allDropdown_cHeader}")
        return None

    def click_search_button_in_header(self):
        '''Click Search Button In Header - MIGRATED\nClicks the search button in header.'''
        self._log_keyword_start("Click Search Button In Header")
        self._log_step("Scroll To Top Of Page")
        self.page.evaluate("window.scrollTo(0,0)")
        self._log_step("Wait Until Element Is Visible     ${loc_button_search_cHeader}")
        search_button = self._get_locator(self.__loc_button_search_cHeader)
        search_button.wait_for(state="visible")
        self._log_step("Focus search button with JS before click")
        self.page.evaluate(
            "selector => {"
            "const isXpath = selector.startsWith('xpath=');"
            "const value = isXpath ? selector.slice(6) : selector;"
            "let el = null;"
            "if (isXpath) {"
            "  el = document.evaluate(value, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;"
            "} else {"
            "  el = document.querySelector(value);"
            "}"
            "if (el) el.focus();"
            "}",
            self._normalize_selector(self.__loc_button_search_cHeader),
        )
        self._log_step("Click Element Using Javascript    ${loc_button_search_cHeader}")
        search_button.click()
        return None

    def search_text_in_search_bar_in_header(self, searchtext= None):
        '''Search Text In Search Bar In Header - MIGRATED\nSearch text in search bar in header.\n*Argument:*\n- ${searchText} - Search text.'''
        self._log_keyword_start("Search Text In Search Bar In Header")
        self.set_var("searchtext", searchtext)
        self._log_step("Click Search Button In Header")
        self.click_search_button_in_header()
        search_input = self._get_locator(self.__loc_input_searchBar_cHeader)
        is_visible = search_input.first.is_visible()
        self.set_var("isVisible", is_visible)
        if not is_visible:
            self._log_step("Search bar hidden, re-click search button")
            self.click_search_button_in_header()
        self._log_step("Wait Until Element Is Visible     ${loc_input_searchBar_cHeader}")
        search_input.wait_for(state="visible")
        self._log_step("Input Text     ${loc_input_searchBar_cHeader}    ${searchText}")
        search_input.fill("" if searchtext is None else str(searchtext))
        self._log_step("Press Keys    ${loc_input_searchBar_cHeader}   RETURN")
        search_input.press("Enter")
        return None

    def confirm_specific_tab_is_selected_in_header(self, tab= None):
        '''Confirm Specific Tab Is Selected In Header - MIGRATED\nVerify whether specific tab with given is selected or not in header.\n*Argument:*\n- ${tab} - String of tab name.'''
        self._log_keyword_start("Confirm Specific Tab Is Selected In Header")
        self.set_var("tab", tab)
        self._log_step("${link_selectedTab_cHeader}    Replace String    ${locTemplate_link_selectedTab_cHeader}    __TAB__    ${tab}")
        _result = self.run_step("Replace String", "${locTemplate_link_selectedTab_cHeader}", "__TAB__", "${tab}")
        self.set_var("link_selectedTab_cHeader", _result)
        self._log_step("Wait Until Element Is Visible     ${link_selectedTab_cHeader}    ${WAIT}    The '${tab}' tab was not visible to select.")
        self.run_step("Wait Until Element Is Visible", "${link_selectedTab_cHeader}", "${WAIT}", "The '${tab}' tab was not visible to select.")
        return None
