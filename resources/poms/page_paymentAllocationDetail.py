from library.robot_resource_base import RobotResourceBase


class PagePaymentAllocationDetail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pPaymentAllocation = "xpath=//h2[contains(text(),'Payment Allocation Detail')]"
        self._variables["loc_text_header_pPaymentAllocation"] = self.__loc_text_header_pPaymentAllocation
        self.__locTemplate_text_detailValue_pPaymentAllocation = "xpath=//td[contains(text(),'__TEXT__')]/following-sibling::td/div"
        self._variables["locTemplate_text_detailValue_pPaymentAllocation"] = self.__locTemplate_text_detailValue_pPaymentAllocation

    def verify_payment_allocation_page_loaded(self):
        '''Verify Payment Allocation Page Loaded - MIGRATED\nVerifies payment allocation page loaded'''
        self._log_keyword_start("Verify Payment Allocation Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pPaymentAllocation}    ${WAIT}    Payment allocation detail page header is not displayed")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pPaymentAllocation}", "${WAIT}", "Payment allocation detail page header is not displayed")
        return None

    def get_detail_value_on_payment_allocation_page(self, detail= None):
        '''Get Detail Value On Payment Allocation Page - MIGRATED\nReturns the value of the given detail on payment allocation page\n*Argument:*\n- ${detail} - Detail to get value from\n*Returns:*\n- ${value} - Value of the specific detail'''
        self._log_keyword_start("Get Detail Value On Payment Allocation Page")
        self.set_var("detail", detail)
        self._log_step("${text_detailValue_pPaymentAllocation}    Replace String    ${locTemplate_text_detailValue_pPaymentAllocation}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_detailValue_pPaymentAllocation}", "__TEXT__", "${detail}")
        self.set_var("text_detailValue_pPaymentAllocation", _result)
        self._log_step("Wait Until Element Is Visible    ${text_detailValue_pPaymentAllocation}    ${WAIT}    Value for \"${detail}\" is not displayed")
        self.run_step("Wait Until Element Is Visible", "${text_detailValue_pPaymentAllocation}", "${WAIT}", "Value for \"${detail}\" is not displayed")
        self._log_step("${value}    Get Text    ${text_detailValue_pPaymentAllocation}")
        _result = self.run_step("Get Text", "${text_detailValue_pPaymentAllocation}")
        self.set_var("value", _result)
        self._log_step("${value}    Fetch From Right    ${value}    $")
        _result = self.run_step("Fetch From Right", "${value}", "$")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None
