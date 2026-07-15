from library.robot_resource_base import RobotResourceBase


class PageQuoteDetail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pQuoteDetail = "xpath=//h2[contains(text(),'Quote Detail')]"
        self._variables["loc_text_header_pQuoteDetail"] = self.__loc_text_header_pQuoteDetail
        self.__loc_btn_generateContract_pQuoteDetail = "xpath=//input[@value='Generate Contract']"
        self._variables["loc_btn_generateContract_pQuoteDetail"] = self.__loc_btn_generateContract_pQuoteDetail
        self.__locTemplate_text_detailValue_pQuoteDetail = "xpath=//td[contains(.,'__TEXT__')]/following-sibling::td"
        self._variables["locTemplate_text_detailValue_pQuoteDetail"] = self.__locTemplate_text_detailValue_pQuoteDetail
        self.__locTemplate_text_quoteChargeName_pQuoteDetail = "xpath=//div[contains(@class,'bPageBlock')][.//h3[contains(text(),'Quote Charges')]]//a[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_text_quoteChargeName_pQuoteDetail"] = self.__locTemplate_text_quoteChargeName_pQuoteDetail

    def verify_quote_detail_page_loaded(self):
        '''Verify Quote Detail Page Loaded - MIGRATED\nVerifies quote detail page has loaded'''
        self._log_keyword_start("Verify Quote Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pQuoteDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pQuoteDetail}", "${WAIT}")
        return None

    def click_generate_contract_on_quote_detail_page(self):
        '''Click Generate Contract On Quote Detail Page - MIGRATED\nClicks generate contract on quote detail page'''
        self._log_keyword_start("Click Generate Contract On Quote Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_generateContract_pQuoteDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_generateContract_pQuoteDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_generateContract_pQuoteDetail}")
        self.run_step("Click Element", "${loc_btn_generateContract_pQuoteDetail}")
        return None

    def get_detail_value_on_quote_detail_page(self, detail= None):
        '''Get Detail Value On Quote Detail Page - MIGRATED\nReturns the value of a specific detail on quote detail page\n*Argument:*\n- ${detail} - Detail to get value\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get Detail Value On Quote Detail Page")
        self.set_var("detail", detail)
        self._log_step("${locator}    Replace String    ${locTemplate_text_detailValue_pQuoteDetail}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_detailValue_pQuoteDetail}", "__TEXT__", "${detail}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("${value}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def get_quote_charge_name_on_quote_detail_page(self, chargename= None):
        '''Get Quote Charge Name On Quote Detail Page - MIGRATED\nReturns the full name of quote charge name with given text in it\n*Argument:*\n- ${chargeName} - Partial text of quote charge name\n*Returns:*\n- ${fullName} - Full name of quote charge name'''
        self._log_keyword_start("Get Quote Charge Name On Quote Detail Page")
        self.set_var("chargename", chargename)
        self._log_step("${locator}    Replace String    ${locTemplate_text_quoteChargeName_pQuoteDetail}    __TEXT__    ${chargeName}")
        _result = self.run_step("Replace String", "${locTemplate_text_quoteChargeName_pQuoteDetail}", "__TEXT__", "${chargeName}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("${value}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None
