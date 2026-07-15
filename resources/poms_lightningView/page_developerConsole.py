from library.robot_resource_base import RobotResourceBase


class PageDeveloperConsole(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_toolBar_pDeveloperConsole = "css=#toolbar-1043-innerCt"
        self._variables["loc_block_toolBar_pDeveloperConsole"] = self.__loc_block_toolBar_pDeveloperConsole
        self.__locTemplate_link_toolDropdown_pDeveloperConsole = "css=#__NAME__MenuEntry    # Replace __NAME__ wit dropdown name."
        self._variables["locTemplate_link_toolDropdown_pDeveloperConsole"] = self.__locTemplate_link_toolDropdown_pDeveloperConsole
        self.__locTemplate_link_dropdownOption_pDeveloperConsole = "css=#__ID__    # Replace __ID__ with id value."
        self._variables["locTemplate_link_dropdownOption_pDeveloperConsole"] = self.__locTemplate_link_dropdownOption_pDeveloperConsole
        self.__locTemplate_block_dropdownContent_pDeveloperConsole = "css=#__NAME__Menu    # Replace __NAME__ wit dropdown name."
        self._variables["locTemplate_block_dropdownContent_pDeveloperConsole"] = self.__locTemplate_block_dropdownContent_pDeveloperConsole
        self.__loc_popup_enterApex_pDeveloperConsole = "css=#ExecAnon-body"
        self._variables["loc_popup_enterApex_pDeveloperConsole"] = self.__loc_popup_enterApex_pDeveloperConsole
        self.__loc_btn_ok_pDeveloperConsole = "xpath=//button[.='OK']"
        self._variables["loc_btn_ok_pDeveloperConsole"] = self.__loc_btn_ok_pDeveloperConsole
        self.__loc_btn_execute_pDeveloperConsole = "xpath=//div[@id='ExecAnon']//button[.='Execute']"
        self._variables["loc_btn_execute_pDeveloperConsole"] = self.__loc_btn_execute_pDeveloperConsole

    def verify_developer_console_page_loaded(self):
        '''Verify Developer Console Page Loaded - MIGRATED\nVerify whether developer console page loaded or not.'''
        self._log_keyword_start("Verify Developer Console Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_block_toolBar_pDeveloperConsole}    ${WAIT}    The developer console page was not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_toolBar_pDeveloperConsole}", "${WAIT}", "The developer console page was not visible.")
        return None

    def click_specific_dropdown_from_tool_bar_on_developer_console_page(self, txt_name= None):
        '''Click Specific Dropdown From Tool Bar On Developer Console Page - MIGRATED\nClick specific dropdown with given from tool bar on developer console page.\n*Arguments:*\n- ${txt_name} - Dropdown name.'''
        self._log_keyword_start("Click Specific Dropdown From Tool Bar On Developer Console Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_toolDropdown_pDeveloperConsole}    Replace String    ${locTemplate_link_toolDropdown_pDeveloperConsole}    __NAME__    ${txt_name.lower()}")
        _result = self.run_step("Replace String", "${locTemplate_link_toolDropdown_pDeveloperConsole}", "__NAME__", "${txt_name.lower()}")
        self.set_var("link_toolDropdown_pDeveloperConsole", _result)
        self._log_step("Wait Until Element Is Visible    ${link_toolDropdown_pDeveloperConsole}    ${WAIT}    The '${txt_name}' dropdown was not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_toolDropdown_pDeveloperConsole}", "${WAIT}", "The '${txt_name}' dropdown was not visible.")
        self._log_step("Click Element Using Javascript    ${link_toolDropdown_pDeveloperConsole}")
        self.run_step("Click Element Using Javascript", "${link_toolDropdown_pDeveloperConsole}")
        return None

    def click_option_by_id_on_developer_console_page(self, id= None):
        '''Click Option By Id On Developer Console Page - MIGRATED\nClick option by id with given on developer console page.\n*Arguments:*\n- ${id} - Option id.'''
        self._log_keyword_start("Click Option By Id On Developer Console Page")
        self.set_var("id", id)
        self._log_step("${link_dropdownOption_pDeveloperConsole}    Replace String    ${locTemplate_link_dropdownOption_pDeveloperConsole}    __ID__    ${id}")
        _result = self.run_step("Replace String", "${locTemplate_link_dropdownOption_pDeveloperConsole}", "__ID__", "${id}")
        self.set_var("link_dropdownOption_pDeveloperConsole", _result)
        self._log_step("Wait Until Element Is Visible    ${link_dropdownOption_pDeveloperConsole}    ${WAIT}    The '${id}' option was not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_dropdownOption_pDeveloperConsole}", "${WAIT}", "The '${id}' option was not visible.")
        self._log_step("Click Element    ${link_dropdownOption_pDeveloperConsole}")
        self.run_step("Click Element", "${link_dropdownOption_pDeveloperConsole}")
        return None

    def confirm_dropdown_menu_is_displayed_on_developer_console_page(self, name= None):
        '''Confirm Dropdown Menu Is Displayed On Developer Console Page - MIGRATED\nVerify whether the dropdown menu is displayed or not on developer console page.\n*Arguments:*\n- ${name} - Dropdown name.'''
        self._log_keyword_start("Confirm Dropdown Menu Is Displayed On Developer Console Page")
        self.set_var("name", name)
        self._log_step("${block_dropdownContent_pDeveloperConsole}    Replace String    ${locTemplate_block_dropdownContent_pDeveloperConsole}    __NAME__    ${name.lower()}")
        _result = self.run_step("Replace String", "${locTemplate_block_dropdownContent_pDeveloperConsole}", "__NAME__", "${name.lower()}")
        self.set_var("block_dropdownContent_pDeveloperConsole", _result)
        self._log_step("Wait Until Element Is Visible    ${block_dropdownContent_pDeveloperConsole}    ${WAIT}    The '${name}' dropdown menu was not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_dropdownContent_pDeveloperConsole}", "${WAIT}", "The '${name}' dropdown menu was not visible.")
        return None

    def confirm_enter_apex_popup_is_visible_on_developer_console_page(self):
        '''Confirm Enter Apex Popup Is Visible On Developer Console Page - MIGRATED\nVerify whether Enter Apex popup is visible or not on Developer Console page.'''
        self._log_keyword_start("Confirm Enter Apex Popup Is Visible On Developer Console Page")
        self._log_step("Wait Until Element Is Visible    ${loc_popup_enterApex_pDeveloperConsole}    ${WAIT}    The Enter Apex popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_popup_enterApex_pDeveloperConsole}", "${WAIT}", "The Enter Apex popup is not visible.")
        return None

    def click_ok_button_on_developer_console_page(self):
        '''Click Ok Button On Developer Console Page - MIGRATED\nClick Ok button on developer console page.'''
        self._log_keyword_start("Click Ok Button On Developer Console Page")
        self._log_step("${status}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_btn_ok_pDeveloperConsole}    ${WAIT}    The OK button was not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_btn_ok_pDeveloperConsole}", "${WAIT}", "The OK button was not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    ${status}    Click Element    ${loc_btn_ok_pDeveloperConsole}")
        self.run_step("Run Keyword If", "${status}", "Click Element", "${loc_btn_ok_pDeveloperConsole}")
        return None

    def click_execute_button_on_developer_console_page(self):
        '''Click Execute Button On Developer Console Page - MIGRATED\nClick Execute button on developer console page.'''
        self._log_keyword_start("Click Execute Button On Developer Console Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_execute_pDeveloperConsole}    ${WAIT}    The Execute button was not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_execute_pDeveloperConsole}", "${WAIT}", "The Execute button was not visible.")
        self._log_step("Click Element    ${loc_btn_execute_pDeveloperConsole}")
        self.run_step("Click Element", "${loc_btn_execute_pDeveloperConsole}")
        return None
