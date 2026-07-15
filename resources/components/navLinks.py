from library.robot_resource_base import RobotResourceBase


class NavLinks(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_link_setup_cNavLinks = "xpath=//a[@id='setupLink']"
        self._variables["loc_link_setup_cNavLinks"] = self.__loc_link_setup_cNavLinks
        self.__loc_link_username_cNavLinks = "css=#userNavLabel"
        self._variables["loc_link_username_cNavLinks"] = self.__loc_link_username_cNavLinks
        self.__locTemplate_link_usernameDropdownOption_cNavLinks = "xpath=//a[contains(@class,'menuButtonMenuLink')][contains(text(),'__TEXT__')]"
        self._variables["locTemplate_link_usernameDropdownOption_cNavLinks"] = self.__locTemplate_link_usernameDropdownOption_cNavLinks
        self.__loc_link_usernameInLightningView_cNavLinks = "css=span.forceSocialPhoto div span"
        self._variables["loc_link_usernameInLightningView_cNavLinks"] = self.__loc_link_usernameInLightningView_cNavLinks
        self.__locTemplate_link_userDropdownOptionLightning_cNavLinks = "xpath=//div[contains(@class,'profile-card')]//a[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_link_userDropdownOptionLightning_cNavLinks"] = self.__locTemplate_link_userDropdownOptionLightning_cNavLinks
        self.__locTemplate_link_nav_cNavLinks = "xpath=//div[@class='linkElements']/a[contains(.,'__NAME__')]    # Replace __NAME__ with nav link name like Switch to Lightning Experience/Setup."
        self._variables["locTemplate_link_nav_cNavLinks"] = self.__locTemplate_link_nav_cNavLinks

    def click_setup_link_in_nav_links(self):
        '''Click Setup Link In Nav Links - MIGRATED\nClicks on the Setup link'''
        self._log_keyword_start("Click Setup Link In Nav Links")
        self._log_step("wait until element is visible    ${loc_link_setup_cNavLinks}    30s")
        self.run_step("wait until element is visible", "${loc_link_setup_cNavLinks}", "30s")
        self._log_step("click element    ${loc_link_setup_cNavLinks}")
        self.run_step("click element", "${loc_link_setup_cNavLinks}")
        return None

    def get_current_username_in_nav_links(self):
        '''Get Current Username In Nav Links - MIGRATED\nReturns current user's username in nav links\n*Returns:*\n- ${username} - User's username'''
        self._log_keyword_start("Get Current Username In Nav Links")
        self._log_step("Wait Until Element Is Visible    ${loc_link_username_cNavLinks}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_username_cNavLinks}", "${WAIT}")
        self._log_step("${username}    Get Text    ${loc_link_username_cNavLinks}")
        _result = self.run_step("Get Text", "${loc_link_username_cNavLinks}")
        self.set_var("username", _result)
        self._log_step("Return From Keyword    ${username}")
        self.run_step("Return From Keyword", "${username}")
        return None

    def click_username_in_nav_links(self):
        '''Click Username In Nav Links - MIGRATED\nClicks username link in nav links'''
        self._log_keyword_start("Click Username In Nav Links")
        self._log_step("${classicViewUsername}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_link_username_cNavLinks}    ${WAIT}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_link_username_cNavLinks}", "${WAIT}")
        self.set_var("classicViewUsername", _result)
        self._log_step("${locator}    Set Variable If    ${classicViewUsername}    ${loc_link_username_cNavLinks}    ${loc_link_usernameInLightningView_cNavLinks}")
        _result = self.run_step("Set Variable If", "${classicViewUsername}", "${loc_link_username_cNavLinks}", "${loc_link_usernameInLightningView_cNavLinks}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_option_in_username_dropdown_in_nav_links(self, option= None):
        '''Click Option In Username Dropdown In Nav Links - MIGRATED\nClicks option in username dropdown by text in nav links section\n*Argument:*\n- ${option} - Text of option to click'''
        self._log_keyword_start("Click Option In Username Dropdown In Nav Links")
        self.set_var("option", option)
        self._log_step("${link_usernameDropdownOption_cNavLinks}    Replace String    ${locTemplate_link_usernameDropdownOption_cNavLinks}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${locTemplate_link_usernameDropdownOption_cNavLinks}", "__TEXT__", "${option}")
        self.set_var("link_usernameDropdownOption_cNavLinks", _result)
        self._log_step("${isClassic}    Run Keyword And Return Status    Wait Until Element Is Visible    ${link_usernameDropdownOption_cNavLinks}    ${WAIT}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${link_usernameDropdownOption_cNavLinks}", "${WAIT}")
        self.set_var("isClassic", _result)
        self._log_step("${locTemplate}    Set Variable If    ${isClassic}    ${locTemplate_link_usernameDropdownOption_cNavLinks}    ${locTemplate_link_userDropdownOptionLightning_cNavLinks}")
        _result = self.run_step("Set Variable If", "${isClassic}", "${locTemplate_link_usernameDropdownOption_cNavLinks}", "${locTemplate_link_userDropdownOptionLightning_cNavLinks}")
        self.set_var("locTemplate", _result)
        self._log_step("${link_usernameDropdownOption_cNavLinks}    Replace String    ${locTemplate}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${locTemplate}", "__TEXT__", "${option}")
        self.set_var("link_usernameDropdownOption_cNavLinks", _result)
        self._log_step("Wait Until Element Is Visible    ${link_usernameDropdownOption_cNavLinks}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${link_usernameDropdownOption_cNavLinks}", "${WAIT}")
        self._log_step("Click Element    ${link_usernameDropdownOption_cNavLinks}")
        self.run_step("Click Element", "${link_usernameDropdownOption_cNavLinks}")
        return None

    def switch_to_salesforce_classic_view(self):
        '''Switch To Salesforce Classic View - MIGRATED\nClicks username and switch to salesforce basic to switch to classic view'''
        self._log_keyword_start("Switch To Salesforce Classic View")
        self._log_step("Click Username In Nav Links")
        self.run_step("Click Username In Nav Links")
        self._log_step("Click Option In Username Dropdown In Nav Links    Switch to Salesforce Classic")
        self.run_step("Click Option In Username Dropdown In Nav Links", "Switch to Salesforce Classic")
        return None

    def click_nav_link_by_name_in_nav_links(self, txt_name= None):
        '''Click Nav Link By Name In Nav Links - MIGRATED\nClick nav links at the top of homepage.\n*Argument:*\n- ${txt_name} - Text of nav link like Switch to Lightning Experience/Setup/Help & Training.'''
        self._log_keyword_start("Click Nav Link By Name In Nav Links")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_nav_cNavLinks}    Replace String    ${locTemplate_link_nav_cNavLinks}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_nav_cNavLinks}", "__NAME__", "${txt_name}")
        self.set_var("link_nav_cNavLinks", _result)
        self._log_step("Wait Until Keyword Succeeds    60s    2s    Wait Until Element Is Visible    ${link_nav_cNavLinks}    ${WAIT}    The nav link '${txt_name}' is not visible on nav bar.")
        self.run_step("Wait Until Keyword Succeeds", "60s", "2s", "Wait Until Element Is Visible", "${link_nav_cNavLinks}", "${WAIT}", "The nav link '${txt_name}' is not visible on nav bar.")
        self._log_step("Click Element    ${link_nav_cNavLinks}")
        self.run_step("Click Element", "${link_nav_cNavLinks}")
        return None

    def confirm_nav_link_by_name_is_displayed_in_nav_links(self, txt_name= None):
        '''Confirm Nav Link By Name Is Displayed In Nav Links - MIGRATED\nVerify whether nav links at the top of homepage is displayed or not.\n*Argument:*\n- ${txt_name} - Text of nav link like Switch to Lightning Experience/Setup/Help & Training.'''
        self._log_keyword_start("Confirm Nav Link By Name Is Displayed In Nav Links")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_nav_cNavLinks}    Replace String    ${locTemplate_link_nav_cNavLinks}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_nav_cNavLinks}", "__NAME__", "${txt_name}")
        self.set_var("link_nav_cNavLinks", _result)
        self._log_step("Wait Until Element Is Visible    ${link_nav_cNavLinks}    1s    The nav link '${txt_name}' is not visible on nav bar.")
        self.run_step("Wait Until Element Is Visible", "${link_nav_cNavLinks}", "1s", "The nav link '${txt_name}' is not visible on nav bar.")
        return None
