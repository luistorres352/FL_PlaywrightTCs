from library.robot_resource_base import RobotResourceBase


class PageNewQuote(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_dropdown_billToContact_pNewQuote = "xpath=//tr[./td/label[contains(.,'Bill To Contact')]]//select"
        self._variables["loc_dropdown_billToContact_pNewQuote"] = self.__loc_dropdown_billToContact_pNewQuote
        self.__locTemplate_btn_byText_pNewQuote = "xpath=//input[@value='__TEXT__']"
        self._variables["locTemplate_btn_byText_pNewQuote"] = self.__locTemplate_btn_byText_pNewQuote

    def verify_new_quote_page_loaded(self):
        '''Verify New Quote Page Loaded - MIGRATED\nVerifies new quote page has loaded'''
        self._log_keyword_start("Verify New Quote Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_billToContact_pNewQuote}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_billToContact_pNewQuote}", "${WAIT}")
        return None

    def select_option_in_bill_to_contact_dropdown_on_new_quote_page(self, index= None):
        '''Select Option In Bill To Contact Dropdown On New Quote Page - MIGRATED\nSelects option in bill to contact dropdown on new quote page\n*Argument:*\n- ${index} - Index of option to select'''
        self._log_keyword_start("Select Option In Bill To Contact Dropdown On New Quote Page")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_billToContact_pNewQuote}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_billToContact_pNewQuote}", "${WAIT}")
        self._log_step("Select From List By Index    ${loc_dropdown_billToContact_pNewQuote}    ${index}")
        self.run_step("Select From List By Index", "${loc_dropdown_billToContact_pNewQuote}", "${index}")
        return None

    def click_button_on_new_quote_page(self, text= None):
        '''Click Button On New Quote Page - MIGRATED\nClicks button on new quote page by text\n*Argument:*\n- ${text} - Next of Finish'''
        self._log_keyword_start("Click Button On New Quote Page")
        self.set_var("text", text)
        self._log_step("${btnLocator}    Replace String    ${locTemplate_btn_byText_pNewQuote}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_btn_byText_pNewQuote}", "__TEXT__", "${text}")
        self.set_var("btnLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${btnLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btnLocator}", "${WAIT}")
        self._log_step("Click Element    ${btnLocator}")
        self.run_step("Click Element", "${btnLocator}")
        return None
