from library.robot_resource_base import RobotResourceBase


class PageUpDown(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pUpDown = "xpath=//h2[contains(text(),'Up/Down')]"
        self._variables["loc_text_header_pUpDown"] = self.__loc_text_header_pUpDown
        self.__loc_btn_save_pUpDown = "xpath=//input[@value='Save']"
        self._variables["loc_btn_save_pUpDown"] = self.__loc_btn_save_pUpDown

    def verify_up_down_page_loaded(self):
        '''Verify Up Down Page Loaded - MIGRATED\nVerifies up/down grade order page loaded'''
        self._log_keyword_start("Verify Up Down Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pUpDown}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pUpDown}", "${WAIT}")
        return None

    def click_save_btn_on_up_down_page(self):
        '''Click Save Btn On Up Down Page - MIGRATED\nClicks save button on up/down page'''
        self._log_keyword_start("Click Save Btn On Up Down Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pUpDown}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pUpDown}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pUpDown}")
        self.run_step("Click Element", "${loc_btn_save_pUpDown}")
        self._log_step("Wait Until Element Is Not Visible    ${loc_btn_save_pUpDown}    ${WAIT}")
        self.run_step("Wait Until Element Is Not Visible", "${loc_btn_save_pUpDown}", "${WAIT}")
        return None
