from library.robot_resource_base import RobotResourceBase


class Navigation(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        # No variables defined in source resource.
        pass

    def navigate_to_account_details_page(self, accountname= None):
        '''Navigate To Account Details Page - MIGRATED\nNavigate to specific account details page.\n*Arguments:*\n- ${accountName} - Account details page.'''
        self._log_keyword_start("Navigate To Account Details Page")
        self.set_var("accountname", accountname)
        self._log_step("Search Text In Search Bar In Header     ${accountName}")
        self.run_step("Search Text In Search Bar In Header", "${accountName}")
        self._log_step("capture page screenshot")
        self.run_step("capture page screenshot")
        self._log_step("${accountsVisible}   Run Keyword And Return Status    Confirm Specific Section Is Displayed On Search Result Page    Accounts")
        _result = self.run_step("Run Keyword And Return Status", "Confirm Specific Section Is Displayed On Search Result Page", "Accounts")
        self.set_var("accountsVisible", _result)
        self._log_step("Run Keyword If    not ${accountsVisible}    Reload Page")
        self.run_step("Run Keyword If", "not ${accountsVisible}", "Reload Page")
        self._log_step("Click Link In Specific Section On Search Result Page     Accounts    ${accountName}")
        self.run_step("Click Link In Specific Section On Search Result Page", "Accounts", "${accountName}")
        self._log_step("${isAccountPage}   Run Keyword And Return Status    Verify Details Page By Name Loaded    Account")
        _result = self.run_step("Run Keyword And Return Status", "Verify Details Page By Name Loaded", "Account")
        self.set_var("isAccountPage", _result)
        self._log_step("Run Keyword If    not ${isAccountPage}    Click Specific Link On Search Result Page    ${accountName}")
        self.run_step("Run Keyword If", "not ${isAccountPage}", "Click Specific Link On Search Result Page", "${accountName}")
        self._log_step("Wait Until Keyword Succeeds    4m    2s    Verify Details Page By Name Loaded    Account")
        self.run_step("Wait Until Keyword Succeeds", "4m", "2s", "Verify Details Page By Name Loaded", "Account")
        return None

    def navigate_to_opportunity_details_page(self, opportunityname= None):
        '''Navigate To Opportunity Details Page - MIGRATED\nNavigate to specific Opportunity details page.\n*Arguments:*\n- ${opportunityName} - Opportunity details page.'''
        self._log_keyword_start("Navigate To Opportunity Details Page")
        self.set_var("opportunityname", opportunityname)
        self._log_step("Search Text In Search Bar In Header     ${opportunityName}")
        self.run_step("Search Text In Search Bar In Header", "${opportunityName}")
        self._log_step("${accountsVisible}   Run Keyword And Return Status    Confirm Specific Section Is Displayed On Search Result Page    Opportunities")
        _result = self.run_step("Run Keyword And Return Status", "Confirm Specific Section Is Displayed On Search Result Page", "Opportunities")
        self.set_var("accountsVisible", _result)
        self._log_step("Run Keyword If    not ${accountsVisible}    Reload Page")
        self.run_step("Run Keyword If", "not ${accountsVisible}", "Reload Page")
        self._log_step("Click Link In Specific Section On Search Result Page     Opportunities    ${opportunityName}")
        self.run_step("Click Link In Specific Section On Search Result Page", "Opportunities", "${opportunityName}")
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("Sleep   3s")
        self.run_step("Sleep", "3s")
        self._log_step("${isLoaded}    Is Network Issue Displayed On Details Page")
        _result = self.run_step("Is Network Issue Displayed On Details Page")
        self.set_var("isLoaded", _result)
        self._log_step("Run Keyword If    ${isLoaded}    Run Keywords    Reload Page    AND Scroll Through Page")
        self.run_step("Run Keyword If", "${isLoaded}", "Run Keywords", "Reload Page", "AND Scroll Through Page")
        self._log_step("Wait Until Keyword Succeeds    10m    2s    Verify Details Page By Name Loaded    Opportunity")
        self.run_step("Wait Until Keyword Succeeds", "10m", "2s", "Verify Details Page By Name Loaded", "Opportunity")
        return None

    def navigate_to_specific_details_page_by_name(self, section= None, name= None):
        '''Navigate To Specific Details Page By Name - MIGRATED\nNavigate to specific details page.\n*Arguments:*\n- ${section} - The section name in search result page.\n- ${name} - Details page name.'''
        self._log_keyword_start("Navigate To Specific Details Page By Name")
        self.set_var("section", section)
        self.set_var("name", name)
        self._log_step("Search Text In Search Bar In Header     ${name}")
        self.run_step("Search Text In Search Bar In Header", "${name}")
        self._log_step("Sleep   10s    #wait for page loading finished")
        self.run_step("Sleep", "10s", "#wait for page loading finished")
        self._log_step("Click Link In Specific Section On Search Result Page     ${section}    ${name}")
        self.run_step("Click Link In Specific Section On Search Result Page", "${section}", "${name}")
        self._log_step("&{Section_DetailsPage}    Create Dictionary    Accounts=Account    Opportunities=Opportunity    Quotes=Quote")
        _result = self.run_step("Create Dictionary", "Accounts=Account", "Opportunities=Opportunity", "Quotes=Quote")
        self.set_var("Section_DetailsPage", _result)
        self._log_step("${page}    Get From Dictionary    ${Section_DetailsPage}    ${section}")
        _result = self.run_step("Get From Dictionary", "${Section_DetailsPage}", "${section}")
        self.set_var("page", _result)
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Verify Details Page By Name Loaded    ${page}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Verify Details Page By Name Loaded", "${page}")
        return None

    def navigate_to_invoice_scheduler_recently_viewed_page(self):
        '''Navigate To Invoice Scheduler Recently Viewed Page - MIGRATED\nNavigate to specific Invoice Scheduler Recently Viewed page.'''
        self._log_keyword_start("Navigate To Invoice Scheduler Recently Viewed Page")
        self._log_step("Click App Launcher Icon In Header")
        self.run_step("Click App Launcher Icon In Header")
        self._log_step("Confirm Search Apps Box Displayed In Header")
        self.run_step("Confirm Search Apps Box Displayed In Header")
        self._log_step("Confirm Search Apps View All Button Displayed In Header")
        self.run_step("Confirm Search Apps View All Button Displayed In Header")
        self._log_step("Confirm Search Apps List Displayed In Header")
        self.run_step("Confirm Search Apps List Displayed In Header")
        self._log_step("Search Text In Search Apps Box In Header    Invoice Schedulers")
        self.run_step("Search Text In Search Apps Box In Header", "Invoice Schedulers")
        self._log_step("Click Designated Search Item In Search Apps List In Header    Invoice Schedulers")
        self.run_step("Click Designated Search Item In Search Apps List In Header", "Invoice Schedulers")
        self._log_step("Verify Recently Viewed Section By Name Loaded    Invoice Schedulers")
        self.run_step("Verify Recently Viewed Section By Name Loaded", "Invoice Schedulers")
        return None

    def navigate_to_quote_details_page_by_quick_link(self, quote= ""):
        '''Navigate To Quote Details Page By Quick Link - MIGRATED\nClick the Quote link in Related List Quick Links section and navigate to Quote details page.\n*Arguments:*\n- ${quote} - String of quote id.'''
        self._log_keyword_start("Navigate To Quote Details Page By Quick Link")
        self.set_var("quote", quote)
        self._log_step("Click Quick Link By Name In Details Page    Quotes")
        self.run_step("Click Quick Link By Name In Details Page", "Quotes")
        self._log_step("${quotesList}   Get Name Value List In Recently Viewed")
        _result = self.run_step("Get Name Value List In Recently Viewed")
        self.set_var("quotesList", _result)
        self._log_step("Should Not Be Empty    ${quotesList}    The quote number link is not displayed.")
        self.run_step("Should Not Be Empty", "${quotesList}", "The quote number link is not displayed.")
        self._log_step("${quotesList}    Fetch From Left    ${quotesList}[0]    ${SPACE}Preview")
        _result = self.run_step("Fetch From Left", "${quotesList}[0]", "${SPACE}Preview")
        self.set_var("quotesList", _result)
        self._log_step("${quotesList}    Fetch From Right    ${quotesList}    ${SPACE}")
        _result = self.run_step("Fetch From Right", "${quotesList}", "${SPACE}")
        self.set_var("quotesList", _result)
        self._log_step("${quoteNumber}    Set Variable If    '${quote}' == '${EMPTY}'    ${quotesList}    ${quote}")
        _result = self.run_step("Set Variable If", "'${quote}' == '${EMPTY}'", "${quotesList}", "${quote}")
        self.set_var("quoteNumber", _result)
        self._log_step("Set Test Variable    ${QUOTE}    ${quoteNumber}")
        self.run_step("Set Test Variable", "${QUOTE}", "${quoteNumber}")
        self._log_step("Click Name Column By Text In Recently Viewed   ${quoteNumber}")
        self.run_step("Click Name Column By Text In Recently Viewed", "${quoteNumber}")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Verify Details Page By Name Loaded    Quote")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Verify Details Page By Name Loaded", "Quote")
        return None

    def navigate_to_opportunity_details_page_by_quick_link(self, opportunity= None, specialvalue= ""):
        '''Navigate To Opportunity Details Page By Quick Link - MIGRATED\nNavigate to opportunity details page by quick link.\n*Arguments:*\n- ${opportunity} - String of opportunity id.\n- ${specialValue} - Another column of data values makes it more concrete.'''
        self._log_keyword_start("Navigate To Opportunity Details Page By Quick Link")
        self.set_var("opportunity", opportunity)
        self.set_var("specialvalue", specialvalue)
        self._log_step("Click Quick Link By Name In Details Page    Opportunities")
        self.run_step("Click Quick Link By Name In Details Page", "Opportunities")
        self._log_step("${opportunityList}   Get Name Value List In Recently Viewed")
        _result = self.run_step("Get Name Value List In Recently Viewed")
        self.set_var("opportunityList", _result)
        self._log_step("Should Not Be Empty    ${opportunityList}    The opportunity link is not displayed.")
        self.run_step("Should Not Be Empty", "${opportunityList}", "The opportunity link is not displayed.")
        self._log_step("${opportunityNumber}    Set Variable If    '${opportunity}' == '${EMPTY}'    ${opportunityList}[0]    ${opportunity}")
        _result = self.run_step("Set Variable If", "'${opportunity}' == '${EMPTY}'", "${opportunityList}[0]", "${opportunity}")
        self.set_var("opportunityNumber", _result)
        self._log_step("Run Keyword If    '${specialValue}'=='${EMPTY}'    Click Name Column By Text In Recently Viewed    ${opportunityNumber}    ELSE Click Name Column By Name With Special Value In Recently Viewed ${specialValue} ${opportunityNumber}")
        self.run_step("Run Keyword If", "'${specialValue}'=='${EMPTY}'", "Click Name Column By Text In Recently Viewed", "${opportunityNumber}", "ELSE Click Name Column By Name With Special Value In Recently Viewed ${specialValue} ${opportunityNumber}")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Verify Details Page By Name Loaded    Opportunity")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Verify Details Page By Name Loaded", "Opportunity")
        return None

    def navigate_to_convert_lead_popup_windows(self):
        '''Navigate To Convert Lead Popup Windows - MIGRATED\nClicks on Convert Lead button and navigate to convert lead popup windows.'''
        self._log_keyword_start("Navigate To Convert Lead Popup Windows")
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Verify Details Page By Name Loaded    Lead")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Verify Details Page By Name Loaded", "Lead")
        self._log_step("Click Specific Button By Name At Right Top Of Details Page    Convert")
        self.run_step("Click Specific Button By Name At Right Top Of Details Page", "Convert")
        self._log_step("Confirm Popup By Name Is Displayed In Details Page    Convert Lead")
        self.run_step("Confirm Popup By Name Is Displayed In Details Page", "Convert Lead")
        self._log_step("${isChecked}    Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Details Page")
        _result = self.run_step("Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Details Page")
        self.set_var("isChecked", _result)
        self._log_step("Run Keyword If    ${isChecked}    Click Checkbox Of Dont Create An Opportunity Upon Conversion In Details Page")
        self.run_step("Run Keyword If", "${isChecked}", "Click Checkbox Of Dont Create An Opportunity Upon Conversion In Details Page")
        self._log_step("Click Button By Name In New Modal    Convert")
        self.run_step("Click Button By Name In New Modal", "Convert")
        self._log_step("Confirm Popup By Name Is Displayed In Details Page    Your lead has been converted")
        self.run_step("Confirm Popup By Name Is Displayed In Details Page", "Your lead has been converted")
        return None
