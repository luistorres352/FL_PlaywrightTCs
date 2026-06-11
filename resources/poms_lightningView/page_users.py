from library.robot_resource_base import RobotResourceBase


class PageUsers(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_block_userTable_pUsers = "xpath=//body[.//h1[.='__NAME__']]    # Replace __NAME__ with user page name."
        self._variables["locTemplate_block_userTable_pUsers"] = self.__locTemplate_block_userTable_pUsers
        self.__locTemplate_link_actions_pUsers = "xpath=//table[@class='list']//tr[./*/a[.='__NAME__']]//a[.='__LINK__']    # Replace __LINK__ with link name, replace __NAME__ with account."
        self._variables["locTemplate_link_actions_pUsers"] = self.__locTemplate_link_actions_pUsers
        self.__loc_block_iframe_pUsers = "xpath=//iframe[contains(@title,'Salesforce - Unlimited Edition')]"
        self._variables["loc_block_iframe_pUsers"] = self.__loc_block_iframe_pUsers
        self.__loc_block_selecteOption_pSetupHome = "xpath=//select[@id='fcf']"
        self._variables["loc_block_selecteOption_pSetupHome"] = self.__loc_block_selecteOption_pSetupHome
        self.__loc_txt_selectedOption_pSetupHome = "xpath=//select[@id='fcf']/option[@selected='selected']"
        self._variables["loc_txt_selectedOption_pSetupHome"] = self.__loc_txt_selectedOption_pSetupHome
        self.__loc_title_exceptionWindow_pUsers = "xpath=//h2[.='Your session has ended']"
        self._variables["loc_title_exceptionWindow_pUsers"] = self.__loc_title_exceptionWindow_pUsers
        self.__loc_btn_exceptionLogin_pUsers = "xpath=//div[@class='inlineFooter' or contains(@class,'modal-footer')]//button[.='Log In']"
        self._variables["loc_btn_exceptionLogin_pUsers"] = self.__loc_btn_exceptionLogin_pUsers

    def verify_users_page_by_name_loaded(self, txt_name= "All Users"):
        '''Verify Users Page By Name Loaded - MIGRATED\nVerify whether the users page with given loaded or not.\n*Argument:*\n- ${txt_name} - Text of page name like Active Users/Admin Users/All Users/DocuSign Active Users/DocuSign Inactive Users.'''
        self._log_keyword_start("Verify Users Page By Name Loaded")
        self.set_var("txt_name", txt_name)
        self._log_step("Select User Page Frame")
        self.run_step("Select User Page Frame")
        self._log_step("${block_userTable_pUsers}    Replace String    ${locTemplate_block_userTable_pUsers}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_userTable_pUsers}", "__NAME__", "${txt_name}")
        self.set_var("block_userTable_pUsers", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${block_userTable_pUsers}    ${WAIT}    The '${txt_name}' page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${block_userTable_pUsers}", "${WAIT}", "The '${txt_name}' page is not visible.")
        self._log_step("Location Should Contain    ManageUsers    The page was not '${txt_name}' page in lightning view.")
        self.run_step("Location Should Contain", "ManageUsers", "The page was not '${txt_name}' page in lightning view.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_action_link_by_name_on_users_page(self, txt_name= None, txt_link= "Login"):
        '''Click Action Link By Name On Users Page - MIGRATED\nClick the action link by account name on users page.\n*Argument:*\n- ${txt_name} - Text of account.\n- ${txt_link} - Text of action link like Edit/Login.'''
        self._log_keyword_start("Click Action Link By Name On Users Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_link", txt_link)
        self._log_step("Select User Page Frame")
        self.run_step("Select User Page Frame")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("${link_actions_pUsers}    Replace String    ${locTemplate_link_actions_pUsers}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_actions_pUsers}", "__NAME__", "${txt_name}")
        self.set_var("link_actions_pUsers", _result)
        self._log_step("${link_actions_pUsers}    Replace String    ${link_actions_pUsers}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${link_actions_pUsers}", "__LINK__", "${txt_link}")
        self.set_var("link_actions_pUsers", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${link_actions_pUsers}    ${WAIT}    The '${txt_link}' link is not visible for '${txt_name}'.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_actions_pUsers}", "${WAIT}", "The '${txt_link}' link is not visible for '${txt_name}'.")
        existing_pages = list(self.page.context.pages)
        opened_page = None
        if str(txt_link).strip().lower() == "login":
            try:
                with self.page.context.expect_page(timeout=15000) as popup_info:
                    self._log_step("Click Element Using Javascript    ${link_actions_pUsers}")
                    self.run_step("Click Element Using Javascript", "${link_actions_pUsers}")
                opened_page = popup_info.value
            except Exception:
                self._log_step("Click Element Using Javascript    ${link_actions_pUsers}")
                self.run_step("Click Element Using Javascript", "${link_actions_pUsers}")
        else:
            self._log_step("Click Element Using Javascript    ${link_actions_pUsers}")
            self.run_step("Click Element Using Javascript", "${link_actions_pUsers}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        new_pages = []
        if opened_page is not None and not opened_page.is_closed():
            new_pages.append(opened_page)
        new_pages.extend([candidate for candidate in list(self.page.context.pages) if candidate not in existing_pages and not candidate.is_closed() and candidate not in new_pages])
        if new_pages:
            active_page = new_pages[-1]
            try:
                active_page.wait_for_load_state("domcontentloaded", timeout=15000)
            except Exception:
                pass
            active_page.bring_to_front()
            self._set_active_page(active_page)
            self.logger.info("[TAB] Switched to new tab after '%s' click for '%s': %s", txt_link, txt_name, active_page.url)
        return None

    def select_user_page_frame(self):
        '''Select User Page Frame - MIGRATED\nSelect the iFrame on Users page.'''
        self._log_keyword_start("Select User Page Frame")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Select Frame    ${loc_block_iframe_pUsers}")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Select Frame", "${loc_block_iframe_pUsers}")
        return None

    def close_exception_window_and_login(self, setupprofile= None, pagetitle= None):
        '''Close Exception Window And Login - MIGRATED\nSometimes will popup exception window to say 'Your session has ended' when login. The keyword is to close it.\n*Arguments:*\n- ${setupProfile} - The original login user in precondition.\n- ${pageTitle} - The page title.'''
        self._log_keyword_start("Close Exception Window And Login")
        self.set_var("setupprofile", setupprofile)
        self.set_var("pagetitle", pagetitle)
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_title_exceptionWindow_pUsers}    ${WAIT}    The exception window is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_title_exceptionWindow_pUsers}", "${WAIT}", "The exception window is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}")
        self.run_step("Return From Keyword If", "not ${isVisible}")
        self._log_step("Click Element    ${loc_btn_exceptionLogin_pUsers}")
        self.run_step("Click Element", "${loc_btn_exceptionLogin_pUsers}")
        self._log_step("Reload Page")
        self.run_step("Reload Page")
        self._log_step("Sleep    3s    Wait page loaded.")
        self.run_step("Sleep", "3s", "Wait page loaded.")
        return None

    def get_selected_option_text_on_users_page(self):
        '''Get Selected Option Text On Users Page - MIGRATED\nReturn the option text of view dropdown list.\n*Returns:*\n- ${txt_option} - The text of view option.'''
        self._log_keyword_start("Get Selected Option Text On Users Page")
        self._log_step("Select User Page Frame")
        self.run_step("Select User Page Frame")
        self._log_step("Wait Until Keyword Succeeds    1m    2s     Page Should Contain Element    ${loc_txt_selectedOption_pSetupHome}    The selected option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Page Should Contain Element", "${loc_txt_selectedOption_pSetupHome}", "The selected option is not visible.")
        self._log_step("${txt_option}   Get Text    ${loc_txt_selectedOption_pSetupHome}")
        _result = self.run_step("Get Text", "${loc_txt_selectedOption_pSetupHome}")
        self.set_var("txt_option", _result)
        self._log_step("Return From Keyword     ${txt_option}")
        self.run_step("Return From Keyword", "${txt_option}")
        self._log_step("[Teardown]  Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_specific_user_option_on_users_page(self, txt_option= None):
        '''Select Specific User Option On Users Page - MIGRATED\nSelect secific user from dropdown list.\n*Argument:*\n- ${txt_option} - Text of dropdown list option that you want to select.'''
        self._log_keyword_start("Select Specific User Option On Users Page")
        self.set_var("txt_option", txt_option)
        self._log_step("Select User Page Frame")
        self.run_step("Select User Page Frame")
        self._log_step("Wait Until Keyword Succeeds    3m    2s     Wait Until Element Is Visible    ${loc_block_selecteOption_pSetupHome}    ${WAIT}    The select option is not visible on setup home page.")
        self.run_step("Wait Until Keyword Succeeds", "3m", "2s", "Wait Until Element Is Visible", "${loc_block_selecteOption_pSetupHome}", "${WAIT}", "The select option is not visible on setup home page.")
        self._log_step("Select From List By Label    ${loc_block_selecteOption_pSetupHome}   ${txt_option}")
        self.run_step("Select From List By Label", "${loc_block_selecteOption_pSetupHome}", "${txt_option}")
        self._log_step("[Teardown]  Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
