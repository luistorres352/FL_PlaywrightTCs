from library.robot_resource_base import RobotResourceBase


class PomSetupUsersPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_createNewViewButton = "xpath=//a[text()='Create New View']"
        self._variables["loc_createNewViewButton"] = self.__loc_createNewViewButton
        self.__loc_userLogin = "xpath=//table//tr[contains(@class, \"dataRow\") and .//a[text()=\"role\"] and .//a[text()=\"profile\"]]//a[text()=\"Login\"]    # Replace 'role' and 'profile' with names from Role and Profile columns"
        self._variables["loc_userLogin"] = self.__loc_userLogin
        self.__loc_userLoginByName = "xpath=//tr[./*/a[text()=\"__LAST__\"] and ./*/a[text()=\"__FIRST__\"]]//a[text()=\"Login\"]    # Replace __LAST__ with last name and __FIRST__ with first name"
        self._variables["loc_userLoginByName"] = self.__loc_userLoginByName
        self.__loc_lastNameColumn = "xpath=//a[contains(@title, 'Last Name')]"
        self._variables["loc_lastNameColumn"] = self.__loc_lastNameColumn
        self.__loc_lastNameDescendingOrder = "xpath=//a[contains(@title, 'Last Name - Sorted descending')]"
        self._variables["loc_lastNameDescendingOrder"] = self.__loc_lastNameDescendingOrder
        self.__loc_setupUserViewDropdown = "css=select[title*='View']"
        self._variables["loc_setupUserViewDropdown"] = self.__loc_setupUserViewDropdown
        self.__loc_fullNameColumn = "xpath=//a[contains(@title, 'Full Name')]"
        self._variables["loc_fullNameColumn"] = self.__loc_fullNameColumn
        self.__loc_userLoginByFullName = "xpath=//a[.='__FULLNAME__']/ancestor::tr[contains(@class, 'dataRow')]//td[@class='actionColumn']//a[.='Login']    # Replace __FULLNAME__ with the full name."
        self._variables["loc_userLoginByFullName"] = self.__loc_userLoginByFullName
        self.__loc_link_customerSupportUserLogin_pSetupUsers = "xpath=(//tr[@class and .//a[text()='Onboarding Consultant'] and .//a[text()='iMatrix Customer Support']]//a[text()='Login'])"
        self._variables["loc_link_customerSupportUserLogin_pSetupUsers"] = self.__loc_link_customerSupportUserLogin_pSetupUsers

    def verify_setup_users_page_loaded(self):
        '''Verify Setup Users Page Loaded - MIGRATED\nVerifies the Setup > All Users Page loaded.'''
        self._log_keyword_start("Verify Setup Users Page Loaded")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    element should be visible    ${loc_createNewViewButton}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "element should be visible", "${loc_createNewViewButton}")
        return None

    def login_user_role_profile(self, role= None, profile= None):
        '''Login User Role Profile - MIGRATED\nClicks the Login button for the first user with the matching role and profile.\nArguments:\n| ${role} | Name of role found in Role column |\n| ${profile} | Name of profile found in Profile column |'''
        self._log_keyword_start("Login User Role Profile")
        self.set_var("role", role)
        self.set_var("profile", profile)
        self._log_step("${userRole} =    replace string    ${loc_userLogin}    role    ${role}")
        _result = self.run_step("replace string", "${loc_userLogin}", "role", "${role}")
        self.set_var("userRole", _result)
        self._log_step("${userRoleProfile} =    replace string    ${userRole}    profile    ${profile}")
        _result = self.run_step("replace string", "${userRole}", "profile", "${profile}")
        self.set_var("userRoleProfile", _result)
        self._log_step("wait until element is visible    ${userRoleProfile}")
        self.run_step("wait until element is visible", "${userRoleProfile}")
        self._log_step("click element    ${userRoleProfile}")
        self.run_step("click element", "${userRoleProfile}")
        return None

    def login_user_role_profile_by_name(self, last= None, first= None):
        '''Login User Role Profile By Name - MIGRATED\nClicks the Login button for the first user with the matching name.\nArguments:\n| ${last} | Last name | Ex Z_IBQA or Y_Test, Z_IBQA would select the same user if no other matches found. |'''
        self._log_keyword_start("Login User Role Profile By Name")
        self.set_var("last", last)
        self.set_var("first", first)
        self._log_step("${userProfileLogin} =    replace string    ${loc_userLoginByName}    __LAST__    ${last}")
        _result = self.run_step("replace string", "${loc_userLoginByName}", "__LAST__", "${last}")
        self.set_var("userProfileLogin", _result)
        self._log_step("${userProfileLogin} =    replace string    ${userProfileLogin}    __FIRST__    ${first}")
        _result = self.run_step("replace string", "${userProfileLogin}", "__FIRST__", "${first}")
        self.set_var("userProfileLogin", _result)
        self._log_step("wait until element is visible    ${userProfileLogin}")
        self.run_step("wait until element is visible", "${userProfileLogin}")
        self._log_step("click element    ${userProfileLogin}")
        self.run_step("click element", "${userProfileLogin}")
        return None

    def sort_by_last_name_descending_order(self):
        '''Sort By Last Name Descending Order - MIGRATED\nSorts the All Users table in Last Name Descending order'''
        self._log_keyword_start("Sort By Last Name Descending Order")
        self._log_step("${descendingOrder}=    run keyword and return status    Wait Until Keyword Succeeds    3x    1s    element should be visible    ${loc_lastNameDescendingOrder}")
        _result = self.run_step("run keyword and return status", "Wait Until Keyword Succeeds", "3x", "1s", "element should be visible", "${loc_lastNameDescendingOrder}")
        self.set_var("descendingOrder", _result)
        self._log_step("Return From Keyword If    ${descendingOrder}")
        self.run_step("Return From Keyword If", "${descendingOrder}")
        self._log_step("Click Last Name Column")
        self.run_step("Click Last Name Column")
        self._log_step("${descendingOrder}=    run keyword and return status    Wait Until Keyword Succeeds    3x    1s    element should be visible    ${loc_lastNameDescendingOrder}")
        _result = self.run_step("run keyword and return status", "Wait Until Keyword Succeeds", "3x", "1s", "element should be visible", "${loc_lastNameDescendingOrder}")
        self.set_var("descendingOrder", _result)
        self._log_step("Run Keyword If    not ${descendingOrder}    Click Last Name Column")
        self.run_step("Run Keyword If", "not ${descendingOrder}", "Click Last Name Column")
        return None

    def click_last_name_column(self):
        '''Click Last Name Column - MIGRATED\nClicks on the Last Name column to sort in ascending or descending order'''
        self._log_keyword_start("Click Last Name Column")
        self._log_step("wait until element is visible    ${loc_lastNameColumn}")
        self.run_step("wait until element is visible", "${loc_lastNameColumn}")
        self._log_step("click element    ${loc_lastNameColumn}")
        self.run_step("click element", "${loc_lastNameColumn}")
        self._log_step("sleep    2s    # Let table get sorted")
        self.run_step("sleep", "2s", "# Let table get sorted")
        return None

    def select_user_view(self, view= None):
        '''Select User View - MIGRATED\nSelects a view in the Setup Users page\nArguments:\n| ${view} | Name of the option in View drop down. | eg. Active, Admin Users, All Users, etc |'''
        self._log_keyword_start("Select User View")
        self.set_var("view", view)
        self._log_step("Wait Until Element Is Visible    ${loc_setupUserViewDropdown}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_setupUserViewDropdown}", "${WAIT}")
        self._log_step("Select From List By Label    ${loc_setupUserViewDropdown}    ${view}")
        self.run_step("Select From List By Label", "${loc_setupUserViewDropdown}", "${view}")
        self._log_step("sleep    2s    # Allow page to refresh")
        self.run_step("sleep", "2s", "# Allow page to refresh")
        return None

    def sort_by_full_name_descending_order(self):
        '''Sort By Full Name Descending Order - MIGRATED\nSorts the All Users table in Full Name Descending order'''
        self._log_keyword_start("Sort By Full Name Descending Order")
        self._log_step("Click Full Name Column")
        self.run_step("Click Full Name Column")
        self._log_step("${descendingOrder}=    run keyword and return status    Wait Until Keyword Succeeds    3x    1s    element should be visible    ${loc_fullNameDescendingOrder}")
        _result = self.run_step("run keyword and return status", "Wait Until Keyword Succeeds", "3x", "1s", "element should be visible", "${loc_fullNameDescendingOrder}")
        self.set_var("descendingOrder", _result)
        self._log_step("Run Keyword If    not ${descendingOrder}    Click Full Name Column")
        self.run_step("Run Keyword If", "not ${descendingOrder}", "Click Full Name Column")
        return None

    def click_full_name_column(self):
        '''Click Full Name Column - MIGRATED\nClicks on the Full Name column to sort in ascending or descending order'''
        self._log_keyword_start("Click Full Name Column")
        self._log_step("wait until element is visible    ${loc_fullNameColumn}")
        self.run_step("wait until element is visible", "${loc_fullNameColumn}")
        self._log_step("click element    ${loc_fullNameColumn}")
        self.run_step("click element", "${loc_fullNameColumn}")
        self._log_step("sleep    2s    # Let table get sorted")
        self.run_step("sleep", "2s", "# Let table get sorted")
        return None

    def login_user_role_profile_by_full_name(self, name= None):
        '''Login User Role Profile By Full Name - MIGRATED\nClicks the Login button for the first user with the matching full name.\nArguments:\n| ${name} | The full name to find. |'''
        self._log_keyword_start("Login User Role Profile By Full Name")
        self.set_var("name", name)
        self._log_step("${userProfileLogin} =    replace string    ${loc_userLoginByFullName}    __FULLNAME__    ${name}")
        _result = self.run_step("replace string", "${loc_userLoginByFullName}", "__FULLNAME__", "${name}")
        self.set_var("userProfileLogin", _result)
        self._log_step("wait until element is visible    ${userProfileLogin}")
        self.run_step("wait until element is visible", "${userProfileLogin}")
        self._log_step("click element    ${userProfileLogin}")
        self.run_step("click element", "${userProfileLogin}")
        return None

    def click_login_link_of_customer_support_user_on_setup_users_page(self, index= 1):
        '''Click Login Link Of Customer Support User On Setup Users Page - MIGRATED\nClicks 'Login' link besides the user whose profile is iMatrix Customer Support and role is onboarding consultant on Setup Users page.\n*Argument(s):*\n- ${index} - Index of the 'Login' link besides the user whose profile is iMatrix Customer Support and role is onboarding consultant on Setup Users page'''
        self._log_keyword_start("Click Login Link Of Customer Support User On Setup Users Page")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible    ${loc_link_customerSupportUserLogin_pSetupUsers}\\[${index}]    ${WAIT}    The 'Login' link besides the user whose profile is iMatrix Customer Support and role is onboarding consultant at index '${index}' is not visible on Setup Users page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_customerSupportUserLogin_pSetupUsers}\\[${index}]", "${WAIT}", "The 'Login' link besides the user whose profile is iMatrix Customer Support and role is onboarding consultant at index '${index}' is not visible on Setup Users page.")
        self._log_step("Click Element    ${loc_link_customerSupportUserLogin_pSetupUsers}\\[${index}]")
        self.run_step("Click Element", "${loc_link_customerSupportUserLogin_pSetupUsers}\\[${index}]")
        return None
