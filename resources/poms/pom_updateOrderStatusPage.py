from library.robot_resource_base import RobotResourceBase


class PomUpdateOrderStatusPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_uosStatusDropdown = "xpath=//tr[./th[.='Status']]//select    # uos = Update Order Status"
        self._variables["loc_uosStatusDropdown"] = self.__loc_uosStatusDropdown
        self.__loc_uosCurrentServiceEndDateLink = "xpath=//tr[./th//label[.='Service End Date']]//a"
        self._variables["loc_uosCurrentServiceEndDateLink"] = self.__loc_uosCurrentServiceEndDateLink
        self.__loc_uosPrimaryCancelReasonDropdown = "xpath=//tr[./th[.='Primary Cancel Reason']]//select"
        self._variables["loc_uosPrimaryCancelReasonDropdown"] = self.__loc_uosPrimaryCancelReasonDropdown
        self.__loc_uosSecondaryCancelReasonDropdown = "xpath=//tr[./th[.='Secondary Cancel Reason']]//select"
        self._variables["loc_uosSecondaryCancelReasonDropdown"] = self.__loc_uosSecondaryCancelReasonDropdown
        self.__loc_uosSaveButton = "css=input[value='Save']"
        self._variables["loc_uosSaveButton"] = self.__loc_uosSaveButton

    def verify_update_order_status_page_loaded(self):
        '''Verify Update Order Status Page Loaded - MIGRATED\nVerifies that the Update Order Status Page is displayed.'''
        self._log_keyword_start("Verify Update Order Status Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    location should contain    updateOrderStatus")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "location should contain", "updateOrderStatus")
        return None

    def select_status_in_uos_page(self, status= None):
        '''Select Status In UOS Page - MIGRATED\nSelects a status from the Status drop down in the Update Order Status page.\nArguments:\n| ${status} | Status label | --None--, In Progress, Cancelled, Suspended |'''
        self._log_keyword_start("Select Status In UOS Page")
        self.set_var("status", status)
        self._log_step("wait until element is visible    ${loc_uosStatusDropdown}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosStatusDropdown}", "${WAIT}")
        self._log_step("Select From List By Label    ${loc_uosStatusDropdown}    ${status}")
        self.run_step("Select From List By Label", "${loc_uosStatusDropdown}", "${status}")
        return None

    def click_current_date_in_service_end_date_for_uos_page(self):
        '''Click Current Date In Service End Date For UOS Page - MIGRATED\nClicks on the current date link for Service End Date field in the Update Order Status page.'''
        self._log_keyword_start("Click Current Date In Service End Date For UOS Page")
        self._log_step("wait until element is visible    ${loc_uosCurrentServiceEndDateLink}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosCurrentServiceEndDateLink}", "${WAIT}")
        self._log_step("click element    ${loc_uosCurrentServiceEndDateLink}")
        self.run_step("click element", "${loc_uosCurrentServiceEndDateLink}")
        return None

    def select_primary_cancel_reason_in_uos_page(self, reason= None):
        '''Select Primary Cancel Reason In UOS Page - MIGRATED\nSelects primary cancel reason from the drop down in the Update Order Status page.\nArguments:\n| ${status} | Status label | eg. --None--, Buyers Remorse, Out of Business, etc |'''
        self._log_keyword_start("Select Primary Cancel Reason In UOS Page")
        self.set_var("reason", reason)
        self._log_step("wait until element is visible    ${loc_uosPrimaryCancelReasonDropdown}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosPrimaryCancelReasonDropdown}", "${WAIT}")
        self._log_step("Select From List By Label    ${loc_uosPrimaryCancelReasonDropdown}    ${reason}")
        self.run_step("Select From List By Label", "${loc_uosPrimaryCancelReasonDropdown}", "${reason}")
        return None

    def select_secondary_cancel_reason_in_uos_page(self, reason= None):
        '''Select Secondary Cancel Reason In UOS Page - MIGRATED\nSelects secondary cancel reason from the drop down in the Update Order Status page.\nNote: Secondary Cancel Reason is dependent on the Primary Reason.\nArguments:\n| ${status} | Status label | eg. --None--, More Communication, Hosting Old Site, etc |'''
        self._log_keyword_start("Select Secondary Cancel Reason In UOS Page")
        self.set_var("reason", reason)
        self._log_step("wait until element is visible    ${loc_uosSecondaryCancelReasonDropdown}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosSecondaryCancelReasonDropdown}", "${WAIT}")
        self._log_step("Select From List By Label    ${loc_uosSecondaryCancelReasonDropdown}    ${reason}")
        self.run_step("Select From List By Label", "${loc_uosSecondaryCancelReasonDropdown}", "${reason}")
        return None

    def click_save_button_in_uos_page(self):
        '''Click Save Button In UOS Page - MIGRATED\nClicks the Save button in Update Order Status page'''
        self._log_keyword_start("Click Save Button In UOS Page")
        self._log_step("wait until element is visible    ${loc_uosSaveButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosSaveButton}", "${WAIT}")
        self._log_step("click element    ${loc_uosSaveButton}")
        self.run_step("click element", "${loc_uosSaveButton}")
        self._log_step("FOR    ${index}    IN RANGE    20    # Need to wait for cases and tasks to be verified")
        self.run_step("FOR", "${index}", "IN RANGE", "20", "# Need to wait for cases and tasks to be verified")
        self._log_step("${onOrderDetailPage}    Run Keyword And Return Status    Wait Until Keyword Succeeds    60s    5s    Verify Orders Detail Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "60s", "5s", "Verify Orders Detail Page Loaded")
        self.set_var("onOrderDetailPage", _result)
        self._log_step("Return From Keyword If    ${onOrderDetailPage}")
        self.run_step("Return From Keyword If", "${onOrderDetailPage}")
        self._log_step("Run Keyword And Ignore Error    Wait Until Keyword Succeeds    ${WAIT}    1    click element    ${loc_uosSaveButton}")
        self.run_step("Run Keyword And Ignore Error", "Wait Until Keyword Succeeds", "${WAIT}", "1", "click element", "${loc_uosSaveButton}")
        self._log_step("END")
        self.run_step("END")
        return None

    def get_service_end_date_field_for_uos_page(self):
        '''Get Service End Date Field For UOS Page - MIGRATED\nReturns the Service End Date field in the Update Order Status page.'''
        self._log_keyword_start("Get Service End Date Field For UOS Page")
        self._log_step("wait until element is visible    ${loc_uosCurrentServiceEndDateLink}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_uosCurrentServiceEndDateLink}", "${WAIT}")
        self._log_step("${text}=    get text    ${loc_uosCurrentServiceEndDateLink}")
        _result = self.run_step("get text", "${loc_uosCurrentServiceEndDateLink}")
        self.set_var("text", _result)
        self._log_step("[Return]    ${text}")
        self.run_step("[Return]", "${text}")
        return None
