from library.robot_resource_base import RobotResourceBase


class PageDfQuote(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pDfQuote = "xpath=//h1[contains(.,'DF Quote')]"
        self._variables["loc_text_header_pDfQuote"] = self.__loc_text_header_pDfQuote
        self.__locTemplate_text_valueByTitle_pDfQuote = "xpath=//td[contains(text(),'__TEXT__')]/following-sibling::td"
        self._variables["locTemplate_text_valueByTitle_pDfQuote"] = self.__locTemplate_text_valueByTitle_pDfQuote
        self.__locTemplate_text_dfQuoteLine_pQuoteDetail = "xpath=//div[contains(@class,'bPageBlock')][.//h3[contains(text(),'Quote')]]//a[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_text_dfQuoteLine_pQuoteDetail"] = self.__locTemplate_text_dfQuoteLine_pQuoteDetail

    def verify_df_quote_page_loaded(self):
        '''Verify DF Quote Page Loaded - MIGRATED\nVerifies DF quote page has loaded'''
        self._log_keyword_start("Verify DF Quote Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pDfQuote}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pDfQuote}", "${WAIT}")
        return None

    def get_detail_value_on_df_quote_page(self, detail= None):
        '''Get Detail Value On DF Quote Page - MIGRATED\nReturns text of the detail on DF quotel page\n*Argument:*\n- ${detail} - Title of detail to get\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get Detail Value On DF Quote Page")
        self.set_var("detail", detail)
        self._log_step("${text_valueByTitle_pDfQuote}    Replace String    ${locTemplate_text_valueByTitle_pDfQuote}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_valueByTitle_pDfQuote}", "__TEXT__", "${detail}")
        self.set_var("text_valueByTitle_pDfQuote", _result)
        self._log_step("Wait Until Element Is Visible    ${text_valueByTitle_pDfQuote}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${text_valueByTitle_pDfQuote}", "${WAIT}")
        self._log_step("${value}    Get Text    ${text_valueByTitle_pDfQuote}")
        _result = self.run_step("Get Text", "${text_valueByTitle_pDfQuote}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def get_df_quote_line_name_on_df_quote_page(self, quotename= None):
        '''Get DF Quote Line Name On DF Quote Page - MIGRATED\nReturns the full name of DF Quote Line name with given text in it\n*Argument:*\n- ${quoteName} - Partial text of quote line\n*Returns:*\n- ${fullName} - Full name of quote line'''
        self._log_keyword_start("Get DF Quote Line Name On DF Quote Page")
        self.set_var("quotename", quotename)
        self._log_step("${locator}    Replace String    ${locTemplate_text_dfQuoteLine_pQuoteDetail}    __TEXT__    ${quoteName}")
        _result = self.run_step("Replace String", "${locTemplate_text_dfQuoteLine_pQuoteDetail}", "__TEXT__", "${quoteName}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("${value}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None
