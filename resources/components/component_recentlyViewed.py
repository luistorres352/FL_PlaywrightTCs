from library.robot_resource_base import RobotResourceBase


class ComponentRecentlyViewed(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_block_recentlyViewedHead_cRecentlyViewed = "xpath=//div[contains(@class,'page-header') and .//span[.='Recently Viewed'] and .//span[.='__NAME__']]    # Replace __NAME__ with page name."
        self._variables["locTemplate_block_recentlyViewedHead_cRecentlyViewed"] = self.__locTemplate_block_recentlyViewedHead_cRecentlyViewed
        self.__locTemplate_btn_specificBtn_cRecentlyViewed = "xpath=//div[contains(@class,'oneContent active')]//*[@href and @title='__NAME__' or text()='__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_specificBtn_cRecentlyViewed"] = self.__locTemplate_btn_specificBtn_cRecentlyViewed
        self.__locTemplate_btn_showMoreAction_cRecentlyViewed = "xpath=//div[contains(@class,'oneContent active')]//tr[.//a[.='__NAME__']]//td[last()]//a    # Replace __NAME__ with column name's value."
        self._variables["locTemplate_btn_showMoreAction_cRecentlyViewed"] = self.__locTemplate_btn_showMoreAction_cRecentlyViewed
        self.__locTemplate_btn_deleteModal_cRecentlyViewed = "xpath=//button[.//*[.='__NAME__']]    # Replace __NAME__ with button's name."
        self._variables["locTemplate_btn_deleteModal_cRecentlyViewed"] = self.__locTemplate_btn_deleteModal_cRecentlyViewed
        self.__loc_txt_name_cRecentlyViewed = "xpath=(//div[contains(@class,'oneContent active')]//table[contains(@class,'table')]//tbody/tr/th)"
        self._variables["loc_txt_name_cRecentlyViewed"] = self.__loc_txt_name_cRecentlyViewed
        self.__locTemplate_link_name_cRecentlyViewed = "xpath=(//div[contains(@class,'active lafPageHost')]//table[contains(@class,'table')]//tbody//span//*[contains(text(),'__NAME__')])  # Replace __NAME__ with specific value in name column."
        self._variables["locTemplate_link_name_cRecentlyViewed"] = self.__locTemplate_link_name_cRecentlyViewed
        self.__loc_pmLink_name_cRecentlyViewed = "xpath=(//div[contains(@class,'active lafPageHost')]//table[contains(@class,'table')]//tbody//slot/span[contains(.,'PM-')])  # Replace __NAME__ with specific value in name column."
        self._variables["loc_pmLink_name_cRecentlyViewed"] = self.__loc_pmLink_name_cRecentlyViewed
        self.__locTemplate_link_nameWithSpecificValue_cRecentlyViewed = "xpath=(//div[contains(@class,'active lafPageHost')]//table[contains(@class,'table')]//tbody/tr[.//span[.='__VALUE__']]//span//*[contains(.,'__NAME__')])  # Replace __VALUE__ and __NAME__ with specific value in name column."
        self._variables["locTemplate_link_nameWithSpecificValue_cRecentlyViewed"] = self.__locTemplate_link_nameWithSpecificValue_cRecentlyViewed
        self.__loc_link_name_cRecentlyViewed = "xpath=(//div[contains(@class,'active lafPageHost')]//table[contains(@class,'table')]//tbody//th//a)"
        self._variables["loc_link_name_cRecentlyViewed"] = self.__loc_link_name_cRecentlyViewed
        self.__locTemplate_block_cellValue_cRecentlyViewed = "xpath=(//table[contains(@class,'table')]//tbody//td[contains(.,'__NAME__')])  # Replace __NAME__ with specific cell value in one column."
        self._variables["locTemplate_block_cellValue_cRecentlyViewed"] = self.__locTemplate_block_cellValue_cRecentlyViewed
        self.__locTemplate_block_dropdownMenu_cRecentlyViewed = "xpath=//*[@class='container' and .//*[contains(.,'__TEXT__')]]    # Replace __TEXT__ with specific text in dropdown menu."
        self._variables["locTemplate_block_dropdownMenu_cRecentlyViewed"] = self.__locTemplate_block_dropdownMenu_cRecentlyViewed
        self.__locTemplate_input_searchField_cRecentlyViewed = "xpath=//*[contains(@class,'slds-form-element') and .//*[contains(.,'__NAME__')]]//input    # Replace '__NAME__' with Recent List Views or Search this list"
        self._variables["locTemplate_input_searchField_cRecentlyViewed"] = self.__locTemplate_input_searchField_cRecentlyViewed
        self.__locTemplate_block_optionInDropdownMenu_cRecentlyViewed = "xpath=//*[contains(@class,'slds-dropdown__item') and .//*[contains(.,'__TEXT__')]]/a    # Replace __TEXT__ with specific text in dropdown menu."
        self._variables["locTemplate_block_optionInDropdownMenu_cRecentlyViewed"] = self.__locTemplate_block_optionInDropdownMenu_cRecentlyViewed
        self.__locTemplate_block_statusInfo_cRecentlyViewed = "xpath=//*[force-list-view-manager-status-info and contains(.,'__TEXT__')]    # Replace __TEXT__ with specific text"
        self._variables["locTemplate_block_statusInfo_cRecentlyViewed"] = self.__locTemplate_block_statusInfo_cRecentlyViewed
        self.__locTemplate_block_specificCell_cRecentlyViewed = "xpath=//tr[.//a[.='__NAME__']]//td[__COLUMN__]//span[@data-aura-class or @class='slds-truncate']    #Replace '__NAME__' with specific rwo data, replace '__COLUMN__' with column number"
        self._variables["locTemplate_block_specificCell_cRecentlyViewed"] = self.__locTemplate_block_specificCell_cRecentlyViewed
        self.__locTemplate_block_specificCellLink_cRecentlyViewed = "xpath=//tr[.//a[.='__NAME__']]//th[__COLUMN__]//a[@data-aura-class]   #Replace '__NAME__' with specific rwo data, replace '__COLUMN__' with column number"
        self._variables["locTemplate_block_specificCellLink_cRecentlyViewed"] = self.__locTemplate_block_specificCellLink_cRecentlyViewed
        self.__loc_dropdown_headerRecentView_cRecentlyViewed = "css=.slds-page-header__name-switcher button.slds-button"
        self._variables["loc_dropdown_headerRecentView_cRecentlyViewed"] = self.__loc_dropdown_headerRecentView_cRecentlyViewed
        self.__loc_convertModal_convertButton = "xpath=//div[contains(@class, 'modal-footer')]//button[.=\"Convert\"]"
        self._variables["loc_convertModal_convertButton"] = self.__loc_convertModal_convertButton

    def verify_recently_viewed_section_by_name_loaded(self, txt_name= None):
        '''Verify Recently Viewed Section By Name Loaded - MIGRATED\nVerify whether the Recently Viewed section loaded or not.\n*Argument:*\n- ${txt_name} - Text of page name.'''
        self._log_keyword_start("Verify Recently Viewed Section By Name Loaded")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_recentlyViewedHead_cRecentlyViewed}    Replace String    ${locTemplate_block_recentlyViewedHead_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_recentlyViewedHead_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("block_recentlyViewedHead_cRecentlyViewed", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${block_recentlyViewedHead_cRecentlyViewed}    ${WAIT}    The recently viewed section of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${block_recentlyViewedHead_cRecentlyViewed}", "${WAIT}", "The recently viewed section of '${txt_name}' is not visible.")
        return None

    def get_the_specific_cell_value_in_recently_viewed(self, txt_rawname= None, columnnumber= None):
        '''Get The Specific Cell Value In Recently Viewed - MIGRATED\nReturns the specific cell value.\n*Arguments:*\n- ${txt_rawName} - The specific row value.\n- ${columnNumber} - The specific column number.\n*Returns:*\n- ${value} - The cell value.'''
        self._log_keyword_start("Get The Specific Cell Value In Recently Viewed")
        self.set_var("txt_rawname", txt_rawname)
        self.set_var("columnnumber", columnnumber)
        self._log_step("${block_specificCell_cRecentlyViewed}    Replace String    ${locTemplate_block_specificCell_cRecentlyViewed}    __NAME__     ${txt_rawName}")
        _result = self.run_step("Replace String", "${locTemplate_block_specificCell_cRecentlyViewed}", "__NAME__", "${txt_rawName}")
        self.set_var("block_specificCell_cRecentlyViewed", _result)
        self._log_step("${block_specificCell_cRecentlyViewed}    Replace String    ${block_specificCell_cRecentlyViewed}    __COLUMN__     ${columnNumber}")
        _result = self.run_step("Replace String", "${block_specificCell_cRecentlyViewed}", "__COLUMN__", "${columnNumber}")
        self.set_var("block_specificCell_cRecentlyViewed", _result)
        self._log_step("Wait Until Element Is Visible     ${block_specificCell_cRecentlyViewed}    ${WAIT}    The cell value for '${txt_rawName}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_specificCell_cRecentlyViewed}", "${WAIT}", "The cell value for '${txt_rawName}' is not visible.")
        self._log_step("${value}    Get Text     ${block_specificCell_cRecentlyViewed}")
        _result = self.run_step("Get Text", "${block_specificCell_cRecentlyViewed}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def click_button_by_name_at_right_top_of_recently_viewed(self, txt_name= None):
        '''Click Button By Name At Right Top Of Recently Viewed - MIGRATED\nClick specific button by name at the right top of recently viewed section.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name At Right Top Of Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_specificBtn_cRecentlyViewed}    Replace String    ${locTemplate_btn_specificBtn_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specificBtn_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("btn_specificBtn_cRecentlyViewed", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Page Contains Element     ${btn_specificBtn_cRecentlyViewed}    ${WAIT}    The '${txt_name}' button at the right top of section is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Page Contains Element", "${btn_specificBtn_cRecentlyViewed}", "${WAIT}", "The '${txt_name}' button at the right top of section is not visible.")
        self._log_step("Click Element Using Javascript   ${btn_specificBtn_cRecentlyViewed}")
        self.run_step("Click Element Using Javascript", "${btn_specificBtn_cRecentlyViewed}")
        return None

    def click_show_more_actions_button_by_name_in_recently_viewed(self, txt_name= None):
        '''Click Show More Actions Button By Name In Recently Viewed - MIGRATED\nClick Show More Actions button by record name on recently viewed section.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Show More Actions Button By Name In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_showMoreAction_cRecentlyViewed}    Replace String    ${locTemplate_btn_showMoreAction_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_showMoreAction_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("btn_showMoreAction_cRecentlyViewed", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_showMoreAction_cRecentlyViewed}    ${WAIT}    The show more action button of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_showMoreAction_cRecentlyViewed}", "${WAIT}", "The show more action button of '${txt_name}' is not visible.")
        self._log_step("Click Element Using Javascript    ${btn_showMoreAction_cRecentlyViewed}")
        self.run_step("Click Element Using Javascript", "${btn_showMoreAction_cRecentlyViewed}")
        return None

    def click_header_recently_viewed_dropdown_in_recently_viewed(self):
        '''Click Header Recently Viewed Dropdown In Recently Viewed - MIGRATED\nClick Header Recently Viewed Dropdown on recently viewed section.'''
        self._log_keyword_start("Click Header Recently Viewed Dropdown In Recently Viewed")
        self._log_step("Wait Until Element Is Visible     ${loc_dropdown_headerRecentView_cRecentlyViewed}    ${WAIT}    The Header Recently Viewed Dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_headerRecentView_cRecentlyViewed}", "${WAIT}", "The Header Recently Viewed Dropdown is not visible.")
        self._log_step("Click Element    ${loc_dropdown_headerRecentView_cRecentlyViewed}")
        self.run_step("Click Element", "${loc_dropdown_headerRecentView_cRecentlyViewed}")
        return None

    def click_button_by_name_in_recently_viewed(self, txt_name= None):
        '''Click Button By Name In Recently Viewed - MIGRATED\nClick button by record name in delete modal on recently viewed section.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_deleteModal_cRecentlyViewed}    Replace String    ${locTemplate_btn_deleteModal_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_deleteModal_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("btn_deleteModal_cRecentlyViewed", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_deleteModal_cRecentlyViewed}    ${WAIT}    The button of '${txt_name}' in delete modal is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_deleteModal_cRecentlyViewed}", "${WAIT}", "The button of '${txt_name}' in delete modal is not visible.")
        self._log_step("Click Element Using Javascript    ${btn_deleteModal_cRecentlyViewed}")
        self.run_step("Click Element Using Javascript", "${btn_deleteModal_cRecentlyViewed}")
        return None

    def click_convert_button_in_convert_lead_modal(self):
        '''Click Convert Button in Convert Lead Modal - MIGRATED\nClicks the 'Convert' button in the Convert Lead Modal'''
        self._log_keyword_start("Click Convert Button in Convert Lead Modal")
        self._log_step("Wait Until Element Is Visible     ${loc_convertModal_convertButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_convertModal_convertButton}")
        self._log_step("Click Element    ${loc_convertModal_convertButton}")
        self.run_step("Click Element", "${loc_convertModal_convertButton}")
        return None

    def get_name_value_list_in_recently_viewed(self):
        '''Get Name Value List In Recently Viewed - MIGRATED\nGet the values of name column in recently viewed table.\n*Returns:*\n- ${nameList} - The values in the table.'''
        self._log_keyword_start("Get Name Value List In Recently Viewed")
        self._log_step("${nameList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("nameList", _result)
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m    1s    Wait Until Element Is Visible     ${loc_txt_name_cRecentlyViewed}    ${WAIT}    The table in popup is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Visible", "${loc_txt_name_cRecentlyViewed}", "${WAIT}", "The table in popup is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Run Keyword If    not ${isVisible}    Run Keywords    Reload Page    AND Sleep 2s")
        self.run_step("Run Keyword If", "not ${isVisible}", "Run Keywords", "Reload Page", "AND Sleep 2s")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Return From Keyword If    not ${isVisible}    Wait Until Element Is Visible    ${loc_txt_name_cRecentlyViewed}    ${WAIT}    The table in popup is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Return From Keyword If", "not ${isVisible}", "Wait Until Element Is Visible", "${loc_txt_name_cRecentlyViewed}", "${WAIT}", "The table in popup is not visible.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword If    not ${isDisplayed}    ${nameList}")
        self.run_step("Return From Keyword If", "not ${isDisplayed}", "${nameList}")
        self._log_step("${count}    Get Element Count    ${loc_txt_name_cRecentlyViewed}")
        _result = self.run_step("Get Element Count", "${loc_txt_name_cRecentlyViewed}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_name}    Get Text    ${loc_txt_name_cRecentlyViewed}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_txt_name_cRecentlyViewed}\\[${index}]")
        self.set_var("txt_name", _result)
        self._log_step("Append To List    ${nameList}    ${txt_name}")
        self.run_step("Append To List", "${nameList}", "${txt_name}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${nameList}")
        self.run_step("Return From Keyword", "${nameList}")
        return None

    def click_name_column_by_text_in_recently_viewed(self, txt_name= None):
        '''Click Name Column By Text In Recently Viewed - MIGRATED\nClicks link in name column by name in recently viewed table.\n*Argument:*\n- ${txt_name} - Text of name.'''
        self._log_keyword_start("Click Name Column By Text In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("Reload Page")
        self.run_step("Reload Page")
        self._log_step("${loc_pmLink_name}    Set Variable If    '${txt_name}'=='PM-'    ${loc_pmLink_name_cRecentlyViewed}    ${locTemplate_link_name_cRecentlyViewed}")
        _result = self.run_step("Set Variable If", "'${txt_name}'=='PM-'", "${loc_pmLink_name_cRecentlyViewed}", "${locTemplate_link_name_cRecentlyViewed}")
        self.set_var("loc_pmLink_name", _result)
        self._log_step("${link_name_cRecentlyViewed}    Replace String    ${loc_pmLink_name}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${loc_pmLink_name}", "__NAME__", "${txt_name}")
        self.set_var("link_name_cRecentlyViewed", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible      ${link_name_cRecentlyViewed}    ${WAIT}    The '${txt_name}' name link is not visible in recently viewed table.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_name_cRecentlyViewed}", "${WAIT}", "The '${txt_name}' name link is not visible in recently viewed table.")
        self._log_step("Scroll To Element     ${link_name_cRecentlyViewed}")
        self.run_step("Scroll To Element", "${link_name_cRecentlyViewed}")
        self._log_step("${isClick}    Run Keyword And Return Status    Click Element   ${link_name_cRecentlyViewed}")
        _result = self.run_step("Run Keyword And Return Status", "Click Element", "${link_name_cRecentlyViewed}")
        self.set_var("isClick", _result)
        self._log_step("Run Keyword If    not ${isClick}    Click Element Using Javascript    ${link_name_cRecentlyViewed}")
        self.run_step("Run Keyword If", "not ${isClick}", "Click Element Using Javascript", "${link_name_cRecentlyViewed}")
        return None

    def click_name_column_by_index_in_recently_viewed(self, index= 1):
        '''Click Name Column By Index In Recently Viewed - MIGRATED\nClicks link in name column by index in recently viewed table.\n*Argument:*\n- ${index} - Index of name, row number.'''
        self._log_keyword_start("Click Name Column By Index In Recently Viewed")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible      ${loc_link_name_cRecentlyViewed}\\[${index}]    ${WAIT}    The '${index}' name link is not visible in recently viewed table.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_name_cRecentlyViewed}\\[${index}]", "${WAIT}", "The '${index}' name link is not visible in recently viewed table.")
        self._log_step("Scroll To Element     ${loc_link_name_cRecentlyViewed}\\[${index}]")
        self.run_step("Scroll To Element", "${loc_link_name_cRecentlyViewed}\\[${index}]")
        self._log_step("Click Element Using Javascript    ${loc_link_name_cRecentlyViewed}\\[${index}]")
        self.run_step("Click Element Using Javascript", "${loc_link_name_cRecentlyViewed}\\[${index}]")
        return None

    def click_name_column_by_name_with_special_value_in_recently_viewed(self, specialvalue= None, txt_name= None):
        '''Click Name Column By Name With Special Value In Recently Viewed - MIGRATED\nClicks lin in name column by name and other special value in recently view table.\n*Argument:*\n- ${specialValue} - Another column of data values makes it more concrete.\n- ${txt_name} - Text of name.'''
        self._log_keyword_start("Click Name Column By Name With Special Value In Recently Viewed")
        self.set_var("specialvalue", specialvalue)
        self.set_var("txt_name", txt_name)
        self._log_step("${link_nameWithSpecificValue_cRecentlyViewed}    Replace String    ${locTemplate_link_nameWithSpecificValue_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_nameWithSpecificValue_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("link_nameWithSpecificValue_cRecentlyViewed", _result)
        self._log_step("${link_nameWithSpecificValue}    Replace String    ${link_nameWithSpecificValue_cRecentlyViewed}    __VALUE__    ${specialValue}")
        _result = self.run_step("Replace String", "${link_nameWithSpecificValue_cRecentlyViewed}", "__VALUE__", "${specialValue}")
        self.set_var("link_nameWithSpecificValue", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible      ${link_nameWithSpecificValue}    ${WAIT}    The '${txt_name}' name link with special value '${specialValue}' is not visible in recently viewed table.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_nameWithSpecificValue}", "${WAIT}", "The '${txt_name}' name link with special value '${specialValue}' is not visible in recently viewed table.")
        self._log_step("Scroll To Element     ${link_nameWithSpecificValue}")
        self.run_step("Scroll To Element", "${link_nameWithSpecificValue}")
        self._log_step("${isClick}    Run Keyword And Return Status    Click Element    ${link_nameWithSpecificValue}")
        _result = self.run_step("Run Keyword And Return Status", "Click Element", "${link_nameWithSpecificValue}")
        self.set_var("isClick", _result)
        self._log_step("Run Keyword Unless    ${isClick}    Click Element Using Javascript    ${link_nameWithSpecificValue}")
        self.run_step("Run Keyword Unless", "${isClick}", "Click Element Using Javascript", "${link_nameWithSpecificValue}")
        self._log_step("Sleep    1s")
        self.run_step("Sleep", "1s")
        return None

    def confirm_specific_column_by_text_is_displayed_in_recently_viewed(self, txt_name= None):
        '''Confirm Specific Column By Text Is Displayed In Recently Viewed - MIGRATED\nConfirm the column by name is displayed in recently viewed table.\n*Argument:*\n- ${txt_name} - Text of name.'''
        self._log_keyword_start("Confirm Specific Column By Text Is Displayed In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_cellValue_cRecentlyViewed}    Replace String    ${locTemplate_block_cellValue_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_cellValue_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("block_cellValue_cRecentlyViewed", _result)
        self._log_step("Scroll To Element    ${block_cellValue_cRecentlyViewed}")
        self.run_step("Scroll To Element", "${block_cellValue_cRecentlyViewed}")
        self._log_step("Wait Until Element Is Visible      ${block_cellValue_cRecentlyViewed}    ${WAIT}    The '${txt_name}' value is not visible in recently viewed table.")
        self.run_step("Wait Until Element Is Visible", "${block_cellValue_cRecentlyViewed}", "${WAIT}", "The '${txt_name}' value is not visible in recently viewed table.")
        return None

    def confirm_filter_view_dropdown_menu_is_displayed_in_recently_viewed(self, txt_name= None):
        '''Confirm Filter View Dropdown Menu Is Displayed In Recently Viewed - MIGRATED\nVerify whether the dropdown menu with the specific text is loaded or not.\n*Argument:*\n- ${txt_name} - Text of the specific text in dropdown menu.'''
        self._log_keyword_start("Confirm Filter View Dropdown Menu Is Displayed In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${loc_block_dropdownMenu}    Replace String    ${locTemplate_block_dropdownMenu_cRecentlyViewed}    __TEXT__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_dropdownMenu_cRecentlyViewed}", "__TEXT__", "${txt_name}")
        self.set_var("loc_block_dropdownMenu", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_block_dropdownMenu}     ${WAIT}    The dropdown menu with the text '${txt_name}' is not visible in recently viewed table.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_dropdownMenu}", "${WAIT}", "The dropdown menu with the text '${txt_name}' is not visible in recently viewed table.")
        return None

    def input_search_text_in_recently_viewed(self, txt_name= None, txt_search= None):
        '''Input Search Text In Recently Viewed - MIGRATED\nInput the search text in specific dropdown menu of Recently Viewed.\n*Argument:*\n- ${txt_name} - The specific text for search input box. Such as Recent List Views or Search this list.\n- ${txt_search} - The specific search text to be inputed.'''
        self._log_keyword_start("Input Search Text In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_search", txt_search)
        self._log_step("${loc_input_searchField}    Replace String    ${locTemplate_input_searchField_cRecentlyViewed}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_searchField_cRecentlyViewed}", "__NAME__", "${txt_name}")
        self.set_var("loc_input_searchField", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_input_searchField}     ${WAIT}    The input box of dropdown menu with the text '${txt_name}' is not visible in recently viewed table.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_searchField}", "${WAIT}", "The input box of dropdown menu with the text '${txt_name}' is not visible in recently viewed table.")
        self._log_step("Input Text    ${loc_input_searchField}    ${txt_search}")
        self.run_step("Input Text", "${loc_input_searchField}", "${txt_search}")
        self._log_step("Press Keys    ${loc_input_searchField}    RETURN")
        self.run_step("Press Keys", "${loc_input_searchField}", "RETURN")
        self._log_step("Sleep   3s    #Wait for searching finished")
        self.run_step("Sleep", "3s", "#Wait for searching finished")
        return None

    def click_option_by_name_in_recent_list_views_dropdown_in_recently_viewed(self, txt_name= None):
        '''Click Option By Name In Recent List Views Dropdown In Recently Viewed - MIGRATED\nClick the specific option in dropdown menu of Recently Viewed.\n*Argument:*\n- ${txt_name} - Text of the specific text in dropdown menu.'''
        self._log_keyword_start("Click Option By Name In Recent List Views Dropdown In Recently Viewed")
        self.set_var("txt_name", txt_name)
        self._log_step("${loc_block_optionInDropdownMenu}    Replace String    ${locTemplate_block_optionInDropdownMenu_cRecentlyViewed}    __TEXT__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_optionInDropdownMenu_cRecentlyViewed}", "__TEXT__", "${txt_name}")
        self.set_var("loc_block_optionInDropdownMenu", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_block_optionInDropdownMenu}     ${WAIT}    The specific option with the text '${txt_name}' of dropdown menu is not visible in recently viewed table.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_optionInDropdownMenu}", "${WAIT}", "The specific option with the text '${txt_name}' of dropdown menu is not visible in recently viewed table.")
        self._log_step("Click Element Using Javascript    ${loc_block_optionInDropdownMenu}")
        self.run_step("Click Element Using Javascript", "${loc_block_optionInDropdownMenu}")
        return None

    def confirm_specific_text_of_filter_view_is_displayed_in_recently_viewed(self, txt_filter= None):
        '''Confirm Specific Text Of Filter View Is Displayed In Recently Viewed - MIGRATED\nVerify whether the specific text of dropdown is displayed or not.\n*Arguments:*\n- ${txt_filter} - The specific text of filter.'''
        self._log_keyword_start("Confirm Specific Text Of Filter View Is Displayed In Recently Viewed")
        self.set_var("txt_filter", txt_filter)
        self._log_step("${loc_block_statusInfo}    Replace String    ${locTemplate_block_statusInfo_cRecentlyViewed}    __TEXT__    ${txt_filter}")
        _result = self.run_step("Replace String", "${locTemplate_block_statusInfo_cRecentlyViewed}", "__TEXT__", "${txt_filter}")
        self.set_var("loc_block_statusInfo", _result)
        self._log_step("Wait Until Keyword Succeeds    60s    2s    Wait Until Element Is Visible    ${loc_block_statusInfo}    ${WAIT}    The '${txt_filter}' view of filter is not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "60s", "2s", "Wait Until Element Is Visible", "${loc_block_statusInfo}", "${WAIT}", "The '${txt_filter}' view of filter is not loaded.")
        return None

    def select_option_by_name_from_view_dropdown_in_recently_viewed(self, dropdownname= None, optionname= None, filtertxt= None):
        '''Select Option By Name From View Dropdown In Recently Viewed - MIGRATED\nSelect specific option by name from view dropdown.\n*Arguments:*\n- ${dropdownName} - Text of dropdown name.\n- ${optionName} - Text of option name.\n- ${filterTxt} - Text of filter message.'''
        self._log_keyword_start("Select Option By Name From View Dropdown In Recently Viewed")
        self.set_var("dropdownname", dropdownname)
        self.set_var("optionname", optionname)
        self.set_var("filtertxt", filtertxt)
        self._log_step("Click Button By Name At Right Top Of Recently Viewed    ${EMPTY}")
        self.run_step("Click Button By Name At Right Top Of Recently Viewed", "${EMPTY}")
        self._log_step("Confirm Filter View Dropdown Menu Is Displayed In Recently Viewed    ${dropdownName}")
        self.run_step("Confirm Filter View Dropdown Menu Is Displayed In Recently Viewed", "${dropdownName}")
        self._log_step("Click Option By Name In Recent List Views Dropdown In Recently Viewed    ${optionName}")
        self.run_step("Click Option By Name In Recent List Views Dropdown In Recently Viewed", "${optionName}")
        self._log_step("Confirm Specific Text Of Filter View Is Displayed In Recently Viewed    ${filterTxt}")
        self.run_step("Confirm Specific Text Of Filter View Is Displayed In Recently Viewed", "${filterTxt}")
        return None

    def get_the_specific_cell_link_value_in_recently_viewed(self, txt_rawname= None, columnnumber= None):
        '''Get The Specific Cell Link Value In Recently Viewed - MIGRATED\nReturns the specific cell link value.\n*Arguments:*\n- ${txt_rawName} - The specific row value.\n- ${columnNumber} - The specific column number.\n*Returns:*\n- ${value} - The cell value.'''
        self._log_keyword_start("Get The Specific Cell Link Value In Recently Viewed")
        self.set_var("txt_rawname", txt_rawname)
        self.set_var("columnnumber", columnnumber)
        self._log_step("${block_specificLink_cRecentlyViewed}    Replace String    ${locTemplate_block_specificCellLink_cRecentlyViewed}    __NAME__     ${txt_rawName}")
        _result = self.run_step("Replace String", "${locTemplate_block_specificCellLink_cRecentlyViewed}", "__NAME__", "${txt_rawName}")
        self.set_var("block_specificLink_cRecentlyViewed", _result)
        self._log_step("${block_specificLink_cRecentlyViewed}    Replace String    ${block_specificLink_cRecentlyViewed}    __COLUMN__     ${columnNumber}")
        _result = self.run_step("Replace String", "${block_specificLink_cRecentlyViewed}", "__COLUMN__", "${columnNumber}")
        self.set_var("block_specificLink_cRecentlyViewed", _result)
        self._log_step("Wait Until Element Is Visible     ${block_specificLink_cRecentlyViewed}    ${WAIT}    The cell value for '${txt_rawName}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_specificLink_cRecentlyViewed}", "${WAIT}", "The cell value for '${txt_rawName}' is not visible.")
        self._log_step("${value}    Get Text     ${block_specificLink_cRecentlyViewed}")
        _result = self.run_step("Get Text", "${block_specificLink_cRecentlyViewed}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None
