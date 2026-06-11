from library.robot_resource_base import RobotResourceBase


class PomHomePage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_textbox_search_pHomepage = "xpath=//input[@id='phSearchInput']"
        self._variables["loc_textbox_search_pHomepage"] = self.__loc_textbox_search_pHomepage
        self.__loc_searchButton = "xpath=//input[@id='phSearchButton']"
        self._variables["loc_searchButton"] = self.__loc_searchButton
        self.__loc_dashboardWidget = "css=.bMyTask"
        self._variables["loc_dashboardWidget"] = self.__loc_dashboardWidget

    def verify_home_page_loaded(self):
        '''Verify Home Page Loaded - MIGRATED\nVerifies that the Home Page loaded.'''
        self._log_keyword_start("Verify Home Page Loaded")
        self._log_step("${isClassic}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_dashboardWidget}    ${WAIT}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_dashboardWidget}", "${WAIT}")
        self.set_var("isClassic", _result)
        self._log_step("Run Keyword If    not ${isClassic}    Switch To Salesforce Classic View")
        self.run_step("Run Keyword If", "not ${isClassic}", "Switch To Salesforce Classic View")
        self._log_step("Wait Until Element Is Visible    ${loc_dashboardWidget}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dashboardWidget}", "${WAIT}")
        return None

    def enter_text_into_search_field_on_homepage(self, text= None):
        '''Enter Text Into Search Field On Homepage - MIGRATED\nEnters text into search field on homepage\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Text Into Search Field On Homepage")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_search_pHomepage}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_search_pHomepage}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_search_pHomepage}    ${text}")
        self.run_step("Input Text", "${loc_textbox_search_pHomepage}", "${text}")
        return None
