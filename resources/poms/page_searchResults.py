from library.robot_resource_base import RobotResourceBase


class PageSearchResults(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pSearchResults = "xpath=//h1[contains(text(),'Search Results')]"
        self._variables["loc_text_header_pSearchResults"] = self.__loc_text_header_pSearchResults
        self.__locTemplate_link_account_pSearchResults = "xpath=(//div[contains(@class,'accountBlock')]//tr[contains(@class,'dataRow')]/th/a[contains(text(),'__TEXT__')])"
        self._variables["locTemplate_link_account_pSearchResults"] = self.__locTemplate_link_account_pSearchResults
        self.__loc_a_accountNames_pSearchResults = "xpath=(//div[contains(@class,\"resultsItem\")][./div[contains(@class,\"slds-page-header\")][contains(.,\"Accounts\")]]//a[@data-refid])"
        self._variables["loc_a_accountNames_pSearchResults"] = self.__loc_a_accountNames_pSearchResults

    def verify_search_results_page_loaded(self):
        '''Verify Search Results Page Loaded - MIGRATED\nVerifies search results page loaded'''
        self._log_keyword_start("Verify Search Results Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pSearchResults}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pSearchResults}", "${WAIT}")
        return None

    def click_account_link_on_search_results_page(self, accountname= None):
        '''Click Account Link On Search Results Page - MIGRATED\nClicks account link on search results page'''
        self._log_keyword_start("Click Account Link On Search Results Page")
        self.set_var("accountname", accountname)
        self._log_step("${locator}    Replace String    ${locTemplate_link_account_pSearchResults}    __TEXT__    ${accountName}")
        _result = self.run_step("Replace String", "${locTemplate_link_account_pSearchResults}", "__TEXT__", "${accountName}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_random_account_name_on_search_results_page(self):
        '''Click Random Account Name On Search Results Page - MIGRATED\nClicks a Random Account Name link displayed'''
        self._log_keyword_start("Click Random Account Name On Search Results Page")
        self._log_step("Wait Until Element Is Visible    ${loc_a_accountNames_pSearchResults}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_a_accountNames_pSearchResults}", "${WAIT}")
        self._log_step("${count}    Get Element Count    ${loc_a_accountNames_pSearchResults}")
        _result = self.run_step("Get Element Count", "${loc_a_accountNames_pSearchResults}")
        self.set_var("count", _result)
        self._log_step("${randIndex}    Generate Random Number    1    ${count}")
        _result = self.run_step("Generate Random Number", "1", "${count}")
        self.set_var("randIndex", _result)
        self._log_step("${locator}    Set Variable    ${loc_a_accountNames_pSearchResults}\\[${randIndex}]")
        _result = self.run_step("Set Variable", "${loc_a_accountNames_pSearchResults}\\[${randIndex}]")
        self.set_var("locator", _result)
        self._log_step("${text}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("text", _result)
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        self._log_step("Return From Keyword    ${text.strip()}")
        self.run_step("Return From Keyword", "${text.strip()}")
        return None
