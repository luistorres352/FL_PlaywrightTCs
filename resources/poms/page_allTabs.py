from library.robot_resource_base import RobotResourceBase


class PageAllTabs(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pAllTabs = "xpath=//h1[contains(text(),'All Tabs')]"
        self._variables["loc_text_header_pAllTabs"] = self.__loc_text_header_pAllTabs
        self.__locTemplate_link_tab_pAllTabs = "xpath=//td[contains(@class,'dataCol')]//a[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_link_tab_pAllTabs"] = self.__locTemplate_link_tab_pAllTabs

    def verify_all_tabs_page_loaded(self):
        '''Verify All Tabs Page Loaded - MIGRATED\nVerifies all tab page has loaded'''
        self._log_keyword_start("Verify All Tabs Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pAllTabs}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pAllTabs}", "${WAIT}")
        return None

    def click_tab_by_text_on_all_tabs_page(self, text= None):
        '''Click Tab By Text On All Tabs Page - MIGRATED\nClicks tab link on all tabs page by text\n*Argument:*\n- ${text} - Text of tab to click'''
        self._log_keyword_start("Click Tab By Text On All Tabs Page")
        self.set_var("text", text)
        self._log_step("${locator}    Replace String    ${locTemplate_link_tab_pAllTabs}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_link_tab_pAllTabs}", "__TEXT__", "${text}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None
