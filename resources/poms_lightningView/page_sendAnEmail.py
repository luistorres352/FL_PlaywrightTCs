from library.robot_resource_base import RobotResourceBase


class PageSendAnEmail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pSendAnEmail = "css=.pageDescription"
        self._variables["loc_text_header_pSendAnEmail"] = self.__loc_text_header_pSendAnEmail
        self.__loc_block_lookUpIcon_pSendAnEmail = "xpath=(//*[contains(@class,'lookupIcon')])"
        self._variables["loc_block_lookUpIcon_pSendAnEmail"] = self.__loc_block_lookUpIcon_pSendAnEmail
        self.__locTemplate_input_specificId_pSendAnEmail = "css=#__ID__    # Replace __ID__ with specific id of input box."
        self._variables["locTemplate_input_specificId_pSendAnEmail"] = self.__locTemplate_input_specificId_pSendAnEmail
        self.__locTemplate_button_specificTitle_pSendAnEmail = "xpath=(//*[@title='__TITLE__'])    # Replace __TITLE__ with specific title of button."
        self._variables["locTemplate_button_specificTitle_pSendAnEmail"] = self.__locTemplate_button_specificTitle_pSendAnEmail

    def verify_send_an_email_page_loaded(self):
        '''Verify Send An Email Page Loaded - MIGRATED\nConfirm if the Send An Email page is loaded or not.'''
        self._log_keyword_start("Verify Send An Email Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pSendAnEmail}    ${WAIT}    The Send An Email page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pSendAnEmail}", "${WAIT}", "The Send An Email page is not loaded.")
        return None

    def get_all_lookup_icon_count_on_send_an_email_page(self):
        '''Get All Lookup Icon Count On Send An Email Page - MIGRATED\nReturns the number of lookup icons on send an email page.\n*Returns:*\n- ${count} - The number of lookup icons on send an email page.'''
        self._log_keyword_start("Get All Lookup Icon Count On Send An Email Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_lookUpIcon_pSendAnEmail}    ${WAIT}    The lookup icon is not loadedon send an email page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_lookUpIcon_pSendAnEmail}", "${WAIT}", "The lookup icon is not loadedon send an email page.")
        self._log_step("${count}    Get Element Count    ${loc_block_lookUpIcon_pSendAnEmail}")
        _result = self.run_step("Get Element Count", "${loc_block_lookUpIcon_pSendAnEmail}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_lookup_icon_by_index_on_send_an_email_page(self, index= None):
        '''Click Lookup Icon By Index On Send An Email Page - MIGRATED\nSelect an a lookup icon by index on send an email page.\n*Arguments:*\n- ${index} - The index of lookup icon.'''
        self._log_keyword_start("Click Lookup Icon By Index On Send An Email Page")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible    ${loc_block_lookUpIcon_pSendAnEmail}\\[${index}]    ${WAIT}    The lookup icon is not loadedon send an email page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_lookUpIcon_pSendAnEmail}\\[${index}]", "${WAIT}", "The lookup icon is not loadedon send an email page.")
        self._log_step("Click Element    ${loc_block_lookUpIcon_pSendAnEmail}\\[${index}]")
        self.run_step("Click Element", "${loc_block_lookUpIcon_pSendAnEmail}\\[${index}]")
        return None

    def input_text_to_specific_input_box_on_send_an_email_page(self, id= None, text= None):
        '''Input Text To Specific Input Box On Send An Email Page - MIGRATED\nInput text to specific input box on send an email page.\n*Arguments:*\n- ${id} - The id of input box.\n- ${text} - The text of input.'''
        self._log_keyword_start("Input Text To Specific Input Box On Send An Email Page")
        self.set_var("id", id)
        self.set_var("text", text)
        self._log_step("${input_specificId_pSendAnEmail}    Replace String    ${locTemplate_input_specificId_pSendAnEmail}    __ID__    ${id}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificId_pSendAnEmail}", "__ID__", "${id}")
        self.set_var("input_specificId_pSendAnEmail", _result)
        self._log_step("Wait Until Element Is Visible    ${input_specificId_pSendAnEmail}    ${WAIT}    The input box is not loadedon send an email page.")
        self.run_step("Wait Until Element Is Visible", "${input_specificId_pSendAnEmail}", "${WAIT}", "The input box is not loadedon send an email page.")
        self._log_step("Input Text    ${input_specificId_pSendAnEmail}    ${text}")
        self.run_step("Input Text", "${input_specificId_pSendAnEmail}", "${text}")
        return None

    def click_specific_button_on_send_an_email_page(self, title= None):
        '''Click Specific Button On Send An Email Page - MIGRATED\nClicks the specific button send an email page.\n*Arguments:*\n- ${title} - The title of input box.'''
        self._log_keyword_start("Click Specific Button On Send An Email Page")
        self.set_var("title", title)
        self._log_step("${button_specificTitle_pSendAnEmail}    Replace String    ${locTemplate_button_specificTitle_pSendAnEmail}    __TITLE__    ${title}")
        _result = self.run_step("Replace String", "${locTemplate_button_specificTitle_pSendAnEmail}", "__TITLE__", "${title}")
        self.set_var("button_specificTitle_pSendAnEmail", _result)
        self._log_step("Wait Until Element Is Visible    ${button_specificTitle_pSendAnEmail}    ${WAIT}    The '${title}' button is not loadedon send an email page.")
        self.run_step("Wait Until Element Is Visible", "${button_specificTitle_pSendAnEmail}", "${WAIT}", "The '${title}' button is not loadedon send an email page.")
        self._log_step("Click Element    ${button_specificTitle_pSendAnEmail}")
        self.run_step("Click Element", "${button_specificTitle_pSendAnEmail}")
        return None
