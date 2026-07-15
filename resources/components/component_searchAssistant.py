from library.robot_resource_base import RobotResourceBase


class ComponentSearchAssistant(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_button_open_cSearchAssistant = "css=.forceSearchAssistant"
        self._variables["loc_button_open_cSearchAssistant"] = self.__loc_button_open_cSearchAssistant
        self.__loc_input_search_cSearchAssistant = "xpath=//lightning-input//input[contains(@class,\"slds-input\")]"
        self._variables["loc_input_search_cSearchAssistant"] = self.__loc_input_search_cSearchAssistant

    def confirm_search_assistant_is_visible(self):
        '''Confirm Search Assistant Is Visible - MIGRATED\nClick specific dropdown by name in Create Lead modal.'''
        self._log_keyword_start("Confirm Search Assistant Is Visible")
        self._log_step("Wait Until Element Is Visible     ${loc_button_open_cSearchAssistant}    ${WAIT}    The open search Assistant button is not visible")
        self.run_step("Wait Until Element Is Visible", "${loc_button_open_cSearchAssistant}", "${WAIT}", "The open search Assistant button is not visible")
        return None

    def click_open_search_button_on_search_assistant(self):
        '''Click Open Search Button On Search Assistant - MIGRATED'''
        self._log_keyword_start("Click Open Search Button On Search Assistant")
        self._log_step("Wait Until Element Is Visible     ${loc_button_open_cSearchAssistant}    ${WAIT}    The open search Assistant button is not visible")
        self.run_step("Wait Until Element Is Visible", "${loc_button_open_cSearchAssistant}", "${WAIT}", "The open search Assistant button is not visible")
        self._log_step("Click Element    ${loc_button_open_cSearchAssistant}")
        self.run_step("Click Element", "${loc_button_open_cSearchAssistant}")
        self._log_step("Sleep    1s")
        self.run_step("Sleep", "1s")
        return None

    def input_search_on_search_assistant(self, inputtext= None):
        '''Input Search On Search Assistant - MIGRATED'''
        self._log_keyword_start("Input Search On Search Assistant")
        self.set_var("inputtext", inputtext)
        self._log_step("Wait Until Element Is Visible     ${loc_input_search_cSearchAssistant}    ${WAIT}    The open search Assistant button is not visible (${loc_input_search_cSearchAssistant})")
        self.run_step("Wait Until Element Is Visible", "${loc_input_search_cSearchAssistant}", "${WAIT}", "The open search Assistant button is not visible (${loc_input_search_cSearchAssistant})")
        self._log_step("Input Text    ${loc_input_search_cSearchAssistant}    ${inputText}")
        self.run_step("Input Text", "${loc_input_search_cSearchAssistant}", "${inputText}")
        self._log_step("Press Keys    ${loc_input_search_cSearchAssistant}    RETURN")
        self.run_step("Press Keys", "${loc_input_search_cSearchAssistant}", "RETURN")
        return None
