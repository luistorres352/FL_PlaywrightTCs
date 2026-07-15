from library.robot_resource_base import RobotResourceBase


class PageNewEvent(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pNewEvent = "xpath=//h1[contains(text(),'New Event')]"
        self._variables["loc_text_header_pNewEvent"] = self.__loc_text_header_pNewEvent
        self.__loc_dropdown_recordType_pNewEvent = "css=select#p3"
        self._variables["loc_dropdown_recordType_pNewEvent"] = self.__loc_dropdown_recordType_pNewEvent
        self.__loc_btn_continue_pNewEvent = "xpath=//input[@value='Continue']"
        self._variables["loc_btn_continue_pNewEvent"] = self.__loc_btn_continue_pNewEvent
        self.__locTemplate_dropdown_byFieldText_pNewEvent = "xpath=//tr[./td/label[contains(text(),'__TEXT__')]]/td[2]//select"
        self._variables["locTemplate_dropdown_byFieldText_pNewEvent"] = self.__locTemplate_dropdown_byFieldText_pNewEvent
        self.__loc_btn_save_pNewEvent = "xpath=//input[@title='Save']"
        self._variables["loc_btn_save_pNewEvent"] = self.__loc_btn_save_pNewEvent

    def verify_new_event_page_loaded(self):
        '''Verify New Event Page Loaded - MIGRATED\nConfirms new event page has loaded'''
        self._log_keyword_start("Verify New Event Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pNewEvent}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pNewEvent}", "${WAIT}")
        return None

    def select_record_type_on_new_event_page(self, type= None):
        '''Select Record Type On New Event Page - MIGRATED\nSelects record type on new event page\n*Argument:*\n- ${type} - Record type to select'''
        self._log_keyword_start("Select Record Type On New Event Page")
        self.set_var("type", type)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_recordType_pNewEvent}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_recordType_pNewEvent}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_recordType_pNewEvent}    ${type}")
        self.run_step("Select From List", "${loc_dropdown_recordType_pNewEvent}", "${type}")
        return None

    def click_continue_btn_on_new_event_page(self):
        '''Click Continue Btn On New Event Page - MIGRATED\nClicks continue button on new event page'''
        self._log_keyword_start("Click Continue Btn On New Event Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_continue_pNewEvent}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_continue_pNewEvent}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_continue_pNewEvent}")
        self.run_step("Click Element", "${loc_btn_continue_pNewEvent}")
        return None

    def select_option_on_new_event_page(self, field= None, option= None):
        '''Select Option On New Event Page - MIGRATED\nSelects option on new event page\n*Argument:*\n- ${field} - Field to select option\n- ${option} - Option to select'''
        self._log_keyword_start("Select Option On New Event Page")
        self.set_var("field", field)
        self.set_var("option", option)
        self._log_step("${dropdownLocator}    Replace String    ${locTemplate_dropdown_byFieldText_pNewEvent}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_byFieldText_pNewEvent}", "__TEXT__", "${field}")
        self.set_var("dropdownLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${dropdownLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${dropdownLocator}", "${WAIT}")
        self._log_step("Select From List    ${dropdownLocator}    ${option}")
        self.run_step("Select From List", "${dropdownLocator}", "${option}")
        return None

    def click_save_btn_on_new_event_page(self):
        '''Click Save Btn On New Event Page - MIGRATED\nClicks save button on new event page'''
        self._log_keyword_start("Click Save Btn On New Event Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pNewEvent}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pNewEvent}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pNewEvent}")
        self.run_step("Click Element", "${loc_btn_save_pNewEvent}")
        return None
