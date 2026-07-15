from library.robot_resource_base import RobotResourceBase


class PomCasesHomePage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_recentCasesTitle_pCasesHomepage = "xpath=//td[@class='pbTitle']//*[text()='Recent Cases']"
        self._variables["loc_text_recentCasesTitle_pCasesHomepage"] = self.__loc_text_recentCasesTitle_pCasesHomepage
        self.__loc_btn_viewGo_pCasesHomepage = "css=input[name='go']"
        self._variables["loc_btn_viewGo_pCasesHomepage"] = self.__loc_btn_viewGo_pCasesHomepage
        self.__loc_dropdown_view_pCasesHomepage = "id=fcf"
        self._variables["loc_dropdown_view_pCasesHomepage"] = self.__loc_dropdown_view_pCasesHomepage
        self.__locTemplate_link_caseNumberByIndex_pCasesHomepage = "xpath=(//div[contains(@id, 'CASE_NUMBER')]/a)[index]    # Replace index with the index of the case to be selected."
        self._variables["locTemplate_link_caseNumberByIndex_pCasesHomepage"] = self.__locTemplate_link_caseNumberByIndex_pCasesHomepage
        self.__locTemplate_block_caseChartTitle_pCasesHomepage = "xpath=//div[contains(@title,'__TEXT__')]"
        self._variables["locTemplate_block_caseChartTitle_pCasesHomepage"] = self.__locTemplate_block_caseChartTitle_pCasesHomepage
        self.__locTemplate_link_subject_pCaseHomepage = "xpath=//div[contains(@id,'CASE')]/a/span[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_link_subject_pCaseHomepage"] = self.__locTemplate_link_subject_pCaseHomepage
        self.__loc_btn_new_pCasesHome = "xpath=//input[@value=' New ']"
        self._variables["loc_btn_new_pCasesHome"] = self.__loc_btn_new_pCasesHome

    def verify_cases_home_page_loaded(self):
        '''Verify Cases Home Page Loaded - MIGRATED\nVerifies the Cases Home Page has loaded and is ready to be interacted with.'''
        self._log_keyword_start("Verify Cases Home Page Loaded")
        self._log_step("Wait Until Element Is Enabled    ${loc_text_recentCasesTitle_pCasesHomepage}    ${WAIT}")
        self.run_step("Wait Until Element Is Enabled", "${loc_text_recentCasesTitle_pCasesHomepage}", "${WAIT}")
        return None

    def select_view_option_on_cases_homepage(self, viewoption= None):
        '''Select View Option On Cases Homepage - MIGRATED\nSelects the view option that is passed in from the dropdown above the cases table.'''
        self._log_keyword_start("Select View Option On Cases Homepage")
        self.set_var("viewoption", viewoption)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_view_pCasesHomepage}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_view_pCasesHomepage}")
        self._log_step("Select From List    ${loc_dropdown_view_pCasesHomepage}    ${viewOption}")
        self.run_step("Select From List", "${loc_dropdown_view_pCasesHomepage}", "${viewOption}")
        return None

    def click_view_go_button_on_cases_homepage(self):
        '''Click View Go Button On Cases Homepage - MIGRATED\nClicks the Go Button above the cases table to apply the select view option.'''
        self._log_keyword_start("Click View Go Button On Cases Homepage")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_viewGo_pCasesHomepage}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_viewGo_pCasesHomepage}")
        self._log_step("Click Element    ${loc_btn_viewGo_pCasesHomepage}")
        self.run_step("Click Element", "${loc_btn_viewGo_pCasesHomepage}")
        return None

    def click_case_number_link_by_index_on_cases_homepage(self, index= None):
        '''Click Case Number Link By Index On Cases Homepage - MIGRATED\nClicks the case number link in the left of the cases table at the index that is passed in.\nArguments\n| ${index} | The index of the case number to click |'''
        self._log_keyword_start("Click Case Number Link By Index On Cases Homepage")
        self.set_var("index", index)
        self._log_step("${locator}=    Replace String    ${locTemplate_link_caseNumberByIndex_pCasesHomepage}    index    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_link_caseNumberByIndex_pCasesHomepage}", "index", "${index}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def sort_cases_on_cases_homepage(self, option= None, direction= None):
        '''Sort Cases On Cases Homepage - MIGRATED\nSorts the cases by given option with different direction on cases homepage\n*Argument:*\n- ${option} - Option to sort cases by\n- ${direction} - DESC or ASC'''
        self._log_keyword_start("Sort Cases On Cases Homepage")
        self.set_var("option", option)
        self.set_var("direction", direction)
        self._log_step("${block_caseChartTitle_pCasesHomepage}    Replace String    ${locTemplate_block_caseChartTitle_pCasesHomepage}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${locTemplate_block_caseChartTitle_pCasesHomepage}", "__TEXT__", "${option}")
        self.set_var("block_caseChartTitle_pCasesHomepage", _result)
        self._log_step("Wait Until Element Is Visible    ${block_caseChartTitle_pCasesHomepage}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${block_caseChartTitle_pCasesHomepage}", "${WAIT}")
        self._log_step("Click Element    ${block_caseChartTitle_pCasesHomepage}")
        self.run_step("Click Element", "${block_caseChartTitle_pCasesHomepage}")
        self._log_step("${currentDirection}    Get Element Attribute    ${block_caseChartTitle_pCasesHomepage}/parent::td    class")
        _result = self.run_step("Get Element Attribute", "${block_caseChartTitle_pCasesHomepage}/parent::td", "class")
        self.set_var("currentDirection", _result)
        self._log_step("Return From Keyword If    \"${direction}\" in \"${currentDirection}\"")
        self.run_step("Return From Keyword If", "\"${direction}\" in \"${currentDirection}\"")
        self._log_step("Click Element    ${block_caseChartTitle_pCasesHomepage}")
        self.run_step("Click Element", "${block_caseChartTitle_pCasesHomepage}")
        return None

    def click_subject_link_by_text_on_case_homepage(self, text= None):
        '''Click Subject Link By Text On Case Homepage - MIGRATED\nClicks subject link by text on case homepage\n*Argument:*\n- ${text} - Text of link to click'''
        self._log_keyword_start("Click Subject Link By Text On Case Homepage")
        self.set_var("text", text)
        self._log_step("${locator}    Replace String    ${locTemplate_link_subject_pCaseHomepage}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_link_subject_pCaseHomepage}", "__TEXT__", "${text}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_new_button_on_cases_homepage(self):
        '''Click New Button On Cases Homepage - MIGRATED\nClicks 'New' button on Cases Homepage.'''
        self._log_keyword_start("Click New Button On Cases Homepage")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_new_pCasesHome}    ${WAIT}    'New' button is not visible on Cases Homepage.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_new_pCasesHome}", "${WAIT}", "'New' button is not visible on Cases Homepage.")
        self._log_step("Click Element    ${loc_btn_new_pCasesHome}")
        self.run_step("Click Element", "${loc_btn_new_pCasesHome}")
        return None
