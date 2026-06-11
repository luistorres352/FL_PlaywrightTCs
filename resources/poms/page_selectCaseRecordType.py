from library.robot_resource_base import RobotResourceBase


class PageSelectCaseRecordType(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_txt_title_pSelectCaseRecordType = "xpath=//h2[text()=' Select Case Record Type']"
        self._variables["loc_txt_title_pSelectCaseRecordType"] = self.__loc_txt_title_pSelectCaseRecordType
        self.__loc_btn_continue_pSelectCaseRecordType = "xpath=//input[@title='Continue']"
        self._variables["loc_btn_continue_pSelectCaseRecordType"] = self.__loc_btn_continue_pSelectCaseRecordType

    def verify_select_case_record_type_page_loaded(self):
        '''Verify Select Case Record Type Page Loaded - MIGRATED\nVerifies that Select Case Record Type page is loaded.'''
        self._log_keyword_start("Verify Select Case Record Type Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_txt_title_pSelectCaseRecordType}    ${WAIT}    Select Case Record Type page can't be loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_txt_title_pSelectCaseRecordType}", "${WAIT}", "Select Case Record Type page can't be loaded.")
        return None

    def click_continue_button_on_select_case_record_type_page(self):
        '''Click Continue Button On Select Case Record Type Page - MIGRATED\nClicks 'Continue' button on Select Case Record Type page.'''
        self._log_keyword_start("Click Continue Button On Select Case Record Type Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_continue_pSelectCaseRecordType}    ${WAIT}    'Continue' button is not visible on Select Case Record Type page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_continue_pSelectCaseRecordType}", "${WAIT}", "'Continue' button is not visible on Select Case Record Type page.")
        self._log_step("Click Element    ${loc_btn_continue_pSelectCaseRecordType}")
        self.run_step("Click Element", "${loc_btn_continue_pSelectCaseRecordType}")
        return None
