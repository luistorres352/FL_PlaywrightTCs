from library.robot_resource_base import RobotResourceBase


class Main(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "poms/pom_base_page.robot",
        "setups.robot",
        "navigation.robot",
        "goto.robot",
        "poms/pom_loginPage.robot",
        "poms/pom_homePage.robot",
        "poms/pom_loginVerificationPage.robot",
        "components/navLinks.robot",
        "poms/pom_setupPage.robot",
        "poms/pom_setupUsersPage.robot",
        "components/navTabsMenu.robot",
        "poms/pom_leadsPage.robot",
        "poms/pom_newLeadPage.robot",
        "poms/pom_leadDetailsPage.robot",
        "poms/pom_convertLeadPage.robot",
        "poms/pom_accountDetailPage.robot",
        "poms/pom_opportunitiesDetailPage.robot",
        "poms/pom_opportunitiesEditProductsPage.robot",
        "poms/pom_opportunitiesEditDetailsPage.robot",
        "poms/pom_ordersDetailPage.robot",
        "poms/pom_invoiceDetailPage.robot",
        "poms/updateBrandsMarketExpertisePopup.robot",
        "poms/pom_jsonHistoryPage.robot",
        "poms/pom_emailToCaseSettingsPage.robot",
        "poms/pom_casesHomePage.robot",
        "poms/pom_caseDetailPage.robot",
        "poms/pom_onboardingInformationPage.robot",
        "poms/pom_paymentDetailPage.robot",
        "poms/pom_ownershipEdit.robot",
        "poms/page_ordersHome.robot",
        "components/hoverLinks.robot",
        "poms/pom_updateOrderStatusPage.robot",
        "poms/page_orderRatePlanCharges.robot",
        "poms/page_orderInformation.robot",
        "poms/page_upDown.robot",
        "poms/page_baseOrderDetail.robot",
        "poms/page_paymentAllocationDetail.robot",
        "poms/page_newEvent.robot",
        "poms/page_leadContact.robot",
        "poms/page_accountEdit.robot",
        "poms/page_contactEdit.robot",
        "poms/page_newQuote.robot",
        "poms/page_selectNewProducts.robot",
        "poms/pom_opportunityPage.robot",
        "poms/page_quoteDetail.robot",
        "poms/page_contractAgreement.robot",
        "poms/page_storeCheckout.robot",
        "poms/page_dfQuote.robot",
        "poms/page_searchResults.robot",
        "poms/page_allTabs.robot",
        "poms/page_selectCaseRecordType.robot",
        "poms/page_newCase.robot",
        "poms/page_lookup.robot",
        "poms_lightningView/page_sendDocusignDocument.robot",
        "poms_lightningView/page_generateDocument.robot",
        "poms_lightningView/page_home.robot",
        "components/component_header.robot",
        "poms_lightningView/page_setupHome.robot",
        "poms_lightningView/page_users.robot",
        "poms_lightningView/page_opportunityDetail.robot",
        "components/component_recentlyViewed.robot",
        "libraries.robot",
        "libraries_webMD.robot",
        "libraries_legal.robot",
        "libraries_findLaw.robot",
        "teardown.robot",
        "components/component_newModal.robot",
        "components/component_createLeadModal.robot",
        "components/component_details.robot",
        "components/component_relatedView.robot",
        "components/component_eventNotification.robot",
        "components/component_convertLeadPage.robot",
        "components/component_360QuoteBuilderPage.robot",
        "components/component_QLEPage.robot",
        "poms_lightningView/page_invoiceScheduler.robot",
        "poms_lightningView/page_newPaymentMethodCreditCard.robot",
        "poms_lightningView/page_editQuote.robot",
        "poms_lightningView/page_productSelection.robot",
        "poms_lightningView/page_paymentCenter.robot",
        "poms_lightningView/page_quoteLines.robot",
        "poms_lightningView/page_quoteDetail.robot",
        "poms_lightningView/page_addAttributes.robot",
        "poms_lightningView/page_reviewDocusignDocument.robot",
        "poms_lightningView/page_sendAnEmail.robot",
        "poms_lightningView/page_emailAddressLookup.robot",
        "poms_lightningView/page_cases.robot",
        "poms_lightningView/page_orderTask.robot",
        "poms_lightningView/page_searchResult.robot",
        "poms_lightningView/page_existingContracts.robot",
        "poms_lightningView/page_documentPreview.robot",
        "poms_lightningView/page_validateShippingAddress.robot",
        "poms_lightningView/page_developerConsole.robot",
        "poms_lightningView/page_paymentAllocation.robot",
        "poms/page_addressValidation.robot",
        "components/component_searchAssistant.robot",
        "poms_lightningView/page_accountHierarchy.robot",
        "poms_lightningView/page_accountContactList.robot",
        "poms_lightningView/page_contractDetails.robot",
        "poms_lightningView/page_debitNote.robot",
        "poms_lightningView/page_createNewSourceSystem.robot",
        "poms_lightningView/page_proposal.robot",
        "poms_lightningView/page_generateProposal.robot",
    ]
    DEPENDENT_LIBRARIES = [
        "SquashGlados",
        "../python_library/gmailapi.py",
        "../python_library/excelDataExtract.py",
        "../python_library/verify_tags.py",
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self._variables["PAYMENT_INFORMATION"] = "firstName=Dante  lastName=Smith     debitCard=5424000000000015   expirationMonth=2   expirationYear=2026  cvv=1234    address=455 Cherry Hill Drive    city=Los Angeles    country=United States   state=CA - California    postalCode=95616"
        self.__loc_loading = "xpath=//*[contains(@class,'indicatorContainer') and .//span[contains(.,'Loading')]] | //div[@id='progress-indicator']"
        self._variables["loc_loading"] = self.__loc_loading
        self._variables["STATUS_DATAMIGRATION"] = "Pass"
        self._variables["Execution ID"] = "${EMPTY}"

    def basic_selenium_test_teardown(self):
        '''Basic Selenium Test Teardown - MIGRATED\n- Logs last location\n- Captures screenshot if test failed\n- Updates TestRail result for the test case\n- Closes all browser windows'''
        self._log_keyword_start("Basic Selenium Test Teardown")
        self._log_step("${browserIsOpen} =    Is A Browser Open")
        _result = self.run_step("Is A Browser Open")
        self.set_var("browserIsOpen", _result)
        self._log_step("Run Keyword If    ${browserIsOpen}    Log Location")
        self.run_step("Run Keyword If", "${browserIsOpen}", "Log Location")
        self._log_step("Run Keyword If    ${browserIsOpen}    Log Source")
        self.run_step("Run Keyword If", "${browserIsOpen}", "Log Source")
        self._log_step("${randomString} =    Generate Random String    3")
        _result = self.run_step("Generate Random String", "3")
        self.set_var("randomString", _result)
        self._log_step("Run Keyword If    \"${TEST STATUS}\" == \"FAIL\" and ${browserIsOpen}    capture_page_screenshot_and_add_to_squash_image_attachments")
        self.run_step("Run Keyword If", "\"${TEST STATUS}\" == \"FAIL\" and ${browserIsOpen}", "capture_page_screenshot_and_add_to_squash_image_attachments")
        self._log_step("IF    ${Execution ID}")
        self.run_step("IF", "${Execution ID}")
        self._log_step("update execution    ${Execution ID}")
        self.run_step("update execution", "${Execution ID}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("[Teardown]    Run Keyword And Ignore Error    Close All Browsers")
        self.run_step("[Teardown]", "Run Keyword And Ignore Error", "Close All Browsers")
        return None

    def test_case_failed_teardown(self):
        '''Test Case Failed Teardown - MIGRATED'''
        self._log_keyword_start("Test Case Failed Teardown")
        self._log_step("Set To Dictionary    ${INFORMATION_DICT}    Failed Test=Failed")
        self.run_step("Set To Dictionary", "${INFORMATION_DICT}", "Failed Test=Failed")
        self._log_step("store account    ${INFORMATION_DICT}    Failed Test")
        self.run_step("store account", "${INFORMATION_DICT}", "Failed Test")
        return None

    def select_new_window(self):
        '''Select New Window - MIGRATED\nSelects the newest window\n*Returns:*\n- ${windowsName} - Name of the window'''
        self._log_keyword_start("Select New Window")
        self._log_step("List windows from Playwright browser context")
        pages = list(self.page.context.pages)
        window_names = [p.url for p in pages]
        self.set_var("windowsName", window_names)
        self.set_var("length", len(window_names))
        self.set_var("lastIndex", len(window_names) - 1)
        if pages:
            newest_page = pages[-1]
            newest_page.bring_to_front()
            self.page = newest_page
        return window_names

    def convert_a_lead(self, bundle= "", brand= ""):
        '''Convert A Lead - MIGRATED\nSteps in case "convertALead" added this keyword to use in setup'''
        self._log_keyword_start("Convert A Lead")
        self.set_var("bundle", bundle)
        self.set_var("brand", brand)
        self._log_step("# Step 1")
        self._log_step("Click Leads Tab In Nav Tabs Menu")
        self.run_step("Click Leads Tab In Nav Tabs Menu")
        self._log_step("Verify Leads Page Loaded")
        self.run_step("Verify Leads Page Loaded")
        self._log_step("Click On New Lead Button")
        self.run_step("Click On New Lead Button")
        self._log_step("Verify New Lead Page Loaded")
        self.run_step("Verify New Lead Page Loaded")
        self._log_step("&{INFORMATION_DICT}=    generate input dictionary    ${bundle}    ${brand}")
        _result = self.run_step("generate input dictionary", "${bundle}", "${brand}")
        self.set_var("INFORMATION_DICT", _result)
        self._log_step("Set Test Variable    &{INFORMATION_DICT}")
        self.run_step("Set Test Variable", "&{INFORMATION_DICT}")
        self._log_step("Fill Out And Submit New Lead Form    &{INFORMATION_DICT}")
        self.run_step("Fill Out And Submit New Lead Form", "&{INFORMATION_DICT}")
        self._log_step("${leadDetailsPageVisible} =    run keyword and return status    Verify Lead Details Page Loaded    # Checks to see that lead saved and now in Lead Details page.")
        _result = self.run_step("run keyword and return status", "Verify Lead Details Page Loaded", "# Checks to see that lead saved and now in Lead Details page.")
        self.set_var("leadDetailsPageVisible", _result)
        self._log_step("Run Keyword If    not ${leadDetailsPageVisible}    Run Keyword And Ignore Error    Click New Lead Save Button    # Need to click again to get campaign to work")
        self.run_step("Run Keyword If", "not ${leadDetailsPageVisible}", "Run Keyword And Ignore Error", "Click New Lead Save Button", "# Need to click again to get campaign to work")
        self._log_step("Verify Lead Details Page Loaded")
        self.run_step("Verify Lead Details Page Loaded")
        self._log_step("# Step 2")
        self._log_step("Click Brands Market Expertise Button In Lead Details Page")
        self.run_step("Click Brands Market Expertise Button In Lead Details Page")
        self._log_step("Verify Brands Market Expertise Popup Loaded")
        self.run_step("Verify Brands Market Expertise Popup Loaded")
        self._log_step("Select Brand Market Enterprise    &{INFORMATION_DICT}")
        self.run_step("Select Brand Market Enterprise", "&{INFORMATION_DICT}")
        self._log_step("Click Brands Mark Exp Save Btn")
        self.run_step("Click Brands Mark Exp Save Btn")
        self._log_step("Verify Lead Details Page Loaded")
        self.run_step("Verify Lead Details Page Loaded")
        self._log_step("# Step 3")
        self._log_step("Click Convert Btn In Lead Details")
        self.run_step("Click Convert Btn In Lead Details")
        self._log_step("Verify Convert Lead Page Loaded")
        self.run_step("Verify Convert Lead Page Loaded")
        self._log_step("Input Subject Text    ${INFORMATION_DICT['Company']}")
        self.run_step("Input Subject Text", "${INFORMATION_DICT['Company']}")
        self._log_step("Click Todays Date Btn")
        self.run_step("Click Todays Date Btn")
        self._log_step("Click Convert Btn In Convert Lead")
        self.run_step("Click Convert Btn In Convert Lead")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        self._log_step("Sleep    10s")
        self.run_step("Sleep", "10s")
        self._log_step("# Store Converted Lead")
        self._log_step("${account_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("account_url", _result)
        self._log_step("Click Account Detail Opportunity Name Link    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Account Detail Opportunity Name Link", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("${oppor_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("oppor_url", _result)
        self._log_step("Set To Dictionary    ${INFORMATION_DICT}    Account URL=${account_url}    Opportunity URL=${oppor_url}")
        self.run_step("Set To Dictionary", "${INFORMATION_DICT}", "Account URL=${account_url}", "Opportunity URL=${oppor_url}")
        self._log_step("Set Test Variable    ${INFORMATION_DICT}")
        self.run_step("Set Test Variable", "${INFORMATION_DICT}")
        return None

    def close_won_opportunity(self):
        '''Close Won Opportunity - MIGRATED\nSteps in case "closeWonOpportunity" added this keyword to use in setup'''
        self._log_keyword_start("Close Won Opportunity")
        self._log_step("Log In As Specific User    Z_Test    Finance")
        self.run_step("Log In As Specific User", "Z_Test", "Finance")
        self._log_step("# Step 1")
        self._log_step("Go To    ${INFORMATION_DICT['Opportunity URL']}")
        self.run_step("Go To", "${INFORMATION_DICT['Opportunity URL']}")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("# Step 2")
        self._log_step("Click Add Products Btn On Opportunities Detail Page")
        self.run_step("Click Add Products Btn On Opportunities Detail Page")
        self._log_step("Wait Until Keyword Succeeds    30s    1s    Verify Opportunity Edit Product Page Loaded")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Verify Opportunity Edit Product Page Loaded")
        self._log_step("Add Product In Edit Products Page    ${INFORMATION_DICT['Search Product Bundles']}")
        self.run_step("Add Product In Edit Products Page", "${INFORMATION_DICT['Search Product Bundles']}")
        self._log_step("# Step 3")
        self._log_step("Add Discount In Edit Products Page")
        self.run_step("Add Discount In Edit Products Page")
        self._log_step("Wait Until Keyword Succeeds    60s    2s    Verify Opportunity Detail Page Loaded")
        self.run_step("Wait Until Keyword Succeeds", "60s", "2s", "Verify Opportunity Detail Page Loaded")
        self._log_step("# Step 4")
        self._log_step("Click Opportunity Owner Change Link")
        self.run_step("Click Opportunity Owner Change Link")
        self._log_step("Verify Ownership Edit Page Loaded")
        self.run_step("Verify Ownership Edit Page Loaded")
        self._log_step("Enter Owner On Ownership Edit Page    Finance Z_Test")
        self.run_step("Enter Owner On Ownership Edit Page", "Finance Z_Test")
        self._log_step("Click Ownership Edit Save Button")
        self.run_step("Click Ownership Edit Save Button")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("# Step 5 - Partner already entered")
        self._log_step("# Step 6")
        self._log_step("Click Opportunity Edit Btn On Opportunities Detail Page")
        self.run_step("Click Opportunity Edit Btn On Opportunities Detail Page")
        self._log_step("Select Paper Contract Checkbox On Opportunities Edit Details Page")
        self.run_step("Select Paper Contract Checkbox On Opportunities Edit Details Page")
        self._log_step("# Step 7")
        self._log_step("Select Team Option On Oppoturnities Edit Details Page    1")
        self.run_step("Select Team Option On Oppoturnities Edit Details Page", "1")
        self._log_step("# Step 8")
        self._log_step("Select Stage Option On Opportunities Edit Details Page    Closed Won")
        self.run_step("Select Stage Option On Opportunities Edit Details Page", "Closed Won")
        self._log_step("Click Save Button On Opportunities Edit Details Page")
        self.run_step("Click Save Button On Opportunities Edit Details Page")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("# Step 9")
        self._log_step("Click Order Link On Opportunities Detail Page    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Order Link On Opportunities Detail Page", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Orders Detail Page Loaded")
        self.run_step("Verify Orders Detail Page Loaded")
        self._log_step("${order_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("order_url", _result)
        self._log_step("${priceType}=    Get Recurring Price Type On Orders Detail Page")
        _result = self.run_step("Get Recurring Price Type On Orders Detail Page")
        self.set_var("priceType", _result)
        self._log_step("# Step 10")
        self._log_step("Click Order Detail Invoice Number Link    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Order Detail Invoice Number Link", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Invoice Detail Page Loaded")
        self.run_step("Verify Invoice Detail Page Loaded")
        self._log_step("${invoice_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("invoice_url", _result)
        self._log_step("Verify Invoice Status    Posted")
        self.run_step("Verify Invoice Status", "Posted")
        self._log_step("# Step 11")
        self._log_step("Verify Payment Allocation Payment Type    Credit Memo")
        self.run_step("Verify Payment Allocation Payment Type", "Credit Memo")
        self._log_step("Verify Payment Allocation Credit Reason    Credit - Automatic First Recurring")
        self.run_step("Verify Payment Allocation Credit Reason", "Credit - Automatic First Recurring")
        self._log_step("Verify Payment Allocation Amount    ${priceType}")
        self.run_step("Verify Payment Allocation Amount", "${priceType}")
        self._log_step("# Store the close won opportunity")
        self._log_step("Set To Dictionary    ${INFORMATION_DICT}    Order URL=${order_url}    Invoice URL=${invoice_url}")
        self.run_step("Set To Dictionary", "${INFORMATION_DICT}", "Order URL=${order_url}", "Invoice URL=${invoice_url}")
        self._log_step("Set Test Variable    ${INFORMATION_DICT}")
        self.run_step("Set Test Variable", "${INFORMATION_DICT}")
        return None

    def pay_by_virtual_terminal(self):
        '''Pay By Virtual Terminal - MIGRATED\nSteps in case "payByVirtualTerminal" added this keyword to use in setup'''
        self._log_keyword_start("Pay By Virtual Terminal")
        self._log_step("Log In As Specific User    Z_Test    Finance")
        self.run_step("Log In As Specific User", "Z_Test", "Finance")
        self._log_step("# Step 1")
        self._log_step("Go To    ${INFORMATION_DICT[\"Order URL\"]}")
        self.run_step("Go To", "${INFORMATION_DICT[\"Order URL\"]}")
        self._log_step("Verify Orders Detail Page Loaded")
        self.run_step("Verify Orders Detail Page Loaded")
        self._log_step("# Step 2")
        self._log_step("Click Order Detail Invoice Number Link    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Order Detail Invoice Number Link", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Invoice Detail Page Loaded")
        self.run_step("Verify Invoice Detail Page Loaded")
        self._log_step("Click Invoice Detail Virtual Terminal Button")
        self.run_step("Click Invoice Detail Virtual Terminal Button")
        self._log_step("Verify Virtual Terminal Popup Loaded")
        self.run_step("Verify Virtual Terminal Popup Loaded")
        self._log_step("Click Credit Card Payment Button")
        self.run_step("Click Credit Card Payment Button")
        self._log_step("Fill Out And Submit Credit Info In Virtual Terminal    &{INFORMATION_DICT}")
        self.run_step("Fill Out And Submit Credit Info In Virtual Terminal", "&{INFORMATION_DICT}")
        self._log_step("# Step 3")
        self._log_step("capture page screenshot")
        self.run_step("capture page screenshot")
        self._log_step("Click Close And Refresh In Virtual Terminal")
        self.run_step("Click Close And Refresh In Virtual Terminal")
        self._log_step("Verify Payment Status    Paid")
        self.run_step("Verify Payment Status", "Paid")
        self._log_step("# Step 4")
        self._log_step("Verify Payment Allocation Credit Reason    Payment")
        self.run_step("Verify Payment Allocation Credit Reason", "Payment")
        self._log_step("Verify Payment Allocation Amount Matches Transaction Amount")
        self.run_step("Verify Payment Allocation Amount Matches Transaction Amount")
        self._log_step("# Store Payment URL to excel sheet")
        self._log_step("Click Payment Number Link    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Payment Number Link", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Payment Detail Page Loaded")
        self.run_step("Verify Payment Detail Page Loaded")
        self._log_step("${payment_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("payment_url", _result)
        self._log_step("Set To Dictionary    ${INFORMATION_DICT}    Payment URL=${payment_url}")
        self.run_step("Set To Dictionary", "${INFORMATION_DICT}", "Payment URL=${payment_url}")
        self._log_step("Set Test Variable    ${INFORMATION_DICT}")
        self.run_step("Set Test Variable", "${INFORMATION_DICT}")
        return None

    def log_in_as_specific_user(self, last= None, first= None):
        '''Log In As Specific User - MIGRATED\nLogs in as administrator and then log in as specific user'''
        self._log_keyword_start("Log In As Specific User")
        self.set_var("last", last)
        self.set_var("first", first)
        full_name = f"{str(first or '').strip()} {str(last or '').strip()}".strip()
        content = self.page.content()
        is_logged_in = "Logged in as" in content
        self.set_var("isLoggedIn", is_logged_in)

        current_user = ""
        if is_logged_in:
            self._log_step("Get Current Username In Nav Links")
            current_user = self.run_step("Get Current Username In Nav Links") or ""
        self.set_var("currentUser", current_user)

        if full_name and current_user == full_name:
            self._log_step("Target user is already logged in")
            return None

        self._log_step("Log Out")
        self.run_step("Log Out")

        on_login_page = self._get_locator("xpath=//input[@id='Login']").first.is_visible()
        self.set_var("onLoginPage", on_login_page)
        if on_login_page:
            self._log_step("Submit Login    smb")
            self.run_step("Submit Login", "smb")
            self._log_step("Verify Home Page Loaded")
            self.run_step("Verify Home Page Loaded")
            self._log_step("Click Setup Link In Nav Links")
            self.run_step("Click Setup Link In Nav Links")
            self._log_step("Click Manage Users Dropdown Arrow")
            self.run_step("Click Manage Users Dropdown Arrow")
            self._log_step("Click Manage Users Users Link")
            self.run_step("Click Manage Users Users Link")
            self._log_step("Verify Setup Users Page Loaded")
            self.run_step("Verify Setup Users Page Loaded")
            self._log_step("Select User View    Active")
            self.run_step("Select User View", "Active")

        self._log_step("Sort By Last Name Descending Order")
        self.run_step("Sort By Last Name Descending Order")
        self._log_step("Login User Role Profile By Name    ${last}    ${first}")
        self.run_step("Login User Role Profile By Name", str(last or ""), str(first or ""))
        self._log_step("Verify Home Page Loaded")
        self.run_step("Verify Home Page Loaded")
        return None

    def log_out(self):
        '''Log Out - MIGRATED\nLogs out of current user'''
        self._log_keyword_start("Log Out")
        self._log_step("Click Username In Nav Links")
        self.run_step("Click Username In Nav Links")
        self._log_step("Click Option In Username Dropdown In Nav Links    Logout")
        self.run_step("Click Option In Username Dropdown In Nav Links", "Logout")
        self._log_step("Verify Setup Users Page Loaded")
        self.run_step("Verify Setup Users Page Loaded")
        return None

    def create_a_new_lead_for_df(self):
        '''Create A New Lead For DF - MIGRATED\nCreates a new lead for demandforce salesforce'''
        self._log_keyword_start("Create A New Lead For DF")
        self._log_step("Click Leads Tab In Nav Tabs Menu")
        self.run_step("Click Leads Tab In Nav Tabs Menu")
        self._log_step("Verify Leads Page Loaded")
        self.run_step("Verify Leads Page Loaded")
        self._log_step("Click On New Lead Button")
        self.run_step("Click On New Lead Button")
        self._log_step("Verify New Lead Page Loaded")
        self.run_step("Verify New Lead Page Loaded")
        self._log_step("Select Record Type On New Lead Page    Standard")
        self.run_step("Select Record Type On New Lead Page", "Standard")
        self._log_step("Click Continue On New Lead Page")
        self.run_step("Click Continue On New Lead Page")
        self._log_step("&{DF_INFO_DICT}=    Generate Input Dictionary")
        _result = self.run_step("Generate Input Dictionary")
        self.set_var("DF_INFO_DICT", _result)
        self._log_step("Set Test Variable    &{DF_INFO_DICT}")
        self.run_step("Set Test Variable", "&{DF_INFO_DICT}")
        self._log_step("Fill Out And Submit New Lead Form For DF    &{DF_INFO_DICT}")
        self.run_step("Fill Out And Submit New Lead Form For DF", "&{DF_INFO_DICT}")
        self._log_step("${leadDetailsPageVisible} =    Run Keyword And Return Status    Verify Lead Details Page Loaded    # Checks to see that lead saved and now in Lead Details page.")
        _result = self.run_step("Run Keyword And Return Status", "Verify Lead Details Page Loaded", "# Checks to see that lead saved and now in Lead Details page.")
        self.set_var("leadDetailsPageVisible", _result)
        self._log_step("Run Keyword If    not ${leadDetailsPageVisible}    Run Keyword And Ignore Error    Click New Lead Save Button    # Need to click again to get campaign to work")
        self.run_step("Run Keyword If", "not ${leadDetailsPageVisible}", "Run Keyword And Ignore Error", "Click New Lead Save Button", "# Need to click again to get campaign to work")
        self._log_step("Verify Lead Details Page Loaded")
        self.run_step("Verify Lead Details Page Loaded")
        return None

    def create_new_demo_event_for_df(self):
        '''Create New Demo Event For DF - MIGRATED\nCreates a new demo event for demandforce salesforce'''
        self._log_keyword_start("Create New Demo Event For DF")
        self._log_step("Click Btn In Section On Lead Details Page    Open Activities    New Event")
        self.run_step("Click Btn In Section On Lead Details Page", "Open Activities", "New Event")
        self._log_step("Verify New Event Page Loaded")
        self.run_step("Verify New Event Page Loaded")
        self._log_step("Select Record Type On New Event Page    Pilot")
        self.run_step("Select Record Type On New Event Page", "Pilot")
        self._log_step("Click Continue Btn On New Event Page")
        self.run_step("Click Continue Btn On New Event Page")
        self._log_step("Select Option On New Event Page    Type    Demo")
        self.run_step("Select Option On New Event Page", "Type", "Demo")
        self._log_step("Select Option On New Event Page    Decision Maker    Yes")
        self.run_step("Select Option On New Event Page", "Decision Maker", "Yes")
        self._log_step("Click Save Btn On New Event Page")
        self.run_step("Click Save Btn On New Event Page")
        return None

    def convert_lead_for_df(self):
        '''Convert Lead For DF - MIGRATED\nConverts a new created lead for demandforce salesforce'''
        self._log_keyword_start("Convert Lead For DF")
        self._log_step("Click Btn In Section On Lead Details Page    Lead Detail    Convert")
        self.run_step("Click Btn In Section On Lead Details Page", "Lead Detail", "Convert")
        self._log_step("Verify Lead Contact Page Loaded")
        self.run_step("Verify Lead Contact Page Loaded")
        self._log_step("Select Option On Lead Contact Page    Is Decision Maker    YES")
        self.run_step("Select Option On Lead Contact Page", "Is Decision Maker", "YES")
        self._log_step("Select Option On Lead Contact Page    Demo is for    Lead_Contact")
        self.run_step("Select Option On Lead Contact Page", "Demo is for", "Lead_Contact")
        self._log_step("Click Btn On Lead Contact Page    Next")
        self.run_step("Click Btn On Lead Contact Page", "Next")
        self._log_step("Click Btn On Lead Contact Page    Finish")
        self.run_step("Click Btn On Lead Contact Page", "Finish")
        self._log_step("Verify Convert Lead Page Loaded")
        self.run_step("Verify Convert Lead Page Loaded")
        self._log_step("${name}    Get Account Name On Convert Lead Page")
        _result = self.run_step("Get Account Name On Convert Lead Page")
        self.set_var("name", _result)
        self._log_step("Should Be Equal    ${name}    Create New Account:${DF_INFO_DICT['Company']}    Opportunity name should be displayed")
        self.run_step("Should Be Equal", "${name}", "Create New Account:${DF_INFO_DICT['Company']}", "Opportunity name should be displayed")
        self._log_step("${isFilled}    Are Required Fields Prefilled On Convert Lead Page")
        _result = self.run_step("Are Required Fields Prefilled On Convert Lead Page")
        self.set_var("isFilled", _result)
        self._log_step("Should Be True    ${isFilled}    Required fields should be prefilled with default value, but wasn't")
        self.run_step("Should Be True", "${isFilled}", "Required fields should be prefilled with default value, but wasn't")
        self._log_step("Click Convert Btn In Convert Lead")
        self.run_step("Click Convert Btn In Convert Lead")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        return None

    def update_account_info_for_df(self):
        '''Update Account Info For DF - MIGRATED\nUpdates accont info for demandforce account, added this keyword to use it in setup'''
        self._log_keyword_start("Update Account Info For DF")
        self._log_step("Click Top Button On Account Detail Page    Edit")
        self.run_step("Click Top Button On Account Detail Page", "Edit")
        self._log_step("Verify Account Edit Page Loaded")
        self.run_step("Verify Account Edit Page Loaded")
        self._log_step("Fill Out Contact Info On Account Edit Page")
        self.run_step("Fill Out Contact Info On Account Edit Page")
        self._log_step("Fill Out Business Info On Account Edit Page")
        self.run_step("Fill Out Business Info On Account Edit Page")
        self._log_step("Enter Management System On Account Edit Page    ${DF_INFO_DICT[\"Management System\"]}")
        self.run_step("Enter Management System On Account Edit Page", "${DF_INFO_DICT[\"Management System\"]}")
        self._log_step("Click Save Btn On Account Edit Page")
        self.run_step("Click Save Btn On Account Edit Page")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        self._log_step("${accountURL}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("accountURL", _result)
        self._log_step("Set To Dictionary    ${DF_INFO_DICT}    Account URL=${accountURL}")
        self.run_step("Set To Dictionary", "${DF_INFO_DICT}", "Account URL=${accountURL}")
        self._log_step("Set Test Variable    ${DF_INFO_DICT}")
        self.run_step("Set Test Variable", "${DF_INFO_DICT}")
        return None

    def create_contact_for_df(self):
        '''Create Contact For DF - MIGRATED\nCreates a contact for demandforce salesforce, created this keyword to use it in setup'''
        self._log_keyword_start("Create Contact For DF")
        self._log_step("Click Contact Action Link On Account Detail Page    Edit")
        self.run_step("Click Contact Action Link On Account Detail Page", "Edit")
        self._log_step("Verify Contact Edit Page Loaded")
        self.run_step("Verify Contact Edit Page Loaded")
        self._log_step("Enter Email On Contact Edit Page    ${DF_INFO_DICT[\"Business Email\"]}")
        self.run_step("Enter Email On Contact Edit Page", "${DF_INFO_DICT[\"Business Email\"]}")
        self._log_step("Select Contact Role On Contact Edit Page    Primary Owner")
        self.run_step("Select Contact Role On Contact Edit Page", "Primary Owner")
        self._log_step("Enter Mailing Street On Contact Edit Page    A-0000")
        self.run_step("Enter Mailing Street On Contact Edit Page", "A-0000")
        self._log_step("Click Save Btn On Contact Edit Page")
        self.run_step("Click Save Btn On Contact Edit Page")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        return None

    def update_opportunity_info_for_df(self):
        '''Update Opportunity Info For DF - MIGRATED\nUpdate required fields in opportunity for demandforce salesforce, created this keyword to use it in setup'''
        self._log_keyword_start("Update Opportunity Info For DF")
        self._log_step("Click Action Link For Section On Account Detail Page    Opportunities    Edit")
        self.run_step("Click Action Link For Section On Account Detail Page", "Opportunities", "Edit")
        self._log_step("Verify Opportunity Edit Page Loaded")
        self.run_step("Verify Opportunity Edit Page Loaded")
        self._log_step("Select Stage Option On Opportunities Edit Details Page    Forecast")
        self.run_step("Select Stage Option On Opportunities Edit Details Page", "Forecast")
        self._log_step("Select Option On Opportunity Edit Page    Status    Contract Pending")
        self.run_step("Select Option On Opportunity Edit Page", "Status", "Contract Pending")
        self._log_step("Select Option On Opportunity Edit Page    Bill to    iMatrix")
        self.run_step("Select Option On Opportunity Edit Page", "Bill to", "iMatrix")
        self._log_step("${year}    ${month}    ${day}    Get Time    year, month, day    NOW + 7 days")
        _result = self.run_step("${month}", "${day}", "Get Time", "year, month, day", "NOW + 7 days")
        self.set_var("year", _result)
        self._log_step("Enter Text Into Specific Field On Opportunity Edit Page    Deploy/Contract Date    ${month}/${day}/${year}")
        self.run_step("Enter Text Into Specific Field On Opportunity Edit Page", "Deploy/Contract Date", "${month}/${day}/${year}")
        self._log_step("Set To Dictionary    ${DF_INFO_DICT}    Deploy Contract Date=${month}/${day}/${year}")
        self.run_step("Set To Dictionary", "${DF_INFO_DICT}", "Deploy Contract Date=${month}/${day}/${year}")
        self._log_step("Set Test Variable    ${DF_INFO_DICT}")
        self.run_step("Set Test Variable", "${DF_INFO_DICT}")
        self._log_step("Select Option On Opportunity Edit Page    Email Finder    Yes")
        self.run_step("Select Option On Opportunity Edit Page", "Email Finder", "Yes")
        self._log_step("Click Save Button On Opportunities Edit Details Page")
        self.run_step("Click Save Button On Opportunities Edit Details Page")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        return None

    def create_quote_with_imatrix_products_for_df(self):
        '''Create Quote With Imatrix Products For DF - MIGRATED\nCreates quote for demandforce account with iMatrix products'''
        self._log_keyword_start("Create Quote With Imatrix Products For DF")
        self._log_step("Click Opportunity Link On Account Detail Page")
        self.run_step("Click Opportunity Link On Account Detail Page")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("${opportunityURL}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("opportunityURL", _result)
        self._log_step("Set To Dictionary    ${DF_INFO_DICT}    Opportunity URL=${opportunityURL}")
        self.run_step("Set To Dictionary", "${DF_INFO_DICT}", "Opportunity URL=${opportunityURL}")
        self._log_step("Set Test Variable    ${DF_INFO_DICT}")
        self.run_step("Set Test Variable", "${DF_INFO_DICT}")
        self._log_step("Click Action Btn On Opportunity Detail Page    Quick Quote")
        self.run_step("Click Action Btn On Opportunity Detail Page", "Quick Quote")
        self._log_step("Verify New Quote Page Loaded")
        self.run_step("Verify New Quote Page Loaded")
        self._log_step("Select Option In Bill To Contact Dropdown On New Quote Page    0")
        self.run_step("Select Option In Bill To Contact Dropdown On New Quote Page", "0")
        self._log_step("Click Button On New Quote Page    Next")
        self.run_step("Click Button On New Quote Page", "Next")
        self._log_step("Click Button On New Quote Page    Finish")
        self.run_step("Click Button On New Quote Page", "Finish")
        self._log_step("Verify Select New Product Page Loaded")
        self.run_step("Verify Select New Product Page Loaded")
        self._log_step("Select Option On Select New Product Page    DF-IMX")
        self.run_step("Select Option On Select New Product Page", "DF-IMX")
        self._log_step("Select Option On Select New Product Page    Amplify")
        self.run_step("Select Option On Select New Product Page", "Amplify")
        self._log_step("Click Save On Select New Product Page")
        self.run_step("Click Save On Select New Product Page")
        self._log_step("Verify Quote Detail Page Loaded")
        self.run_step("Verify Quote Detail Page Loaded")
        self._log_step("${quoteNumber}    Get Detail Value On Quote Detail Page    Number")
        _result = self.run_step("Get Detail Value On Quote Detail Page", "Number")
        self.set_var("quoteNumber", _result)
        self._log_step("${recurringChargeName}    Get Quote Charge Name On Quote Detail Page    Recurring")
        _result = self.run_step("Get Quote Charge Name On Quote Detail Page", "Recurring")
        self.set_var("recurringChargeName", _result)
        self._log_step("${setupChargeName}    Get Quote Charge Name On Quote Detail Page    Setup")
        _result = self.run_step("Get Quote Charge Name On Quote Detail Page", "Setup")
        self.set_var("setupChargeName", _result)
        self._log_step("${quoteURL}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("quoteURL", _result)
        self._log_step("Set To Dictionary    ${DF_INFO_DICT}    Quote URL=${quoteURL}    Quote Number=${quoteNumber}    Recurring Charge Name=${recurringChargeName}    Setup Charge Name=${setupChargeName}")
        self.run_step("Set To Dictionary", "${DF_INFO_DICT}", "Quote URL=${quoteURL}", "Quote Number=${quoteNumber}", "Recurring Charge Name=${recurringChargeName}", "Setup Charge Name=${setupChargeName}")
        self._log_step("Set Test Variable    ${DF_INFO_DICT}")
        self.run_step("Set Test Variable", "${DF_INFO_DICT}")
        return None

    def log_in_as_admin_for_imatrix(self):
        '''Log In As Admin For iMatrix - MIGRATED\nIf logged in sales rep or finance, this keyword is used to log out and log in as admin user'''
        self._log_keyword_start("Log In As Admin For iMatrix")
        self._log_step("${isLoggedIn}    Run Keyword And Return Status    Page Should Contain    Logged in as")
        _result = self.run_step("Run Keyword And Return Status", "Page Should Contain", "Logged in as")
        self.set_var("isLoggedIn", _result)
        self._log_step("Run Keyword If    ${isLoggedIn}    Log Out    ELSE Return From Keyword")
        self.run_step("Run Keyword If", "${isLoggedIn}", "Log Out", "ELSE Return From Keyword")
        self._log_step("${onLoginPage}    Run Keyword And Return Status    Verify Login Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Verify Login Page Loaded")
        self.set_var("onLoginPage", _result)
        self._log_step("Run Keyword If    ${onLoginPage}    Submit Login    SMB")
        self.run_step("Run Keyword If", "${onLoginPage}", "Submit Login", "SMB")
        self._log_step("Run Keyword If    ${onLoginPage}    Verify Home Page Loaded")
        self.run_step("Run Keyword If", "${onLoginPage}", "Verify Home Page Loaded")
        return None

    def create_an_account(self):
        '''Create An Account - MIGRATED\nCreates a new account by the following steps:\n- Create a New Lead\n- Convert Lead'''
        self._log_keyword_start("Create An Account")
        self._log_step("Click Leads Tab In Nav Tabs Menu")
        self.run_step("Click Leads Tab In Nav Tabs Menu")
        self._log_step("Verify Leads Page Loaded")
        self.run_step("Verify Leads Page Loaded")
        self._log_step("Click On New Lead Button")
        self.run_step("Click On New Lead Button")
        self._log_step("Verify New Lead Page Loaded")
        self.run_step("Verify New Lead Page Loaded")
        self._log_step("&{INFORMATION_DICT}=    generate input dictionary")
        _result = self.run_step("generate input dictionary")
        self.set_var("INFORMATION_DICT", _result)
        self._log_step("Set Test Variable    &{INFORMATION_DICT}")
        self.run_step("Set Test Variable", "&{INFORMATION_DICT}")
        self._log_step("Fill Out And Submit New Lead Form    &{INFORMATION_DICT}")
        self.run_step("Fill Out And Submit New Lead Form", "&{INFORMATION_DICT}")
        self._log_step("${leadDetailsPageVisible} =    run keyword and return status    Verify Lead Details Page Loaded    # Checks to see that lead saved and now in Lead Details page.")
        _result = self.run_step("run keyword and return status", "Verify Lead Details Page Loaded", "# Checks to see that lead saved and now in Lead Details page.")
        self.set_var("leadDetailsPageVisible", _result)
        self._log_step("Run Keyword If    not ${leadDetailsPageVisible}    Click New Lead Save Button    # Need to click again to get campaign to work")
        self.run_step("Run Keyword If", "not ${leadDetailsPageVisible}", "Click New Lead Save Button", "# Need to click again to get campaign to work")
        self._log_step("Verify Lead Details Page Loaded")
        self.run_step("Verify Lead Details Page Loaded")
        self._log_step("Click Brands Market Expertise Button In Lead Details Page")
        self.run_step("Click Brands Market Expertise Button In Lead Details Page")
        self._log_step("Verify Brands Market Expertise Popup Loaded")
        self.run_step("Verify Brands Market Expertise Popup Loaded")
        self._log_step("Select Brand Market Enterprise    &{INFORMATION_DICT}")
        self.run_step("Select Brand Market Enterprise", "&{INFORMATION_DICT}")
        self._log_step("Click Brands Mark Exp Save Btn")
        self.run_step("Click Brands Mark Exp Save Btn")
        self._log_step("Verify Lead Details Page Loaded")
        self.run_step("Verify Lead Details Page Loaded")
        self._log_step("Click Convert Btn In Lead Details")
        self.run_step("Click Convert Btn In Lead Details")
        self._log_step("Verify Convert Lead Page Loaded")
        self.run_step("Verify Convert Lead Page Loaded")
        self._log_step("Input Subject Text    ${INFORMATION_DICT['Company']}")
        self.run_step("Input Subject Text", "${INFORMATION_DICT['Company']}")
        self._log_step("Click Todays Date Btn")
        self.run_step("Click Todays Date Btn")
        self._log_step("Click Convert Btn In Convert Lead")
        self.run_step("Click Convert Btn In Convert Lead")
        self._log_step("Verify Account Detail Page Loaded")
        self.run_step("Verify Account Detail Page Loaded")
        self._log_step("Sleep    10s")
        self.run_step("Sleep", "10s")
        self._log_step("${account_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("account_url", _result)
        self._log_step("Click Account Detail Opportunity Name Link    ${INFORMATION_DICT['Company']}")
        self.run_step("Click Account Detail Opportunity Name Link", "${INFORMATION_DICT['Company']}")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("${oppor_url}=    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("oppor_url", _result)
        self._log_step("Set To Dictionary    ${INFORMATION_DICT}    Account URL=${account_url}    Opportunity URL=${oppor_url}")
        self.run_step("Set To Dictionary", "${INFORMATION_DICT}", "Account URL=${account_url}", "Opportunity URL=${oppor_url}")
        self._log_step("store account    ${INFORMATION_DICT}")
        self.run_step("store account", "${INFORMATION_DICT}")
        return None

    def select_item_by_lookup_icon(self, txt_label= None, txt_searchkeyword= None):
        '''Select Item By Lookup Icon - MIGRATED\nSelects the specific item by clicking lookup icon.\n*Argument(s):*\n- ${txt_label} - Label of a text box where you want to click the lookup icon\n- ${txt_searchKeyword} - The keyword you'll enter to search the desired item'''
        self._log_keyword_start("Select Item By Lookup Icon")
        self.set_var("txt_label", txt_label)
        self.set_var("txt_searchkeyword", txt_searchkeyword)
        self._log_step("Switch Window    Case Edit: New Case ~ Salesforce - Unlimited Edition    # Selects the main window, in case the new popup window was selected automatically.")
        self.run_step("Switch Window", "Case Edit: New Case ~ Salesforce - Unlimited Edition", "# Selects the main window, in case the new popup window was selected automatically.")
        self._log_step("Verify New Case Page Loaded")
        self.run_step("Verify New Case Page Loaded")
        self._log_step("Click Lookup Link On New Case Page    ${txt_label}")
        self.run_step("Click Lookup Link On New Case Page", "${txt_label}")
        self._log_step("Switch Window    new")
        self.run_step("Switch Window", "new")
        self._log_step("maximize browser window")
        self.run_step("maximize browser window")
        self._log_step("Verify Lookup Page Loaded")
        self.run_step("Verify Lookup Page Loaded")
        self._log_step("Input Keyword On Lookup Page    ${txt_searchKeyword}")
        self.run_step("Input Keyword On Lookup Page", "${txt_searchKeyword}")
        self._log_step("Click Go Button On Lookup Page")
        self.run_step("Click Go Button On Lookup Page")
        self._log_step("Click Search Result Link On Lookup Page")
        self.run_step("Click Search Result Link On Lookup Page")
        self._log_step("Switch Window")
        self.run_step("Switch Window")
        self._log_step("Verify New Case Page Loaded")
        self.run_step("Verify New Case Page Loaded")
        self._log_step("${isVisible}    Is Specific Value Displayed In Text Box On New Case Page    ${txt_label}    ${txt_searchKeyword}")
        _result = self.run_step("Is Specific Value Displayed In Text Box On New Case Page", "${txt_label}", "${txt_searchKeyword}")
        self.set_var("isVisible", _result)
        self._log_step("Should Be True    ${isVisible}    '${txt_searchKeyword}' wasn't entered automatically on New Case page.")
        self.run_step("Should Be True", "${isVisible}", "'${txt_searchKeyword}' wasn't entered automatically on New Case page.")
        return None

    def generate_random_number(self, lowerbound= None, upperbound= None):
        '''Generate Random Number - MIGRATED\nGenerates a random number between ${lowerBound} and ${upperBound} (inclusive).'''
        self._log_keyword_start("Generate Random Number")
        self.set_var("lowerbound", lowerbound)
        self.set_var("upperbound", upperbound)
        self._log_step("${num}=    Evaluate    random.randint(${lowerBound},${upperBound})    modules=random")
        _result = self.run_step("Evaluate", "random.randint(${lowerBound},${upperBound})", "modules=random")
        self.set_var("num", _result)
        self._log_step("Return From Keyword    ${num}")
        self.run_step("Return From Keyword", "${num}")
        return None

    def click_element_using_javascript(self, locator= None):
        '''Click Element Using Javascript - MIGRATED\nClicks the matching locator using Javascript\n*Note:*\nThis keyword only works for css, id, or xpath locators\n*Argument(s):*\n- ${locator} - String of the locator'''
        self._log_keyword_start("Click Element Using Javascript")
        self.set_var("locator", locator)
        self._log_step("${prefix}    ${match}=    Split String    ${locator}    =    1")
        _result = self.run_step("${match}=", "Split String", "${locator}", "=", "1")
        self.set_var("prefix", _result)
        self._log_step("Run Keyword If    \"${prefix}\" == \"xpath\"    Execute Javascript    document.evaluate(\"${match}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click()    ELSE IF \"${prefix}\" == \"id\" Execute Javascript document.getElementById(\"${match}\").click()    ELSE IF \"${prefix}\" == \"css\" Execute Javascript return document.querySelector(\"${match}\").click()    ELSE Fail The locator given must have the 'css', 'id', or 'xpath' prefix")
        self.run_step("Run Keyword If", "\"${prefix}\" == \"xpath\"", "Execute Javascript", "document.evaluate(\"${match}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click()", "ELSE IF \"${prefix}\" == \"id\" Execute Javascript document.getElementById(\"${match}\").click()", "ELSE IF \"${prefix}\" == \"css\" Execute Javascript return document.querySelector(\"${match}\").click()", "ELSE Fail The locator given must have the 'css', 'id', or 'xpath' prefix")
        return None

    def scroll_to_element(self, locator= None, top= "true"):
        '''Scroll To Element - MIGRATED\nScrolls the browser viewport to the given matching element\n*Note:*\nThis keyword only works for css, id, or xpath locators\n*Argument(s):*\n- ${locator} - String of the matching locator\n- ${top} - (Optional) 'true' or 'false if the element will be at the top or bottom of the page'''
        self._log_keyword_start("Scroll To Element")
        self.set_var("locator", locator)
        self.set_var("top", top)
        self._log_step("Wait Until Keyword Succeeds    2min    2s    Page Should Contain Element    ${locator}")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Page Should Contain Element", "${locator}")
        self._log_step("${prefix}    ${match}=    Split String    ${locator}    =    1")
        _result = self.run_step("${match}=", "Split String", "${locator}", "=", "1")
        self.set_var("prefix", _result)
        self._log_step("Run Keyword If    \"${prefix}\" == \"xpath\"    Execute Javascript    document.evaluate(\"${match}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.scrollIntoView(${top})    ELSE IF \"${prefix}\" == \"id\" Execute Javascript document.getElementById(\"${match}\").scrollIntoView(${top})    ELSE IF \"${prefix}\" == \"css\" Execute Javascript document.querySelector(\"${match}\").scrollIntoView(${top})    ELSE Fail The locator given must have the 'css', 'id', or 'xpath' prefix")
        self.run_step("Run Keyword If", "\"${prefix}\" == \"xpath\"", "Execute Javascript", "document.evaluate(\"${match}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.scrollIntoView(${top})", "ELSE IF \"${prefix}\" == \"id\" Execute Javascript document.getElementById(\"${match}\").scrollIntoView(${top})", "ELSE IF \"${prefix}\" == \"css\" Execute Javascript document.querySelector(\"${match}\").scrollIntoView(${top})", "ELSE Fail The locator given must have the 'css', 'id', or 'xpath' prefix")
        self._log_step("Execute Javascript    window.scrollBy(0,-100);")
        self.run_step("Execute Javascript", "window.scrollBy(0,-100);")
        self._log_step("###     ----- TODO -----     change to:    capture_page_screenshot_and_add_to_squash_image_attachments")
        return None

    def add_robot_fail_screenshot_to_testrail_comments(self):
        '''Add Robot Fail Screenshot To Testrail Comments - MIGRATED\nUsed for Robot Framework tests, called by "Add Fail Screenshot To Testrail Comments", this takes a screenshot and adds it to the testrail comments'''
        self._log_keyword_start("Add Robot Fail Screenshot To Testrail Comments")
        self._log_step("#${randomString} =    generate random string    3")
        self._log_step("#capture page screenshot    onFailScreenshot_${randomString}.png")
        self._log_step("#${robot_log_folder}=    create url to log folder")
        self._log_step("#${robot_url}=    Set Variable    ${robot_log_folder}/onFailScreenshot_${randomString}.png")
        self._log_step("#Set Testrail Comment    ![onFailScreenshot_${randomString}.png] (${robot_url})")
        self._log_step("capture_page_screenshot_and_add_to_squash_image_attachments")
        self.run_step("capture_page_screenshot_and_add_to_squash_image_attachments")
        return None

    def get_current_format_date_time(self):
        '''Get Current Format Date Time - MIGRATED\nReturns the current format datatime.\n*Returns:*\n- ${date} - Formatted current date.'''
        self._log_keyword_start("Get Current Format Date Time")
        self._log_step("${month}=    Get Current Date    result_format=%b")
        _result = self.run_step("Get Current Date", "result_format=%b")
        self.set_var("month", _result)
        self._log_step("${day}=    Get Current Date    result_format=%d")
        _result = self.run_step("Get Current Date", "result_format=%d")
        self.set_var("day", _result)
        self._log_step("${dayInteger}    Convert To Integer    ${day}")
        _result = self.run_step("Convert To Integer", "${day}")
        self.set_var("dayInteger", _result)
        self._log_step("${day}    Run Keyword If    ${dayInteger} < 10    Remove String    ${day}    0    ELSE Set Variable ${day}")
        _result = self.run_step("Run Keyword If", "${dayInteger} < 10", "Remove String", "${day}", "0", "ELSE Set Variable ${day}")
        self.set_var("day", _result)
        self._log_step("${year}=    Get Current Date    result_format=%Y")
        _result = self.run_step("Get Current Date", "result_format=%Y")
        self.set_var("year", _result)
        self._log_step("${date}=    Set Variable    ${month}${SPACE}${day},${SPACE}${year}")
        _result = self.run_step("Set Variable", "${month}${SPACE}${day},${SPACE}${year}")
        self.set_var("date", _result)
        self._log_step("Return From Keyword    ${date}")
        self.run_step("Return From Keyword", "${date}")
        return None

    def scroll_through_page(self):
        '''Scroll Through Page - MIGRATED\nScrolls through page for lazy loading elements'''
        self._log_keyword_start("Scroll Through Page")
        self._log_step("execute javascript    window.scrollTo(0, document.body.scrollHeight || document.documentElement.scroll.Height);")
        self.run_step("execute javascript", "window.scrollTo(0, document.body.scrollHeight || document.documentElement.scroll.Height);")
        self._log_step("execute javascript    window.scrollTo(0,0);")
        self.run_step("execute javascript", "window.scrollTo(0,0);")
        self._log_step("${y_axis} =    set variable    ${0}")
        _result = self.run_step("set variable", "${0}")
        self.set_var("y_axis", _result)
        self._log_step("# Determine how much the browser window can display at once")
        self._log_step("${viewport_height}=    Execute Javascript    return window.innerHeight;")
        _result = self.run_step("Execute Javascript", "return window.innerHeight;")
        self.set_var("viewport_height", _result)
        self._log_step("# Determine length of page content")
        self._log_step("${pixel_length} =    Execute Javascript    return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, document.body.clientHeight, document.documentElement.clientHeight)")
        _result = self.run_step("Execute Javascript", "return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, document.body.clientHeight, document.documentElement.clientHeight)")
        self.set_var("pixel_length", _result)
        self._log_step("${vert_screenshots}=    Evaluate    math.ceil(float(${pixel_length}) /float(${viewport_height}))    math")
        _result = self.run_step("Evaluate", "math.ceil(float(${pixel_length}) /float(${viewport_height}))", "math")
        self.set_var("vert_screenshots", _result)
        self._log_step("FOR       ${index}    IN RANGE    ${vert_screenshots}")
        self.run_step("FOR", "${index}", "IN RANGE", "${vert_screenshots}")
        self._log_step("#CSS Transition")
        self._log_step("Execute JavaScript    window.scrollTo(0,${y_axis})")
        self.run_step("Execute JavaScript", "window.scrollTo(0,${y_axis})")
        self._log_step("${y_axis} =    Evaluate    ${y_axis} + ${viewport_height}")
        _result = self.run_step("Evaluate", "${y_axis} + ${viewport_height}")
        self.set_var("y_axis", _result)
        self._log_step("Sleep    1s")
        self.run_step("Sleep", "1s")
        self._log_step("END")
        self.run_step("END")
        return None

    def convert_string_to_timestamp(self, str= None, format= None):
        '''Convert String to Timestamp - MIGRATED\nConverts a given string into a timestamp based on the given format\n*Argument:*\n- ${str} - The string to convert to timestamp\n- ${format} - The format using directives\n*Returns:*\n- ${timestamp} - (timestamp) The string as a timestamp\n*Note*:\n- See the following link for a list of directives:\n- https://docs.python.org/3.3/library/datetime.html#strftime-and-strptime-behavior'''
        self._log_keyword_start("Convert String to Timestamp")
        self.set_var("str", str)
        self.set_var("format", format)
        self._log_step("${timestamp}=    Evaluate    datetime.datetime.strptime('${str}', '${format}')    datetime")
        _result = self.run_step("Evaluate", "datetime.datetime.strptime('${str}', '${format}')", "datetime")
        self.set_var("timestamp", _result)
        self._log_step("Return From Keyword    ${timestamp}")
        self.run_step("Return From Keyword", "${timestamp}")
        return None

    def generate_random_choice(self, list= None):
        '''Generate Random Choice - MIGRATED\nReturns a randomly selected element in the given list\n*Returns:*\n- ${element} - An element selected from the list'''
        self._log_keyword_start("Generate Random Choice")
        self.set_var("list", list)
        self._log_step("${element}=    Evaluate    random.choice(${list})    modules=random")
        _result = self.run_step("Evaluate", "random.choice(${list})", "modules=random")
        self.set_var("element", _result)
        self._log_step("Return From Keyword    ${element}")
        self.run_step("Return From Keyword", "${element}")
        return None

    def generate_random_backdated_date(self):
        '''Generate Random Backdated Date - MIGRATED\nReturns a randomly format backdated date\n*Returns:*\n- ${formatBackDatedDate} - A format backdated date'''
        self._log_keyword_start("Generate Random Backdated Date")
        self._log_step("${num}=    Generate Random Number    1   30")
        _result = self.run_step("Generate Random Number", "1", "30")
        self.set_var("num", _result)
        self._log_step("${currentDate}=    Get Current Date")
        _result = self.run_step("Get Current Date")
        self.set_var("currentDate", _result)
        self._log_step("${backDatedDate}=    Subtract Time From Date    ${currentDate}    ${num} days    result_format=datetime")
        _result = self.run_step("Subtract Time From Date", "${currentDate}", "${num} days", "result_format=datetime")
        self.set_var("backDatedDate", _result)
        self._log_step("${month}=    Convert Date    ${backDatedDate}    result_format=%b")
        _result = self.run_step("Convert Date", "${backDatedDate}", "result_format=%b")
        self.set_var("month", _result)
        self._log_step("${day}=    Convert Date    ${backDatedDate}    result_format=%d")
        _result = self.run_step("Convert Date", "${backDatedDate}", "result_format=%d")
        self.set_var("day", _result)
        self._log_step("${dayInteger}    Convert To Integer    ${day}")
        _result = self.run_step("Convert To Integer", "${day}")
        self.set_var("dayInteger", _result)
        self._log_step("${day}    Run Keyword If    ${dayInteger} < 10    Remove String    ${day}    0    ELSE Set Variable ${day}")
        _result = self.run_step("Run Keyword If", "${dayInteger} < 10", "Remove String", "${day}", "0", "ELSE Set Variable ${day}")
        self.set_var("day", _result)
        self._log_step("${year}=    Convert Date    ${backDatedDate}    result_format=%Y")
        _result = self.run_step("Convert Date", "${backDatedDate}", "result_format=%Y")
        self.set_var("year", _result)
        self._log_step("${formatBackDatedDate}=    Set Variable    ${month}${SPACE}${day},${SPACE}${year}")
        _result = self.run_step("Set Variable", "${month}${SPACE}${day},${SPACE}${year}")
        self.set_var("formatBackDatedDate", _result)
        self._log_step("Return From Keyword    ${formatBackDatedDate}")
        self.run_step("Return From Keyword", "${formatBackDatedDate}")
        return None

    def wait_loading_circle_completed(self):
        '''Wait Loading Circle Completed - MIGRATED\nVerify whether the loading circle is visible not not.'''
        self._log_keyword_start("Wait Loading Circle Completed")
        self._log_step("Run Keyword And Ignore Error     Wait Until Element Is Visible     ${loc_loading}    ${WAIT}    The app name is not visible.")
        self.run_step("Run Keyword And Ignore Error", "Wait Until Element Is Visible", "${loc_loading}", "${WAIT}", "The app name is not visible.")
        self._log_step("Wait Until Keyword Succeeds    4m    2s    Wait Until Element Is Not Visible     ${loc_loading}    ${WAIT}    The app name is visible.")
        self.run_step("Wait Until Keyword Succeeds", "4m", "2s", "Wait Until Element Is Not Visible", "${loc_loading}", "${WAIT}", "The app name is visible.")
        return None

    def scroll_to_top_of_page(self):
        '''Scroll To Top Of Page - MIGRATED\nScrolls the viewport to the top of the current page'''
        self._log_keyword_start("Scroll To Top Of Page")
        self._log_step("${pageHeight}=    Execute Javascript    return document.body.scrollHeight")
        _result = self.run_step("Execute Javascript", "return document.body.scrollHeight")
        self.set_var("pageHeight", _result)
        self._log_step("${viewportHeight}=    Execute Javascript    return window.innerHeight")
        _result = self.run_step("Execute Javascript", "return window.innerHeight")
        self.set_var("viewportHeight", _result)
        try:
            page_height = int(float(self.get_var("pageHeight", 0) or 0))
            viewport_height = max(int(float(self.get_var("viewportHeight", 0) or 0)), 1)
        except Exception:
            page_height = 0
            viewport_height = 720

        for current_height in range(max(page_height, 0), 0, -viewport_height):
            self.run_step("Execute Javascript", f"window.scrollTo(0, {current_height})")
        self.run_step("Execute Javascript", "window.scrollTo(0, 0)")
        return None

    def scroll_to_bottom_of_page(self):
        '''Scroll To Bottom Of Page - MIGRATED\nScrolls the viewport to the bottom of the page'''
        self._log_keyword_start("Scroll To Bottom Of Page")
        self._log_step("${pageHeight}=    Execute Javascript    return document.body.scrollHeight")
        _result = self.run_step("Execute Javascript", "return document.body.scrollHeight")
        self.set_var("pageHeight", _result)
        self._log_step("${viewportHeight}=    Execute Javascript    return window.innerHeight")
        _result = self.run_step("Execute Javascript", "return window.innerHeight")
        self.set_var("viewportHeight", _result)
        try:
            page_height = int(float(self.get_var("pageHeight", 0) or 0))
            viewport_height = max(int(float(self.get_var("viewportHeight", 0) or 0)), 1)
        except Exception:
            page_height = 0
            viewport_height = 720

        for current_height in range(1, max(page_height, 1), viewport_height):
            self.run_step("Execute Javascript", f"window.scrollTo(0, {current_height})")
        self.run_step("Execute Javascript", "window.scrollTo(0, document.body.scrollHeight)")
        self._log_step("Sleep    1s")
        self.run_step("Sleep", "1s")
        return None

    def get_specific_data_path(self, filepath= None):
        '''Get Specific Data Path - MIGRATED\nReturns the current base path.\n*Arguments:*\n- ${filePath} - The relative path of file. e.g.:\resources\DataMigrationTemplates.xlsx\n*Returns:*\n- ${basePath} - The base of the script running.'''
        self._log_keyword_start("Get Specific Data Path")
        self.set_var("filepath", filepath)
        self._log_step("${fullPath}    Evaluate    os.getcwd()")
        _result = self.run_step("Evaluate", "os.getcwd()")
        self.set_var("fullPath", _result)
        self._log_step("${fullPath}    Remove String    ${fullPath}    /glados")
        _result = self.run_step("Remove String", "${fullPath}", "/glados")
        self.set_var("fullPath", _result)
        self._log_step("${fullPath}    Remove String    ${fullPath}    \\\\bond20_testsDataMigration")
        _result = self.run_step("Remove String", "${fullPath}", "\\\\bond20_testsDataMigration")
        self.set_var("fullPath", _result)
        self._log_step("${dataPath}    Set Variable    ${fullPath}${filePath}")
        _result = self.run_step("Set Variable", "${fullPath}${filePath}")
        self.set_var("dataPath", _result)
        self._log_step("Return From Keyword    ${dataPath}")
        self.run_step("Return From Keyword", "${dataPath}")
        return None

    def format_imatrix_quote_form_mail_content(self, emailmessage= None):
        '''Format IMatrix Quote Form Mail Content - MIGRATED\nFormat gmail message.\n*Argument:*\n- ${str} - The string to convert to timestamp\n*Returns:*\n- ${emailMessage} - The string after formated.'''
        self._log_keyword_start("Format IMatrix Quote Form Mail Content")
        self.set_var("emailmessage", emailmessage)
        self._log_step("${emailMessage}    Convert To String    ${emailMessage}")
        _result = self.run_step("Convert To String", "${emailMessage}")
        self.set_var("emailMessage", _result)
        self._log_step("${emailMessage}    Remove String Using Regexp    ${emailMessage}    \\n")
        _result = self.run_step("Remove String Using Regexp", "${emailMessage}", "\\n")
        self.set_var("emailMessage", _result)
        self._log_step("${emailMessage}    Replace String Using Regexp    ${emailMessage}    =2E=    .")
        _result = self.run_step("Replace String Using Regexp", "${emailMessage}", "=2E=", ".")
        self.set_var("emailMessage", _result)
        self._log_step("${emailMessage}    Replace String Using Regexp    ${emailMessage}    =2E    .")
        _result = self.run_step("Replace String Using Regexp", "${emailMessage}", "=2E", ".")
        self.set_var("emailMessage", _result)
        self._log_step("${emailMessage}    Replace String Using Regexp    ${emailMessage}    =3D    =")
        _result = self.run_step("Replace String Using Regexp", "${emailMessage}", "=3D", "=")
        self.set_var("emailMessage", _result)
        self._log_step("${emailMessage}    Replace String Using Regexp    ${emailMessage}    =     ${EMPTY}")
        _result = self.run_step("Replace String Using Regexp", "${emailMessage}", "=", "${EMPTY}")
        self.set_var("emailMessage", _result)
        self._log_step("Return From Keyword    ${emailMessage}")
        self.run_step("Return From Keyword", "${emailMessage}")
        return None

    def get_test_case_list_from_data_file(self):
        '''Get Test Case List From Data File - MIGRATED\nGet test case name list from data file.'''
        self._log_keyword_start("Get Test Case List From Data File")
        self._log_step("${path}    Get File Path    bondAccountData.xlsx")
        _result = self.run_step("Get File Path", "bondAccountData.xlsx")
        self.set_var("path", _result)
        self._log_step("${listValue}    Get List In A Column    TestCase    ${path}    bondAccountData")
        _result = self.run_step("Get List In A Column", "TestCase", "${path}", "bondAccountData")
        self.set_var("listValue", _result)
        self._log_step("${activeCase}    Create List")
        _result = self.run_step("Create List")
        self.set_var("activeCase", _result)
        self._log_step("FOR    ${item}    IN    @{listValue}")
        self.run_step("FOR", "${item}", "IN", "@{listValue}")
        self._log_step("${status}    Run Keyword And Return Status    Should Contain    ${item}    p3_processCCFullPaymentForInvoice_bundle1")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${item}", "p3_processCCFullPaymentForInvoice_bundle1")
        self.set_var("status", _result)
        self._log_step("Continue For Loop If    not ${status}")
        self.run_step("Continue For Loop If", "not ${status}")
        self._log_step("Append To List    ${activeCase}    ${item}")
        self.run_step("Append To List", "${activeCase}", "${item}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${activeCase}")
        self.run_step("Return From Keyword", "${activeCase}")
        return None

    def get_field_value_list_from_excel_in_details_page(self, searchsubject= None, fieldtocheck= None):
        '''Get Field Value List From Excel In Details Page - MIGRATED\nGet the field value list from excel in details page.\n*Arguments:*\n- ${searchSubject} - The subject link on the Cases list.\n- ${fieldToCheck} - The field name list from excel.\n*Returns:*\n- ${tableValueList} - The field value list from excel.'''
        self._log_keyword_start("Get Field Value List From Excel In Details Page")
        self.set_var("searchsubject", searchsubject)
        self.set_var("fieldtocheck", fieldtocheck)
        self._log_step("${path}=    Get File Path   bond20_casesAndTasksForBundles.xlsx")
        _result = self.run_step("Get File Path", "bond20_casesAndTasksForBundles.xlsx")
        self.set_var("path", _result)
        self._log_step("${sheetName}    Set Variable    Dev Cases and Tasks")
        _result = self.run_step("Set Variable", "Dev Cases and Tasks")
        self.set_var("sheetName", _result)
        self._log_step("${tableValueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("tableValueList", _result)
        self._log_step("Append To List    ${tableValueList}    ${searchSubject}")
        self.run_step("Append To List", "${tableValueList}", "${searchSubject}")
        self._log_step("FOR    ${fieldValue}    IN    @{fieldToCheck}")
        self.run_step("FOR", "${fieldValue}", "IN", "@{fieldToCheck}")
        self._log_step("${fieldValue}=    Extract Value In A Flow    Case_Name__c    ${searchSubject}    ${fieldValue}    ${path}    ${sheetName}")
        _result = self.run_step("Extract Value In A Flow", "Case_Name__c", "${searchSubject}", "${fieldValue}", "${path}", "${sheetName}")
        self.set_var("fieldValue", _result)
        self._log_step("Append To List    ${tableValueList}    ${fieldValue}")
        self.run_step("Append To List", "${tableValueList}", "${fieldValue}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${tableValueList}")
        self.run_step("Return From Keyword", "${tableValueList}")
        return None

    def format_original_data_to_number(self, data= None):
        '''Format Original Data To Number - MIGRATED\nReturn the number type data.\n*Arguments:*\n- ${data} - The data taht you need to format to number type.\n*Returns:*\n- ${dataNum} - The number type data.'''
        self._log_keyword_start("Format Original Data To Number")
        self.set_var("data", data)
        self._log_step("${data}    Remove String   ${data}    $")
        _result = self.run_step("Remove String", "${data}", "$")
        self.set_var("data", _result)
        self._log_step("${data}    Remove String   ${data}    ,")
        _result = self.run_step("Remove String", "${data}", ",")
        self.set_var("data", _result)
        self._log_step("${dataNum}    Convert To Number   ${data}")
        _result = self.run_step("Convert To Number", "${data}")
        self.set_var("dataNum", _result)
        self._log_step("${dataNum}   Evaluate    round(${dataNum})")
        _result = self.run_step("Evaluate", "round(${dataNum})")
        self.set_var("dataNum", _result)
        self._log_step("Return From Keyword    ${dataNum}")
        self.run_step("Return From Keyword", "${dataNum}")
        return None

    def get_case_list_with_specific_keys_from_data_file(self, targetcolumn= None, txt_initialbundle= None, txt_newbundle= None):
        '''Get Case List With Specific Keys From Data File - MIGRATED\nGet case name list with specific keys from data file.\n*Arguments:*\n- ${targetColumn} - Name of he column name need to get value from.\n- ${txt_initialBundle} - Text of Initial Bundle used to filter.\n- ${txt_newBundle} - Text of New Bundle used to filter.\n*Returns:*\n- ${casesList} - List of cases in data file.'''
        self._log_keyword_start("Get Case List With Specific Keys From Data File")
        self.set_var("targetcolumn", targetcolumn)
        self.set_var("txt_initialbundle", txt_initialbundle)
        self.set_var("txt_newbundle", txt_newbundle)
        self._log_step("${path}    Get File Path    bond20_casesAndTasksForBundles.xlsx")
        _result = self.run_step("Get File Path", "bond20_casesAndTasksForBundles.xlsx")
        self.set_var("path", _result)
        self._log_step("${casesList}    Filter Result With Multiple Keys    ${path}    Amendments   ${targetColumn}    Initial Bundle=${txt_initialBundle}   New Bundle=${txt_newBundle}")
        _result = self.run_step("Filter Result With Multiple Keys", "${path}", "Amendments", "${targetColumn}", "Initial Bundle=${txt_initialBundle}", "New Bundle=${txt_newBundle}")
        self.set_var("casesList", _result)
        self._log_step("${status}    Run Keyword And Return Status    Should Match Regexp   ${casesList[0]}   ^\\n")
        _result = self.run_step("Run Keyword And Return Status", "Should Match Regexp", "${casesList[0]}", "^\\n")
        self.set_var("status", _result)
        self._log_step("@{expectedCasesList}    Run Keyword If   ${status}    Split String     ${casesList[0].replace('\\n','')}   \\n    ELSE Split String ${casesList[0]} \\n")
        _result = self.run_step("Run Keyword If", "${status}", "Split String", "${casesList[0].replace('\\n','')}", "\\n", "ELSE Split String ${casesList[0]} \\n")
        self.set_var("expectedCasesList", _result)
        self._log_step("Return From Keyword    ${expectedCasesList}")
        self.run_step("Return From Keyword", "${expectedCasesList}")
        return None

    def format_phone_number_as_numbers(self, txt_phonenum= None):
        '''Format Phone Number As Numbers - MIGRATED\nFormat the phone number as numbers.\n*Arguments:*\n- ${txt_phoneNum} - The text of phone numbers.\n*Returns:*\n- ${phone} - The formated text of phone numbers.'''
        self._log_keyword_start("Format Phone Number As Numbers")
        self.set_var("txt_phonenum", txt_phonenum)
        self._log_step("${phoneNum}    Fetch From Right    ${txt_phoneNum}    \\n")
        _result = self.run_step("Fetch From Right", "${txt_phoneNum}", "\\n")
        self.set_var("phoneNum", _result)
        self._log_step("${phone}    Remove String    ${phoneNum}    ${SPACE}    -    (    )")
        _result = self.run_step("Remove String", "${phoneNum}", "${SPACE}", "-", "(", ")")
        self.set_var("phone", _result)
        self._log_step("Return From Keyword    ${phone}")
        self.run_step("Return From Keyword", "${phone}")
        return None

    def switch_window_by_text(self, option= None):
        '''Switch Window By Text - MIGRATED\nSelects a window/tab based on the given option. Fails for incorrect options.\n*Argument(s):*\n- ${option} - String of the windows that will be selected: "new" or "main"'''
        self._log_keyword_start("Switch Window By Text")
        target = str(option or "").lower()
        self.set_var("option", target)
        if target not in {"new", "main"}:
            raise ValueError('The only valid options are "new" or "main"')

        pages = list(self.page.context.pages)
        if not pages:
            raise RuntimeError("No browser windows/tabs are available to switch.")

        selected = pages[-1] if target == "new" else pages[0]
        self._log_step(f"Switching window to '{target}'")
        selected.bring_to_front()
        self.page = selected
        return None

    def verify_page_refreshed(self, keyword_to_run= None, args= None):
        '''Verify Page Refreshed - MIGRATED\nVerifies that, after running the given keyword, the page was refreshed.\nThe keyword in question might just do the "Refresh" operation, or might navigate to a nearly-identical page.\nFor example, clicking the website logo from the homepage, or searching for something from the search results page.\n*Arguments*\n- _keyword_to_run_ - The name of a keyword that will refresh the page\n- _args_ - Arguments for keyword (optional)'''
        self._log_keyword_start("Verify Page Refreshed")
        self.set_var("keyword_to_run", keyword_to_run)
        self.set_var("args", args)
        self._log_step("Execute Javascript    document.querySelector('body').classList.add('AUTOMATION-MARKER')")
        self.run_step("Execute Javascript", "document.querySelector('body').classList.add('AUTOMATION-MARKER')")
        self._log_step("Run Keyword    ${keyword_to_run}    @{args}")
        self.run_step("Run Keyword", "${keyword_to_run}", "@{args}")
        self._log_step("${refreshed}=    Run Keyword And Return Status    Wait Until Keyword Succeeds    60s    1    Element Should Not Be Visible    css=.AUTOMATION-MARKER")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "60s", "1", "Element Should Not Be Visible", "css=.AUTOMATION-MARKER")
        self.set_var("refreshed", _result)
        self._log_step("Sleep    3s")
        self.run_step("Sleep", "3s")
        self._log_step("Return From Keyword If    ${refreshed}")
        self.run_step("Return From Keyword If", "${refreshed}")
        self._log_step("Execute Javascript    document.querySelector('body').classList.remove('AUTOMATION-MARKER')")
        self.run_step("Execute Javascript", "document.querySelector('body').classList.remove('AUTOMATION-MARKER')")
        self._log_step("Fail    The current page did not refresh after running the keyword \"${keyword_to_run}\".")
        self.run_step("Fail", "The current page did not refresh after running the keyword \"${keyword_to_run}\".")
        return None
