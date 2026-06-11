from library.robot_resource_base import RobotResourceBase


class PomSetupPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_manageUsersDropdownArrow = "xpath=//div[@id='Users']/a[@id='Users_icon']"
        self._variables["loc_manageUsersDropdownArrow"] = self.__loc_manageUsersDropdownArrow
        self.__loc_manageUsers_usersLink = "xpath=//div[@id='Users_child']//a[text()='Users']"
        self._variables["loc_manageUsers_usersLink"] = self.__loc_manageUsers_usersLink
        self.__loc_quickFindSearchBox = "id=setupSearch"
        self._variables["loc_quickFindSearchBox"] = self.__loc_quickFindSearchBox
        self.__loc_emailToCaseLink = "id=EmailToCase_font"
        self._variables["loc_emailToCaseLink"] = self.__loc_emailToCaseLink
        self.__loc_select_userTypes_pSetupAllUsersPage = "css=#fcf"
        self._variables["loc_select_userTypes_pSetupAllUsersPage"] = self.__loc_select_userTypes_pSetupAllUsersPage
        self.__loc_link_emailToCase_pSetup = "id=EmailToCase_font"
        self._variables["loc_link_emailToCase_pSetup"] = self.__loc_link_emailToCase_pSetup

    def verify_setup_page_loaded(self):
        '''Verify Setup Page Loaded - MIGRATED\nVerifies the Setup Page loaded.'''
        self._log_keyword_start("Verify Setup Page Loaded")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    element should be visible    ${loc_manageUsersDropdownArrow}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "element should be visible", "${loc_manageUsersDropdownArrow}")
        return None

    def click_manage_users_dropdown_arrow(self):
        '''Click Manage Users Dropdown Arrow - MIGRATED\nClicks on the Manage Users dropdown arrow.'''
        self._log_keyword_start("Click Manage Users Dropdown Arrow")
        self._log_step("wait until element is visible    ${loc_manageUsersDropdownArrow}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_manageUsersDropdownArrow}", "${WAIT}")
        self._log_step("click element    ${loc_manageUsersDropdownArrow}")
        self.run_step("click element", "${loc_manageUsersDropdownArrow}")
        return None

    def click_manage_users_users_link(self):
        '''Click Manage Users Users Link - MIGRATED\nClicks on the Manage Users > Users link.'''
        self._log_keyword_start("Click Manage Users Users Link")
        self._log_step("wait until element is visible    ${loc_manageUsers_usersLink}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_manageUsers_usersLink}", "${WAIT}")
        self._log_step("click element    ${loc_manageUsers_usersLink}")
        self.run_step("click element", "${loc_manageUsers_usersLink}")
        return None

    def input_search_in_quick_find_box(self, searchterm= None):
        '''Input Search In Quick Find Box - MIGRATED\nInputs the search term that is passed in to look for that option in the setup page.\nArguments\n| ${searchTerm} | The search term to input in the quick find box. |'''
        self._log_keyword_start("Input Search In Quick Find Box")
        self.set_var("searchterm", searchterm)
        self._log_step("Wait Until Element Is Visible    ${loc_quickFindSearchBox}")
        self.run_step("Wait Until Element Is Visible", "${loc_quickFindSearchBox}")
        self._log_step("Input Text    ${loc_quickFindSearchBox}    ${searchTerm}")
        self.run_step("Input Text", "${loc_quickFindSearchBox}", "${searchTerm}")
        return None

    def click_email_to_case_link_on_setup_page(self):
        '''Click Email To Case Link On Setup Page - MIGRATED\nClicks the Email To Case link on the left sidebar.'''
        self._log_keyword_start("Click Email To Case Link On Setup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_emailToCase_pSetup}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_emailToCase_pSetup}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_emailToCase_pSetup}")
        self.run_step("Click Element", "${loc_link_emailToCase_pSetup}")
        return None

    def click_user_type_option_by_name_on_setup_page(self, name= None):
        '''Click User Type Option By Name On Setup Page - MIGRATED\nClicks an option on the view dropdown menu based on the name give\n*Arguments*\n| ${name} | Name of the option |'''
        self._log_keyword_start("Click User Type Option By Name On Setup Page")
        self.set_var("name", name)
        self._log_step("Wait Until Element Is Visible    ${loc_select_userTypes_pSetupAllUsersPage}    ${WAIT}    View user type dropdown menu did not load")
        self.run_step("Wait Until Element Is Visible", "${loc_select_userTypes_pSetupAllUsersPage}", "${WAIT}", "View user type dropdown menu did not load")
        self._log_step("Select From List By Label    ${loc_select_userTypes_pSetupAllUsersPage}    ${name}")
        self.run_step("Select From List By Label", "${loc_select_userTypes_pSetupAllUsersPage}", "${name}")
        return None
