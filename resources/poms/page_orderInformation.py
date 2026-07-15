from library.robot_resource_base import RobotResourceBase


class PageOrderInformation(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pOrderInformation = "xpath=//h3[contains(text(),'Order Information')]"
        self._variables["loc_text_header_pOrderInformation"] = self.__loc_text_header_pOrderInformation
        self.__loc_link_suspensionStartDateCurrentDate_pOrderInformation = "xpath=(//tr[./th/label[contains(text(),'Suspension Start Date')]]//span[contains(@class,'dateFormat')]/a)[2]"
        self._variables["loc_link_suspensionStartDateCurrentDate_pOrderInformation"] = self.__loc_link_suspensionStartDateCurrentDate_pOrderInformation
        self.__loc_textbox_suspensionEndDate_pOrderInformation = "xpath=//tr[./th/label[contains(text(),'Suspension End Date')]]//input"
        self._variables["loc_textbox_suspensionEndDate_pOrderInformation"] = self.__loc_textbox_suspensionEndDate_pOrderInformation
        self.__loc_btn_saveThisPage_pOrderInformation = "xpath=//input[@value='Save(this page only)']"
        self._variables["loc_btn_saveThisPage_pOrderInformation"] = self.__loc_btn_saveThisPage_pOrderInformation
        self.__loc_dropdown_primaryCancelReason_pOrderInformation = "xpath=//tr[./th[label[contains(text(),'Primary Cancel Reason')]]]//select"
        self._variables["loc_dropdown_primaryCancelReason_pOrderInformation"] = self.__loc_dropdown_primaryCancelReason_pOrderInformation
        self.__loc_dropdown_secondaryCancelReason_pOrderInformation = "xpath=(//tr[./th[label[contains(text(),'Primary Cancel Reason')]]]//select)[2]"
        self._variables["loc_dropdown_secondaryCancelReason_pOrderInformation"] = self.__loc_dropdown_secondaryCancelReason_pOrderInformation

    def verify_order_information_page_loaded(self):
        '''Verify Order Information Page Loaded - MIGRATED\nVerifies order information page has loaded'''
        self._log_keyword_start("Verify Order Information Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pOrderInformation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pOrderInformation}", "${WAIT}")
        return None

    def click_current_date_in_suspension_start_date_on_order_information_page(self):
        '''Click Current Date In Suspension Start Date On Order Information Page - MIGRATED\nClicks the current date link beside suspension start date on order information page'''
        self._log_keyword_start("Click Current Date In Suspension Start Date On Order Information Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_suspensionStartDateCurrentDate_pOrderInformation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_suspensionStartDateCurrentDate_pOrderInformation}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_suspensionStartDateCurrentDate_pOrderInformation}")
        self.run_step("Click Element", "${loc_link_suspensionStartDateCurrentDate_pOrderInformation}")
        return None

    def enter_date_into_suspension_end_date_on_order_information_page(self, date= None):
        '''Enter Date Into Suspension End Date On Order Information Page - MIGRATED\nEnters date into suspension end date field on order information page\n*Argument:*\n- ${date} - Date to enter'''
        self._log_keyword_start("Enter Date Into Suspension End Date On Order Information Page")
        self.set_var("date", date)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_suspensionEndDate_pOrderInformation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_suspensionEndDate_pOrderInformation}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_suspensionEndDate_pOrderInformation}    ${date}")
        self.run_step("Input Text", "${loc_textbox_suspensionEndDate_pOrderInformation}", "${date}")
        return None

    def click_save_this_page_btn_on_order_information_page(self):
        '''Click Save This Page Btn On Order Information Page - MIGRATED\nClicks Save (This page only) button on order information page'''
        self._log_keyword_start("Click Save This Page Btn On Order Information Page")
        self._log_step("wait until element is visible    ${loc_btn_saveThisPage_pOrderInformation}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_btn_saveThisPage_pOrderInformation}", "${WAIT}")
        self._log_step("click element    ${loc_btn_saveThisPage_pOrderInformation}")
        self.run_step("click element", "${loc_btn_saveThisPage_pOrderInformation}")
        self._log_step("FOR    ${index}    IN RANGE    20    # Need to wait for cases and tasks to be verified")
        self.run_step("FOR", "${index}", "IN RANGE", "20", "# Need to wait for cases and tasks to be verified")
        self._log_step("${onOrderDetailPage}    Run Keyword And Return Status    Wait Until Keyword Succeeds    60s    5s    Verify Orders Detail Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "60s", "5s", "Verify Orders Detail Page Loaded")
        self.set_var("onOrderDetailPage", _result)
        self._log_step("Return From Keyword If    ${onOrderDetailPage}")
        self.run_step("Return From Keyword If", "${onOrderDetailPage}")
        self._log_step("Run Keyword And Ignore Error    Wait Until Keyword Succeeds    ${WAIT}    1    click element    ${loc_btn_saveThisPage_pOrderInformation}")
        self.run_step("Run Keyword And Ignore Error", "Wait Until Keyword Succeeds", "${WAIT}", "1", "click element", "${loc_btn_saveThisPage_pOrderInformation}")
        self._log_step("END")
        self.run_step("END")
        return None

    def select_primary_cancel_reason_on_order_info_page(self, option= None):
        '''Select Primary Cancel Reason On Order Info Page - MIGRATED\nSelects option in primary cancel reason by text on order information page\n*Argument:*\n- ${option} - String of option to select'''
        self._log_keyword_start("Select Primary Cancel Reason On Order Info Page")
        self.set_var("option", option)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_primaryCancelReason_pOrderInformation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_primaryCancelReason_pOrderInformation}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_primaryCancelReason_pOrderInformation}    ${option}")
        self.run_step("Select From List", "${loc_dropdown_primaryCancelReason_pOrderInformation}", "${option}")
        return None

    def select_secondary_cancel_reason_on_order_info_page(self, option= None):
        '''Select Secondary Cancel Reason On Order Info Page - MIGRATED\nSelects secondary cancel reason on order information page\n*Argument:*\n- ${option} - Text of option to select'''
        self._log_keyword_start("Select Secondary Cancel Reason On Order Info Page")
        self.set_var("option", option)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_secondaryCancelReason_pOrderInformation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_secondaryCancelReason_pOrderInformation}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_secondaryCancelReason_pOrderInformation}    ${option}")
        self.run_step("Select From List", "${loc_dropdown_secondaryCancelReason_pOrderInformation}", "${option}")
        return None
