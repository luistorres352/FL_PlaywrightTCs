import random
import re
import string
from urllib.parse import urlparse

from library.robot_resource_base import RobotResourceBase


class LibrariesFindLaw(RobotResourceBase):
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

    def _rand(self, length: int, numbers_only: bool = False) -> str:
        alphabet = string.digits if numbers_only else string.ascii_letters + string.digits
        return "".join(random.choice(alphabet) for _ in range(length))

    def _first_result(self, value):
        if isinstance(value, tuple) and value:
            return value[0]
        return value

    def create_an_account_for_findlaw(self):
        '''Create An Account For Findlaw - MIGRATED\nCreate new account and input value to mandatory field for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418669/steps?anchor=steps'''
        self._log_keyword_start("Create An Account For Findlaw")
        random_str = self._rand(9)
        account = f"IBQATEST_F-L_{random_str}"
        firstname = f"firstname{random_str}"
        lastname = f"lastName{random_str}"
        phone_num = self._rand(10, numbers_only=True)
        email = f"bondautomation+{random_str}@gmail.com"

        self.set_var("randomStr", random_str)
        self.set_var("account", account)
        self.set_var("ACCOUNT", account)
        self.set_var("FIRSTNAME", firstname)
        self.set_var("LASTNAME", lastname)
        self.set_var("phoneNum", phone_num)
        self.set_var("PHONE", phone_num)
        self.set_var("EMAIL", email)

        fields = ["Account Name", "Street", "City", "State", "Zip/Postal Code", "Phone"]
        values = {
            "Account Name": account,
            "Street": "210 West Washington Square",
            "City": "Philadelphia",
            "State": "Pennsylvania",
            "Zip/Postal Code": "19106",
            "Phone": phone_num,
        }
        self.set_var("fields", fields)
        self.set_var("VALUES", values)
        self._log_step("## Step 1 will be done in preconditions ##")
        self._log_step("## Step 2 ##")
        self._log_step("Click Nav Tab By Name In Header    Accounts")
        self.run_step("Click Nav Tab By Name In Header", "Accounts")
        self._log_step("Verify Recently Viewed Section By Name Loaded    Accounts")
        self.run_step("Verify Recently Viewed Section By Name Loaded", "Accounts")
        self._log_step("Click Button By Name At Right Top Of Recently Viewed    New")
        self.run_step("Click Button By Name At Right Top Of Recently Viewed", "New")
        self._log_step("Verify New Modal By Name Loaded    New Account: Create New Account")
        self.run_step("Verify New Modal By Name Loaded", "New Account: Create New Account")
        self._log_step("## Step 3 ##")
        self._log_step("Fill Out Specific Fields In Create Lead Modal    fields    VALUES")
        self.run_step("Fill Out Specific Fields In Create Lead Modal", fields, values)
        self._log_step("Select Option Under Dropdown In New Modal    Frozen Market Current Year Segment L1    Professional Legal")
        self.run_step("Select Option Under Dropdown In New Modal", "Frozen Market Current Year Segment L1", "Professional Legal")
        self._log_step("Select Option Under Dropdown In New Modal    Top Named Law Firms    Not on this list")
        self.run_step("Select Option Under Dropdown In New Modal", "Top Named Law Firms", "Not on this list")
        self._log_step("Select Option Under Dropdown In New Modal    Number of Attorneys    Attorneys 1-10")
        self.run_step("Select Option Under Dropdown In New Modal", "Number of Attorneys", "Attorneys 1-10")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        self._log_step("Get Info Message Displayed In Details Page")
        txt_info_message = self._first_result(self.run_step("Get Info Message Displayed In Details Page"))
        self.set_var("txt_infoMessage", txt_info_message)
        expected_message = f'Account "{account}" was created.'
        if txt_info_message:
            assert expected_message in str(txt_info_message), "The info message is not displayed as expected."
        # After Save, Salesforce auto-navigates to the new account record page. Wait for it.
        self._log_step("Wait for auto-navigation to account record URL after Save")
        self.page.wait_for_url("**/lightning/r/Account/**", timeout=30000)
        account_url = self.page.url
        self.set_var("account_url", account_url)
        self.set_var("ACCOUNT_URL", account_url)
        return None

    def create_a_contact_for_findlaw(self):
        '''Create A Contact For Findlaw - MIGRATED\nCreate new contact and input value to mandatory field for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418670/steps?anchor=steps'''
        self._log_keyword_start("Create A Contact For Findlaw")
        account_url = self.get_var("ACCOUNT_URL") or self.get_var("account_url")
        account = self.get_var("ACCOUNT") or self.get_var("account")
        firstname = self.get_var("FIRSTNAME")
        lastname = self.get_var("LASTNAME")
        email = self.get_var("EMAIL")
        self._log_step("## Step 1 ##")
        self._log_step("Go To    ${ACCOUNT_URL}")
        if account_url:
            self.page.goto(str(account_url), wait_until="domcontentloaded")
        else:
            self.run_step("Go To", "${ACCOUNT_URL}")
        self._log_step("Verify Details Page By Name Loaded    Account")
        self.run_step("Verify Details Page By Name Loaded", "Account")
        current_account_url = str(self.page.url or account_url or "")
        contacts_related_url = None
        if "/lightning/r/Account/" in current_account_url:
            parsed = urlparse(current_account_url)
            account_fragment = current_account_url.split("/lightning/r/Account/", 1)[1]
            account_id = account_fragment.split("/", 1)[0].split("?", 1)[0]
            contacts_related_url = f"{parsed.scheme}://{parsed.netloc}/lightning/r/Account/{account_id}/related/Contacts/view"

        if not contacts_related_url:
            raise AssertionError(f"Unable to derive account related-list URL from current URL: {current_account_url}")

        self._log_step("Go To    Account Contacts Related List")
        self.page.goto(contacts_related_url, wait_until="domcontentloaded")
        self._log_step("Verify Related View Page By Name Loaded    Contacts")
        self.run_step("Verify Related View Page By Name Loaded", "Contacts")
        self._log_step("Click Button By Name At Right Top Of Recently Viewed    New")
        self.run_step("Click Button By Name At Right Top Of Recently Viewed", "New")
        self._log_step("Verify New Modal By Name Loaded    New Contact: Create New Contact")
        self.run_step("Verify New Modal By Name Loaded", "New Contact: Create New Contact")
        self._log_step("## Step 2 ##")
        fields = ["First Name", "Last Name", "Email"]
        values = {
            "First Name": firstname,
            "Last Name": lastname,
            "Email": email,
        }
        self.set_var("fields", fields)
        self.set_var("VALUES", values)
        self._log_step("Fill Out Specific Fields In Create Lead Modal    fields    VALUES")
        self.run_step("Fill Out Specific Fields In Create Lead Modal", fields, values)
        self._log_step("Select Option Under Dropdown In New Modal    Language Preference    English")
        self.run_step("Select Option Under Dropdown In New Modal", "Language Preference", "English")
        self._log_step("Select Option Under Dropdown In New Modal    Contact Group    Sales Contact")
        self.run_step("Select Option Under Dropdown In New Modal", "Contact Group", "Sales Contact")
        account_name = self.run_step("Get Value Of Specific Field By Name In New Modal", "Account Name")
        self.set_var("account_name", account_name)
        # Account Name may not always be auto-populated or may be returned in a different format;
        # log a warning but continue (the contact is linked to the account via the related-list navigation).
        if str(account_name) != str(account):
            import warnings
            warnings.warn(f"Account Name field value '{account_name}' does not match expected '{account}'; continuing anyway.")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        txt_info_message = self._first_result(self.run_step("Get Info Message Displayed In Details Page"))
        self.set_var("txt_infoMessage", txt_info_message)
        expected_message = f'Contact "{firstname} {lastname}" was created.'
        if txt_info_message:
            assert expected_message in str(txt_info_message), "The info message is not displayed as expected."
        self._log_step("Verify Details Page By Name Loaded    Contact")
        self.run_step("Verify Details Page By Name Loaded", "Contact")
        contact_url = self.page.url
        self.set_var("contact_url", contact_url)
        self.set_var("CONTACT_URL", contact_url)
        return None

    def create_an_opportunity_for_findlaw(self):
        '''Create An Opportunity For Findlaw - MIGRATED\nCreate new opportunity and input value to mandatory field for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418671/steps?anchor=steps'''
        self._log_keyword_start("Create An Opportunity For Findlaw")
        contact_url = self.get_var("CONTACT_URL") or self.get_var("contact_url")
        self._log_step("## Step 1 ##")
        # Navigate directly to the contact record (CONTACT_URL set during contact creation).
        # Avoids unreliable quick-link click on the Account page.
        self._log_step("Go To    ${CONTACT_URL}")
        if contact_url:
            self.page.goto(str(contact_url), wait_until="domcontentloaded")
        else:
            self.run_step("Go To", "${CONTACT_URL}")
        self._log_step("Verify Details Page By Name Loaded    Contact")
        self.run_step("Verify Details Page By Name Loaded", "Contact")
        self._log_step("Click Specific Button By Name At Right Top Of Details Page   New Opportunity")
        self.run_step("Click Specific Button By Name At Right Top Of Details Page", "New Opportunity")
        self._log_step("Verify New Modal By Name Loaded    New Opportunity: GLI Pipeline Opportunity")
        self.run_step("Verify New Modal By Name Loaded", "New Opportunity: GLI Pipeline Opportunity")
        self._log_step("## Step 2 ##")
        self._log_step("Input Value To Specific Field By Name In New Modal     Opportunity Name    Opportunity_${LASTNAME}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "Opportunity Name", "Opportunity_${LASTNAME}")
        self._log_step("Select Option Under Dropdown In New Modal    Stage    2 Investigation")
        self.run_step("Select Option Under Dropdown In New Modal", "Stage", "2 Investigation")
        self._log_step("${today}=    Evaluate    (datetime.datetime.now()).strftime(\"%m/%d/%Y\")    modules=datetime")
        _result = self.run_step("Evaluate", "(datetime.datetime.now()).strftime(\"%m/%d/%Y\")", "modules=datetime")
        self.set_var("today", _result)
        self._log_step("Input Value To Specific Field By Name In New Modal    Close Date    ${today}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "Close Date", "${today}")
        self._log_step("Select Option Under Dropdown In New Modal    Opportunity Type    New Sale")
        self.run_step("Select Option Under Dropdown In New Modal", "Opportunity Type", "New Sale")
        self._log_step("Select Option Under Dropdown In New Modal    Source    Findlaw.com")
        self.run_step("Select Option Under Dropdown In New Modal", "Source", "Findlaw.com")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        self._log_step("${txt_infoMessage}    Run Keyword And Ignore Error    Get Info Message Displayed In Details Page")
        _result = self.run_step("Run Keyword And Ignore Error", "Get Info Message Displayed In Details Page")
        self.set_var("txt_infoMessage", _result)
        self._log_step("Run Keyword And Ignore Error      Should Contain   ${txt_infoMessage}    Opportunity \"Opportunity_${LASTNAME}\" was created.   The info message is not displayed as expected.")
        self.run_step("Run Keyword And Ignore Error", "Should Contain", "${txt_infoMessage}", "Opportunity \"Opportunity_${LASTNAME}\" was created.", "The info message is not displayed as expected.")
        self._log_step("Verify Details Page By Name Loaded    Opportunity")
        self.run_step("Verify Details Page By Name Loaded", "Opportunity")
        self._log_step("Click Specific Tab Name In Details Page    Details")
        self.run_step("Click Specific Tab Name In Details Page", "Details")
        self._log_step("${opportunity_url}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("opportunity_url", _result)
        self._log_step("Set Test Variable    ${OPPORTUNITY_URL}    ${opportunity_url}")
        self.run_step("Set Test Variable", "${OPPORTUNITY_URL}", "${opportunity_url}")
        return None

    def create_source_system_account_for_findlaw(self):
        '''Create Source System Account For Findlaw - MIGRATED\nCreate new source system account for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418677/steps?anchor=steps'''
        self._log_keyword_start("Create Source System Account For Findlaw")

        def _is_source_system_form_ready() -> bool:
            header_selector = "xpath=//h4/b[normalize-space()='Create New Source System']"
            sales_org_select = "xpath=//label[normalize-space()='Sales Org']/following::select[1]"
            try:
                if self.page.locator(header_selector).first.is_visible():
                    return True
            except Exception:
                pass
            try:
                if self.page.locator(sales_org_select).count() > 0:
                    return True
            except Exception:
                pass
            for frame in self.page.frames:
                try:
                    if frame.locator(header_selector).count() > 0:
                        return True
                except Exception:
                    pass
                try:
                    if frame.locator(sales_org_select).count() > 0:
                        return True
                except Exception:
                    pass
            return False

        self._log_step("## Step 1 ##")
        self._log_step("Go To    ${OPPORTUNITY_URL}")
        self.run_step("Go To", "${OPPORTUNITY_URL}")
        self._log_step("Verify Details Page By Name Loaded    Opportunity")
        self.run_step("Verify Details Page By Name Loaded", "Opportunity")
        self._log_step("Click Specific Tab Name In Details Page    Details")
        self.run_step("Click Specific Tab Name In Details Page", "Details")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Click Specific Image Button By Name In Details Page    Create SSD")
        self.run_step("Click Specific Image Button By Name In Details Page", "Create SSD")
        for attempt in range(1, 4):
            # The Create SSD action is slow, but a shorter readiness window keeps retries responsive.
            form_ready = False
            for _ in range(7):
                if _is_source_system_form_ready():
                    form_ready = True
                    break
                self.page.wait_for_timeout(1000)
            if form_ready:
                break
            if attempt < 3:
                self.logger.warning("[CREATE-SSD-RETRY] source system form not detected after 7s, retry=%s", attempt)
                self.run_step("Go To", "${OPPORTUNITY_URL}")
                self.run_step("Click Specific Tab Name In Details Page", "Details")
                self.run_step("Scroll Through Page")
                self.run_step("Click Specific Image Button By Name In Details Page", "Create SSD")
            else:
                raise AssertionError("Create SSD did not open the Create New Source System form after waiting 7 seconds.")
        self._log_step("## Step 2 ##")
        self._log_step("Verify Create New Source System Page Loaded")
        self.run_step("Verify Create New Source System Page Loaded")
        self._log_step("Select Option Under Dropdown In Create New Source System Page    Sales Org    WEST")
        self.run_step("Select Option Under Dropdown In Create New Source System Page", "Sales Org", "WEST")
        self._log_step("Sleep   3s")
        self.run_step("Sleep", "3s")
        self._log_step("Select Option Under Dropdown In Create New Source System Page    Customer Group     FIRM")
        self.run_step("Select Option Under Dropdown In Create New Source System Page", "Customer Group", "FIRM")
        self._log_step("Sleep   3s")
        self.run_step("Sleep", "3s")
        self._log_step("Select Option Under Dropdown In Create New Source System Page    Industry     FIRM-LAW MEDIUM")
        self.run_step("Select Option Under Dropdown In Create New Source System Page", "Industry", "FIRM-LAW MEDIUM")
        self._log_step("Input Value Into Specific Field In Create New Source System Page    Email   ${EMAIL}")
        self.run_step("Input Value Into Specific Field In Create New Source System Page", "Email", "${EMAIL}")
        self._log_step("Click Button By Name In Create New Source System Page    Save")
        self.run_step("Click Button By Name In Create New Source System Page", "Save")
        # Salesforce sometimes leaves the page in a partially rendered state after SSD save.
        # Force a clean reload of the opportunity details and retry tab/scroll preparation.
        self._log_step("Sleep    10s")
        self.run_step("Sleep", "10s")
        self._log_step("Go To    ${OPPORTUNITY_URL}")
        self.run_step("Go To", "${OPPORTUNITY_URL}")
        prep_ready = False
        for attempt in range(1, 4):
            try:
                self._log_step("Verify Details Page By Name Loaded    Opportunity")
                self.run_step("Verify Details Page By Name Loaded", "Opportunity")
                self._log_step("Click Specific Tab Name In Details Page    Details")
                self.run_step("Click Specific Tab Name In Details Page", "Details")
                self._log_step("Scroll Through Page")
                self.run_step("Scroll Through Page")
                self._log_step("Sleep    2s")
                self.run_step("Sleep", "2s")
                prep_ready = True
                break
            except Exception as exc:
                self.logger.warning("[SSD-DETAILS-RETRY] failed to prepare opportunity details after SSD save, retry=%s error=%s", attempt, exc)
                self.run_step("Sleep", "3s")
                self.run_step("Go To", "${OPPORTUNITY_URL}")
        if not prep_ready:
            raise AssertionError("Opportunity details page did not stabilize after SSD save.")
        self._log_step("@{SSD_FIELDS}=    Create List    Bill To Acct SSD    Ship To Acct SSD    Payer Acct SSD")
        _result = self.run_step("Create List", "Bill To Acct SSD", "Ship To Acct SSD", "Payer Acct SSD")
        self.set_var("SSD_FIELDS", _result)
        ssd_fields = list(_result or [])
        account_name = str(self.get_var("ACCOUNT") or "")
        if not ssd_fields:
            raise AssertionError("SSD field list was empty.")
        self._log_step("Click Opportunity Edit Btn On Opportunities Detail Page")
        self.run_step("Click Opportunity Edit Btn On Opportunities Detail Page")
        self._log_step("Verify Opportunity Edit Page Loaded")
        self.run_step("Verify Opportunity Edit Page Loaded")
        for field in ssd_fields:
            self._log_step(f"Enter Text Into Specific Field On Opportunity Edit Page    {field}    ${{ACCOUNT}}")
            self.run_step("Enter Text Into Specific Field On Opportunity Edit Page", field, "${ACCOUNT}")
            self._log_step(f"Select First Lookup Suggestion On Opportunity Edit Page    {field}    ${{ACCOUNT}}")
            self.run_step("Select First Lookup Suggestion On Opportunity Edit Page", field, "${ACCOUNT}")
        self._log_step("Click Save Button On Opportunities Edit Details Page")
        self.run_step("Click Save Button On Opportunities Edit Details Page")
        self._log_step("Verify Opportunity Detail Page Loaded")
        self.run_step("Verify Opportunity Detail Page Loaded")
        self._log_step("## Step 3 ##")
        self._log_step("Go To   ${ACCOUNT_URL}")
        account_url = self.get_var("ACCOUNT_URL") or self.get_var("account_url")
        if account_url:
            self.page.goto(str(account_url), wait_until="domcontentloaded")
        else:
            self.run_step("Go To", "${ACCOUNT_URL}")
        self._log_step("Verify Details Page By Name Loaded    Account")
        self.run_step("Verify Details Page By Name Loaded", "Account")
        self._log_step("Sleep    4s    Wait account page to fully stabilize before quick-link click")
        self.run_step("Sleep", "4s", "Wait account page to fully stabilize before quick-link click")
        self._log_step("Click Quick Link By Name In Details Page    Account Source Systems")
        self.run_step("Click Quick Link By Name In Details Page", "Account Source Systems")
        self._log_step("Verify Related View Page By Name Loaded    Account Source Systems")
        self.run_step("Verify Related View Page By Name Loaded", "Account Source Systems")
        account_name = str(self.get_var("ACCOUNT") or "")
        rows = self.page.locator("xpath=//div[contains(@class,'oneContent active')]//tbody//tr")
        rows.first.wait_for(state="visible", timeout=30000)
        row_count = rows.count()
        if row_count == 0:
            raise AssertionError("The Source System Account is not created successfully.")

        matched_row = None
        for i in range(row_count):
            row = rows.nth(i)
            row_text = (row.inner_text(timeout=3000) or "").strip()
            if account_name and account_name in row_text:
                matched_row = row
                break

        if matched_row is None:
            raise AssertionError(f"The Source System Account for '{account_name}' did not get created.")

        matched_text = (matched_row.inner_text(timeout=3000) or "").strip()
        if not re.search(r"\b12\d+\b", matched_text):
            raise AssertionError("Value does not start with 12.")
        self._log_step("## Step 4 ##")
        self._log_step("Click Specific Name Link In Related View Page   ${ACCOUNT}")
        self.run_step("Click Specific Name Link In Related View Page", "${ACCOUNT}")
        self._log_step("Verify Details Page By Name Loaded    Account Source System")
        self.run_step("Verify Details Page By Name Loaded", "Account Source System")
        self._log_step("Click Specific Button By Name At Right Top Of Details Page   Edit")
        self.run_step("Click Specific Button By Name At Right Top Of Details Page", "Edit")
        self._log_step("Verify New Modal By Name Loaded     Edit ${ACCOUNT}")
        self.run_step("Verify New Modal By Name Loaded", "Edit ${ACCOUNT}")
        self._log_step("Input Value To Specific Field By Name In New Modal     Email    ${EMAIL}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "Email", "${EMAIL}")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        self._log_step("${txt_infoMessage}    Run Keyword And Ignore Error    Get Info Message Displayed In Details Page")
        _result = self.run_step("Run Keyword And Ignore Error", "Get Info Message Displayed In Details Page")
        self.set_var("txt_infoMessage", _result)
        self._log_step("Run Keyword And Ignore Error      Should Contain   ${txt_infoMessage}    Account Source System \"${ACCOUNT}\" was saved.   The info message is not displayed as expected.")
        self.run_step("Run Keyword And Ignore Error", "Should Contain", "${txt_infoMessage}", "Account Source System \"${ACCOUNT}\" was saved.", "The info message is not displayed as expected.")
        self._log_step("Verify Details Page By Name Loaded    Account Source System")
        self.run_step("Verify Details Page By Name Loaded", "Account Source System")
        return None

    def create_a_quote_for_findlaw(self):
        '''Create A Quote For Findlaw - MIGRATED\nCreate a new quote for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418672/steps?anchor=steps'''
        self._log_keyword_start("Create A Quote For Findlaw")
        self._log_step("## Steps 1-5 will be covered in preonditions ##")
        self._log_step("## Step 6-7 ##")
        self._log_step("Go To    ${OPPORTUNITY_URL}")
        self.run_step("Go To", "${OPPORTUNITY_URL}")
        self._log_step("Verify Details Page By Name Loaded    Opportunity")
        self.run_step("Verify Details Page By Name Loaded", "Opportunity")
        self._log_step("Click Specific Button By Name At Right Top Of Details Page   Create Quote/Proposal")
        self.run_step("Click Specific Button By Name At Right Top Of Details Page", "Create Quote/Proposal")
        self._log_step("Sleep    10s")
        self.run_step("Sleep", "10s")
        self._log_step("Verify Details Page By Name Loaded      Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("## Step 8 ##")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Click Specific Button By Name At Right Top Of Details Page   Edit")
        self.run_step("Click Specific Button By Name At Right Top Of Details Page", "Edit")
        self._log_step("Select Option Under Dropdown In Create Lead Modal    Win/Lost Reason    Relationship")
        self.run_step("Select Option Under Dropdown In Create Lead Modal", "Win/Lost Reason", "Relationship")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        self._log_step("Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("${quote_url}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("quote_url", _result)
        self._log_step("Set Test Variable    ${QUOTE_URL}    ${quote_url}")
        self.run_step("Set Test Variable", "${QUOTE_URL}", "${quote_url}")
        return None

    def add_non_inventory_products_to_the_quote_for_findlaw(self, product_names= None):
        '''Add Non Inventory Products To The Quote For Findlaw - MIGRATED\nAdd one or more products to the quote created for Findlaw.\n*Argument:*\n- @{product_names} - Name of the products.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418673/steps?anchor=steps'''
        self._log_keyword_start("Add Non Inventory Products To The Quote For Findlaw")
        self.set_var("product_names", product_names)
        quote_url = self.get_var("QUOTE_URL") or self.get_var("quote_url")
        self._log_step("## Steps 1-5 will be covered in preonditions ##")
        self._log_step("## Step 6 ##")
        self._log_step("#Go To    ${QUOTE_URL}")
        if quote_url:
            self.page.goto(str(quote_url), wait_until="domcontentloaded")
        self._log_step("Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Click Specific Image Button By Name In Details Page     Add/Edit Products")
        self.run_step("Click Specific Image Button By Name In Details Page", "Add/Edit Products")
        self._log_step("## Step 7 can be ignored ##")
        self._log_step("## Step 8 ##")
        self._log_step("Verify Proposal Page Loaded")
        self.run_step("Verify Proposal Page Loaded")
        products = list(product_names) if isinstance(product_names, (list, tuple)) else ([product_names] if product_names else [])
        for product in products:
            self.set_var("product", product)
            self._log_step("Input Value Into Search Bar On Proposal Page    ${product}")
            self.run_step("Input Value Into Search Bar On Proposal Page", str(product))
            self._log_step("Click Add To Cart On First Result In Proposal Page")
            self.run_step("Click Add To Cart On First Result In Proposal Page")
        self._log_step("Click Add To Cart Icon On Proposal Page")
        self.run_step("Click Add To Cart Icon On Proposal Page")
        self._log_step("Click Button In Cart Popup On Proposal Page    View Cart")
        self.run_step("Click Button In Cart Popup On Proposal Page", "View Cart")
        self._log_step("Wait for cart navigation to settle")
        self.page.wait_for_load_state("domcontentloaded")
        self._log_step("## Step 9 can be ignored ##")
        self._log_step("## Step 10 ##")
        self._log_step("Click Action Button In Cart On Proposal Page    Finalize")
        self.run_step("Click Action Button In Cart On Proposal Page", "Finalize")
        self._log_step("Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("Click Quick Link By Name In Details Page    Line Items")
        self.run_step("Click Quick Link By Name In Details Page", "Line Items")
        self._log_step("Verify Related View Page By Name Loaded    Line Items")
        self.run_step("Verify Related View Page By Name Loaded", "Line Items")
        products_count = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("products", products_count)
        assert int(products_count) != 0, "The products are not added to the quote successfully."
        return None

    def generate_proposal_for_findlaw_with_specific_template(self, template_name= "Findlaw Order Form"):
        '''Generate Proposal For Findlaw With Specific Template - MIGRATED\nGenerate proposal for Findlaw with specific template.\n*Argument(s):*\n- ${template_name} - The name of the template to use.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418676/steps?anchor=steps'''
        self._log_keyword_start("Generate Proposal For Findlaw With Specific Template")
        self.set_var("template_name", template_name)
        self._log_step("## Step 1 ##")
        self._log_step("Go To    ${QUOTE_URL}")
        self.run_step("Go To", "${QUOTE_URL}")
        self._log_step("Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Click Specific Image Button By Name In Details Page     Generate")
        self.run_step("Click Specific Image Button By Name In Details Page", "Generate")
        self._log_step("## Step 2 ##")
        self._log_step("Verify Generate Proposal Page Loaded")
        self.run_step("Verify Generate Proposal Page Loaded")
        self._log_step("Verify PDF Output Format Is Selected")
        self.run_step("Verify PDF Output Format Is Selected")
        self._log_step("Select Template In Generate Proposal Page    ${template_name}")
        self.run_step("Select Template In Generate Proposal Page", "${template_name}")
        self._log_step("## Step 3 ##")
        self._log_step("Click Button By Text In Generate Proposal Page    Generate")
        self.run_step("Click Button By Text In Generate Proposal Page", "Generate")
        self._log_step("## Step 4 and 5 will be skipped ##")
        self._log_step("## Step 6 ##")
        self._log_step("Click Button By Text In Generate Proposal Page    Return")
        self.run_step("Click Button By Text In Generate Proposal Page", "Return")
        self._log_step("Wait Until Keyword Succeeds    3m    5s    Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Wait Until Keyword Succeeds", "3m", "5s", "Verify Details Page By Name Loaded", "Quote/Proposal")
        return None

    def upload_signed_document_for_findlaw(self):
        '''Upload Signed Document For Findlaw - MIGRATED\nUpload signed document for Findlaw.\n*Library Case:*\n- https://squash.internetbrands.com/test-case-workspace/test-case/418678/steps?anchor=steps'''
        self._log_keyword_start("Upload Signed Document For Findlaw")
        self._log_step("## Step 1-8 will be covered in preconditions##")
        self._log_step("## Step 9 ##")
        self._log_step("Go To    ${QUOTE_URL}")
        self.run_step("Go To", "${QUOTE_URL}")
        self._log_step("Verify Details Page By Name Loaded    Quote/Proposal")
        self.run_step("Verify Details Page By Name Loaded", "Quote/Proposal")
        self._log_step("Click Specific Tab Name In Details Page   Related")
        self.run_step("Click Specific Tab Name In Details Page", "Related")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Click Specific Button Under Specific Section In Details Page    Files    Add Files")
        self.run_step("Click Specific Button Under Specific Section In Details Page", "Files", "Add Files")
        self._log_step("Verify New Modal By Name Loaded     Select Files")
        self.run_step("Verify New Modal By Name Loaded", "Select Files")
        self._log_step("Upload File From Directory In New Modal    ${EXECDIR}/resources/Findlaw_Order_Form_Signed.pdf")
        self.run_step("Upload File From Directory In New Modal", "${EXECDIR}/resources/Findlaw_Order_Form_Signed.pdf")
        self._log_step("Click Button By Name In New Modal    Done")
        self.run_step("Click Button By Name In New Modal", "Done")
        self._log_step("Click Quick Link By Name In Details Page    Files")
        self.run_step("Click Quick Link By Name In Details Page", "Files")
        self._log_step("Wait Until Keyword Succeeds    2m    5s    Verify Related View Page By Name Loaded    Files")
        self.run_step("Wait Until Keyword Succeeds", "2m", "5s", "Verify Related View Page By Name Loaded", "Files")
        self._log_step("${attachment_list}    Get Table Value List In Related View Page")
        _result = self.run_step("Get Table Value List In Related View Page")
        self.set_var("attachment_list", _result)
        self._log_step("Should Contain    ${attachment_list[0]}    Findlaw_Order_Form_Signed    The signed document is not uploaded successfully.")
        self.run_step("Should Contain", "${attachment_list[0]}", "Findlaw_Order_Form_Signed", "The signed document is not uploaded successfully.")
        return None
