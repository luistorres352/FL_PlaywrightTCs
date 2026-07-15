from library.robot_resource_base import RobotResourceBase


class PomOwnershipEdit(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_ownershipEditHeader = "xpath=//h1[@class='pageType' and text()='Ownership Edit']"
        self._variables["loc_ownershipEditHeader"] = self.__loc_ownershipEditHeader
        self.__loc_ownershipEditLookupIcon = "css=a[id*=newOwn]"
        self._variables["loc_ownershipEditLookupIcon"] = self.__loc_ownershipEditLookupIcon
        self.__loc_ownershipEditLookupName = "xpath=//th/a[text()='_USER_']    # Replace _USER_ with string of user name"
        self._variables["loc_ownershipEditLookupName"] = self.__loc_ownershipEditLookupName
        self.__loc_ownershipEditSearchFrame = "css=#searchFrame"
        self._variables["loc_ownershipEditSearchFrame"] = self.__loc_ownershipEditSearchFrame
        self.__loc_ownershipEditResultsFrame = "css=#resultsFrame"
        self._variables["loc_ownershipEditResultsFrame"] = self.__loc_ownershipEditResultsFrame
        self.__loc_ownershipEditSearchName = "css=div.lookup input#lksrch"
        self._variables["loc_ownershipEditSearchName"] = self.__loc_ownershipEditSearchName
        self.__loc_ownershipEditSearchGo = "css=input[name='go']"
        self._variables["loc_ownershipEditSearchGo"] = self.__loc_ownershipEditSearchGo
        self.__loc_ownershipEditSaveBtn = "css=#bottomButtonRow > input[name='save']"
        self._variables["loc_ownershipEditSaveBtn"] = self.__loc_ownershipEditSaveBtn
        self.__loc_textbox_owner_pOwnershipEdit = "css=#newOwn"
        self._variables["loc_textbox_owner_pOwnershipEdit"] = self.__loc_textbox_owner_pOwnershipEdit

    def verify_ownership_edit_page_loaded(self):
        '''Verify Ownership Edit Page Loaded - MIGRATED\nVerifies the Ownership Edit Page is displayed'''
        self._log_keyword_start("Verify Ownership Edit Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditHeader}", "${WAIT}")
        return None

    def add_new_opportunity_owner_user(self, user= None):
        '''Add New Opportunity Owner User - MIGRATED\nClicks the given user in the lookup of the Ownership Edit page\n*Argument(s):*\n| ${user} | String of the user that will be clicked |'''
        self._log_keyword_start("Add New Opportunity Owner User")
        self.set_var("user", user)
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditLookupIcon}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditLookupIcon}", "${WAIT}")
        self._log_step("Click Element    ${loc_ownershipEditLookupIcon}")
        self.run_step("Click Element", "${loc_ownershipEditLookupIcon}")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Select New Window")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Select New Window")
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditSearchFrame}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditSearchFrame}", "${WAIT}")
        self._log_step("Select Frame    ${loc_ownershipEditSearchFrame}")
        self.run_step("Select Frame", "${loc_ownershipEditSearchFrame}")
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditSearchName}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditSearchName}")
        self._log_step("Input Text    ${loc_ownershipEditSearchName}    ${user}")
        self.run_step("Input Text", "${loc_ownershipEditSearchName}", "${user}")
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditSearchGo}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditSearchGo}")
        self._log_step("Click Element    ${loc_ownershipEditSearchGo}")
        self.run_step("Click Element", "${loc_ownershipEditSearchGo}")
        self._log_step("Repeat Keyword    2 times    Unselect Frame")
        self.run_step("Repeat Keyword", "2 times", "Unselect Frame")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    Select Frame    ${loc_ownershipEditResultsFrame}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "Select Frame", "${loc_ownershipEditResultsFrame}")
        self._log_step("${locator}=    Replace String    ${loc_ownershipEditLookupName}    _USER_    ${user}")
        _result = self.run_step("Replace String", "${loc_ownershipEditLookupName}", "_USER_", "${user}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        self._log_step("@{windows}=    Wait Until Keyword Succeeds    10s    2s    List Windows")
        _result = self.run_step("Wait Until Keyword Succeeds", "10s", "2s", "List Windows")
        self.set_var("windows", _result)
        self._log_step("Switch Window    ${windows}[0]")
        self.run_step("Switch Window", "${windows}[0]")
        return None

    def click_ownership_edit_save_button(self):
        '''Click Ownership Edit Save Button - MIGRATED\nClicks the Save button in the Ownership Edit page'''
        self._log_keyword_start("Click Ownership Edit Save Button")
        self._log_step("Wait Until Element Is Visible    ${loc_ownershipEditSaveBtn}")
        self.run_step("Wait Until Element Is Visible", "${loc_ownershipEditSaveBtn}")
        self._log_step("Click Element    ${loc_ownershipEditSaveBtn}")
        self.run_step("Click Element", "${loc_ownershipEditSaveBtn}")
        return None

    def enter_owner_on_ownership_edit_page(self, owner= None):
        '''Enter Owner On Ownership Edit Page - MIGRATED\nEnters owner into owner field on ownership edit page\n*Argument:*\n- ${owner} - Text of owner to enter'''
        self._log_keyword_start("Enter Owner On Ownership Edit Page")
        self.set_var("owner", owner)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_owner_pOwnershipEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_owner_pOwnershipEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_owner_pOwnershipEdit}    ${owner}")
        self.run_step("Input Text", "${loc_textbox_owner_pOwnershipEdit}", "${owner}")
        return None
