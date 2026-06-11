from library.robot_resource_base import RobotResourceBase


class PageBaseOrderDetail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pBaseOrderDetail = "xpath=//h2[contains(text(),'Base Order Detail')]"
        self._variables["loc_text_header_pBaseOrderDetail"] = self.__loc_text_header_pBaseOrderDetail
        self.__locTemplate_text_orderStatus_pBaseOrderDetail = "xpath=//td[contains(@class,'dataCell')][contains(text(),'__TEXT__')]"
        self._variables["locTemplate_text_orderStatus_pBaseOrderDetail"] = self.__locTemplate_text_orderStatus_pBaseOrderDetail

    def verify_base_order_detail_page_loaded(self):
        '''Verify Base Order Detail Page Loaded - MIGRATED\nVerifies base order detail page loaded'''
        self._log_keyword_start("Verify Base Order Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pBaseOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pBaseOrderDetail}", "${WAIT}")
        return None

    def confirm_base_order_status_is_as_expected(self, expectedstatus= None):
        '''Confirm Base Order Status Is As Expected - MIGRATED\nReturns boolean whether base order's status is as expected'''
        self._log_keyword_start("Confirm Base Order Status Is As Expected")
        self.set_var("expectedstatus", expectedstatus)
        self._log_step("${text_orderStatus_pBaseOrderDetail}    Replace String    ${locTemplate_text_orderStatus_pBaseOrderDetail}    __TEXT__    ${expectedStatus}")
        _result = self.run_step("Replace String", "${locTemplate_text_orderStatus_pBaseOrderDetail}", "__TEXT__", "${expectedStatus}")
        self.set_var("text_orderStatus_pBaseOrderDetail", _result)
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible    ${text_orderStatus_pBaseOrderDetail}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${text_orderStatus_pBaseOrderDetail}")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None
