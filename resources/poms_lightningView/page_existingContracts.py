from library.robot_resource_base import RobotResourceBase


class PageExistingContracts(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_pExistingContracts = "xpath=//div[@class='oneAlohaPage']//iframe"
        self._variables["loc_iframe_frame_pExistingContracts"] = self.__loc_iframe_frame_pExistingContracts
        self.__loc_text_header_pExistingContracts = "xpath=//h1[text()='Existing Contracts']"
        self._variables["loc_text_header_pExistingContracts"] = self.__loc_text_header_pExistingContracts
        self.__loc_text_opportunity_pExistingContracts = "css=.sbTitles h2"
        self._variables["loc_text_opportunity_pExistingContracts"] = self.__loc_text_opportunity_pExistingContracts
        self.__loc_block_activeContract_pExistingContracts = "xpath=//td/input[@name='contractSelector']"
        self._variables["loc_block_activeContract_pExistingContracts"] = self.__loc_block_activeContract_pExistingContracts
        self.__locTemplate_input_button_pExistingContracts = "xpath=//input[@value='__VALUE__']    #Replace __VALUE__ with value of specific button, eg. Cancel and Select."
        self._variables["locTemplate_input_button_pExistingContracts"] = self.__locTemplate_input_button_pExistingContracts

    def select_iframe_on_existing_contracts_page(self):
        '''Select Iframe On Existing Contracts Page - MIGRATED\nSelect iframe on Existing Contracts page.'''
        self._log_keyword_start("Select Iframe On Existing Contracts Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pExistingContracts}    ${WAIT}   The iframe is not displayed on Existing Contracts page.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pExistingContracts}", "${WAIT}", "The iframe is not displayed on Existing Contracts page.")
        self._log_step("Wait Until Keyword Succeeds    30s    1s    Select Frame    ${loc_iframe_frame_pExistingContracts}")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Select Frame", "${loc_iframe_frame_pExistingContracts}")
        return None

    def verify_existing_contracts_page_loaded(self):
        '''Verify Existing Contracts Page Loaded - MIGRATED\nChecks if the Existing Contracts page loaded.'''
        self._log_keyword_start("Verify Existing Contracts Page Loaded")
        self._log_step("Select Iframe On Existing Contracts Page")
        self.run_step("Select Iframe On Existing Contracts Page")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible   ${loc_text_header_pExistingContracts}   ${WAIT}   The Existing Contracts page is not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_text_header_pExistingContracts}", "${WAIT}", "The Existing Contracts page is not loaded.")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_opportunity_name_displayed_on_existing_contracts_page(self):
        '''Get Opportunity Name Displayed On Existing Contracts Page - MIGRATED\nReturns the text of Opportunity name displayed on Existing Contracts page.\n*Returns:*\n- ${txt_opportunity} - Text of the opportunity name displayed.'''
        self._log_keyword_start("Get Opportunity Name Displayed On Existing Contracts Page")
        self._log_step("Select Iframe On Existing Contracts Page")
        self.run_step("Select Iframe On Existing Contracts Page")
        self._log_step("Wait Until Element Is Visible   ${loc_text_opportunity_pExistingContracts}    ${WAIT}    The opportunity name is not displayed on Existing Contracts page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_opportunity_pExistingContracts}", "${WAIT}", "The opportunity name is not displayed on Existing Contracts page.")
        self._log_step("${txt_opportunity}    Get Text    ${loc_text_opportunity_pExistingContracts}")
        _result = self.run_step("Get Text", "${loc_text_opportunity_pExistingContracts}")
        self.set_var("txt_opportunity", _result)
        self._log_step("Return From Keyword    ${txt_opportunity.strip()}")
        self.run_step("Return From Keyword", "${txt_opportunity.strip()}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def check_the_active_contract_on_existing_contracts_page(self):
        '''Check The Active Contract On Existing Contracts Page - MIGRATED\nClicks to checkmark the active contract on Existing Contracts page.'''
        self._log_keyword_start("Check The Active Contract On Existing Contracts Page")
        self._log_step("Select Iframe On Existing Contracts Page")
        self.run_step("Select Iframe On Existing Contracts Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_activeContract_pExistingContracts}     ${WAIT}   The active contract checkmark is not visible on Existing Contracts page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_activeContract_pExistingContracts}", "${WAIT}", "The active contract checkmark is not visible on Existing Contracts page.")
        self._log_step("Click Element Using Javascript   ${loc_block_activeContract_pExistingContracts}")
        self.run_step("Click Element Using Javascript", "${loc_block_activeContract_pExistingContracts}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_button_on_existing_contracts_page(self, txt_button= None):
        '''Click Specific Button On Existing Contracts Page - MIGRATED\nClicks the specific button on Existing Contracts page.\n*Arguments:*\n-${txt_button}- Text of the button, eg. Cancel and Select.'''
        self._log_keyword_start("Click Specific Button On Existing Contracts Page")
        self.set_var("txt_button", txt_button)
        self._log_step("Select Iframe On Existing Contracts Page")
        self.run_step("Select Iframe On Existing Contracts Page")
        self._log_step("${input_button_pExistingContracts}    Replace String    ${locTemplate_input_button_pExistingContracts}   __VALUE__   ${txt_button}")
        _result = self.run_step("Replace String", "${locTemplate_input_button_pExistingContracts}", "__VALUE__", "${txt_button}")
        self.set_var("input_button_pExistingContracts", _result)
        self._log_step("Wait Until Element Is Visible    ${input_button_pExistingContracts}    ${WAIT}   The '${txt_button}' button is not visible on Existing Contracts page.")
        self.run_step("Wait Until Element Is Visible", "${input_button_pExistingContracts}", "${WAIT}", "The '${txt_button}' button is not visible on Existing Contracts page.")
        self._log_step("Click Element Using Javascript   ${input_button_pExistingContracts}")
        self.run_step("Click Element Using Javascript", "${input_button_pExistingContracts}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
