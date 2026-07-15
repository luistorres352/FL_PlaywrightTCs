from library.robot_resource_base import RobotResourceBase


class PageSearchResult(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_block_section_pSearchResult = "xpath=//div[contains(@class,'resultsItem')][.//a[.='__SECTION__']]    #Replace '__SECTION__' with section name"
        self._variables["locTemplate_block_section_pSearchResult"] = self.__locTemplate_block_section_pSearchResult
        self.__locTemplate_link_cell_pSearchResult = "xpath=//div[contains(@class,'listViewContent')]//*[@title='__NAME__']    # Replace '__NAME__' with link name name"
        self._variables["locTemplate_link_cell_pSearchResult"] = self.__locTemplate_link_cell_pSearchResult
        self.__locTemplate_link_specificCell_pSearchResult = "xpath=//div[contains(@class,'resultsItem')][.//a[.='__SECTION__']]//table//a[@title='__NAME__']   #Replace '__SECTION__' with section name, replace '__NAME__' with link name name"
        self._variables["locTemplate_link_specificCell_pSearchResult"] = self.__locTemplate_link_specificCell_pSearchResult

    def confirm_specific_section_is_displayed_on_search_result_page(self, section= None):
        '''Confirm Specific Section Is Displayed On Search Result Page - MIGRATED\nCheck whether the specific section table is displayed on Search Result Page.\n*Argument:*\n- ${section} - Section name.'''
        self._log_keyword_start("Confirm Specific Section Is Displayed On Search Result Page")
        self.set_var("section", section)
        self._log_step("${block_section_pSearchResult}    Replace String    ${locTemplate_block_section_pSearchResult}    __SECTION__    ${section}")
        _result = self.run_step("Replace String", "${locTemplate_block_section_pSearchResult}", "__SECTION__", "${section}")
        self.set_var("block_section_pSearchResult", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Wait Until Element Is Visible     ${block_section_pSearchResult}    ${WAIT}    The '${section}' section is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Wait Until Element Is Visible", "${block_section_pSearchResult}", "${WAIT}", "The '${section}' section is not visible.")
        return None

    def click_specific_link_on_search_result_page(self, link= None):
        '''Click Specific Link On Search Result Page - MIGRATED\nClick the specific link on Search Result Page.\n*Argument:*\n- ${link} - Link name.'''
        self._log_keyword_start("Click Specific Link On Search Result Page")
        self.set_var("link", link)
        self._log_step("${link_cell_pSearchResult}    Replace String    ${locTemplate_link_cell_pSearchResult}    __NAME__    ${link}")
        _result = self.run_step("Replace String", "${locTemplate_link_cell_pSearchResult}", "__NAME__", "${link}")
        self.set_var("link_cell_pSearchResult", _result)
        self._log_step("Wait Until Keyword Succeeds    3m    1s    Wait Until Element Is Visible     ${link_cell_pSearchResult}    ${WAIT}    The '${link}' link is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "3m", "1s", "Wait Until Element Is Visible", "${link_cell_pSearchResult}", "${WAIT}", "The '${link}' link is not visible.")
        self._log_step("Click Element    ${link_cell_pSearchResult}")
        self.run_step("Click Element", "${link_cell_pSearchResult}")
        return None

    def click_link_in_specific_section_on_search_result_page(self, section= None, link= None):
        '''Click Link In Specific Section On Search Result Page - MIGRATED\nClick the specific link in one section on Search Result Page.\n*Argument:*\n- ${section} - Section name.\n- ${link} - Link name.'''
        self._log_keyword_start("Click Link In Specific Section On Search Result Page")
        self.set_var("section", section)
        self.set_var("link", link)
        self._log_step("${link_specificCell_pSearchResult}    Replace String    ${locTemplate_link_specificCell_pSearchResult}    __SECTION__    ${section}")
        _result = self.run_step("Replace String", "${locTemplate_link_specificCell_pSearchResult}", "__SECTION__", "${section}")
        self.set_var("link_specificCell_pSearchResult", _result)
        self._log_step("${link_specificCell_pSearchResult}    Replace String    ${link_specificCell_pSearchResult}    __NAME__    ${link}")
        _result = self.run_step("Replace String", "${link_specificCell_pSearchResult}", "__NAME__", "${link}")
        self.set_var("link_specificCell_pSearchResult", _result)
        self._log_step("${status}    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${link_specificCell_pSearchResult}    ${WAIT}    The '${link}' link in '${section}' section is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${link_specificCell_pSearchResult}", "${WAIT}", "The '${link}' link in '${section}' section is not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}    Reload Page")
        self.run_step("Run Keyword If", "not ${status}", "Reload Page")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${link_specificCell_pSearchResult}    ${WAIT}    The '${link}' link in '${section}' section is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${link_specificCell_pSearchResult}", "${WAIT}", "The '${link}' link in '${section}' section is not visible.")
        self._log_step("Click Element Using Javascript    ${link_specificCell_pSearchResult}")
        self.run_step("Click Element Using Javascript", "${link_specificCell_pSearchResult}")
        return None
