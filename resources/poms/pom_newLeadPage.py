from library.robot_resource_base import RobotResourceBase


class PomNewLeadPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_leadEditPageForm = "css=form#editPage"
        self._variables["loc_leadEditPageForm"] = self.__loc_leadEditPageForm
        self.__loc_newLead_saveButton = "xpath=//td[@id='bottomButtonRow']/input[@name='save']"
        self._variables["loc_newLead_saveButton"] = self.__loc_newLead_saveButton
        self.__loc_companyTextField = "xpath=//input[@id='lea3']"
        self._variables["loc_companyTextField"] = self.__loc_companyTextField
        self.__loc_fNameTextField = "xpath=//input[@id='name_firstlea2']"
        self._variables["loc_fNameTextField"] = self.__loc_fNameTextField
        self.__loc_lNameTextField = "xpath=//input[@id='name_lastlea2']"
        self._variables["loc_lNameTextField"] = self.__loc_lNameTextField
        self.__loc_phoneTextField = "xpath=//input[@id='lea8']"
        self._variables["loc_phoneTextField"] = self.__loc_phoneTextField
        self.__loc_brandDropDown = "xpath=//select[@id='00NF000000CiMl4']"
        self._variables["loc_brandDropDown"] = self.__loc_brandDropDown
        self.__loc_leadSourceDropDown = "xpath=//td[./label[contains(text(),'Lead Source')]]/following-sibling::td//select"
        self._variables["loc_leadSourceDropDown"] = self.__loc_leadSourceDropDown
        self.__loc_otherLeadSourceTextField = "xpath=//input[@id='00NF000000CxBPf']"
        self._variables["loc_otherLeadSourceTextField"] = self.__loc_otherLeadSourceTextField
        self.__loc_leadStatusDropDown = "xpath=//select[@id='lea13']"
        self._variables["loc_leadStatusDropDown"] = self.__loc_leadStatusDropDown
        self.__loc_emailTextField = "xpath=//input[@id='lea11']"
        self._variables["loc_emailTextField"] = self.__loc_emailTextField
        self.__loc_campaignTextField = "xpath=//input[@id='lea20']"
        self._variables["loc_campaignTextField"] = self.__loc_campaignTextField
        self.__loc_primaryCampaignTextField = "xpath=//tr[./td/label[text()='Primary Campaign']]//span/input"
        self._variables["loc_primaryCampaignTextField"] = self.__loc_primaryCampaignTextField
        self.__loc_expertiseField = "xpath=//select[contains(@title, 'Expertise')]"
        self._variables["loc_expertiseField"] = self.__loc_expertiseField
        self.__loc_marketField = "xpath=//select[contains(@title, 'Market')]"
        self._variables["loc_marketField"] = self.__loc_marketField
        self.__loc_expertiseRightArrow = "xpath=//tr[@class='multiSelectPicklistRow'][.//select[contains(@title, 'Expertise')]]//a[@title='Add']"
        self._variables["loc_expertiseRightArrow"] = self.__loc_expertiseRightArrow
        self.__loc_marketRightArrow = "xpath=//tr[@class='multiSelectPicklistRow'][.//select[contains(@title, 'Market')]]//a[@title='Add']"
        self._variables["loc_marketRightArrow"] = self.__loc_marketRightArrow
        self.__loc_streetTextField = "xpath=//textarea[@id='lea16street']"
        self._variables["loc_streetTextField"] = self.__loc_streetTextField
        self.__loc_cityTextField = "xpath=//input[@id='lea16city']"
        self._variables["loc_cityTextField"] = self.__loc_cityTextField
        self.__loc_stateTextField = "xpath=//input[@id='lea16state']"
        self._variables["loc_stateTextField"] = self.__loc_stateTextField
        self.__loc_zipCodeTextField = "xpath=//input[@id='lea16zip']"
        self._variables["loc_zipCodeTextField"] = self.__loc_zipCodeTextField
        self.__loc_countryTextField = "xpath=//input[@id='lea16country']"
        self._variables["loc_countryTextField"] = self.__loc_countryTextField
        self.__loc_partnerLookupIcon = "xpath=//a[contains(@title, 'Partner Lookup')]"
        self._variables["loc_partnerLookupIcon"] = self.__loc_partnerLookupIcon
        self.__loc_partnerFrame = "css=frame#resultsFrame"
        self._variables["loc_partnerFrame"] = self.__loc_partnerFrame
        self.__loc_partnerFirstLookupName = "css=tr.dataRow>th>a"
        self._variables["loc_partnerFirstLookupName"] = self.__loc_partnerFirstLookupName
        self.__loc_partnerTextField = "xpath=//span[./a[contains(@title, 'Partner Lookup')]]/input"
        self._variables["loc_partnerTextField"] = self.__loc_partnerTextField
        self.__loc_dropdown_recordType_pNewLead = "css=#p3"
        self._variables["loc_dropdown_recordType_pNewLead"] = self.__loc_dropdown_recordType_pNewLead
        self.__loc_btn_continue_pNewLead = "xpath=//input[@title='Continue']"
        self._variables["loc_btn_continue_pNewLead"] = self.__loc_btn_continue_pNewLead
        self.__loc_dropdown_industry_pNewLead = "css=select#lea6"
        self._variables["loc_dropdown_industry_pNewLead"] = self.__loc_dropdown_industry_pNewLead
        self.__loc_dropdown_leadSourceDetail_pNewLead = "xpath=//td[./label[contains(text(),'Lead Source Detail')]]/following-sibling::td//select"
        self._variables["loc_dropdown_leadSourceDetail_pNewLead"] = self.__loc_dropdown_leadSourceDetail_pNewLead

    def verify_new_lead_page_loaded(self):
        '''Verify New Lead Page Loaded - MIGRATED\nVerifies the New Lead Page loaded.'''
        self._log_keyword_start("Verify New Lead Page Loaded")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    element should be visible    ${loc_leadEditPageForm}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "element should be visible", "${loc_leadEditPageForm}")
        return None

    def input_company_in_lead_information(self, company= None):
        '''Input Company In Lead Information - MIGRATED\nInputs the given company in the Company field.\nArguments:\n| ${company} | Company to be entered in Company field |'''
        self._log_keyword_start("Input Company In Lead Information")
        self.set_var("company", company)
        self._log_step("wait until element is visible    ${loc_companyTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_companyTextField}", "${WAIT}")
        self._log_step("input text    ${loc_companyTextField}    ${company}")
        self.run_step("input text", "${loc_companyTextField}", "${company}")
        return None

    def input_first_name_in_lead_information(self, firstname= None):
        '''Input First Name In Lead Information - MIGRATED\nInputs the given first name in the First Name field.\nArguments:\n| ${firstName} | First name to be entered in First Name field |'''
        self._log_keyword_start("Input First Name In Lead Information")
        self.set_var("firstname", firstname)
        self._log_step("wait until element is visible    ${loc_fNameTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_fNameTextField}", "${WAIT}")
        self._log_step("input text    ${loc_fNameTextField}    ${firstName}")
        self.run_step("input text", "${loc_fNameTextField}", "${firstName}")
        return None

    def input_last_name_in_lead_information(self, lastname= None):
        '''Input Last Name In Lead Information - MIGRATED\nInputs the given last name in the Last Name field.\nArguments:\n| ${lastName} | Last name to be entered in Last Name field |'''
        self._log_keyword_start("Input Last Name In Lead Information")
        self.set_var("lastname", lastname)
        self._log_step("wait until element is visible    ${loc_lNameTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_lNameTextField}", "${WAIT}")
        self._log_step("input text    ${loc_lNameTextField}    ${lastName}")
        self.run_step("input text", "${loc_lNameTextField}", "${lastName}")
        return None

    def input_phone_in_lead_information(self, phone= None):
        '''Input Phone In Lead Information - MIGRATED\nInputs the given phone in the Phone field.\nArguments:\n| ${phone} | Phone number to be entered in Phone field |'''
        self._log_keyword_start("Input Phone In Lead Information")
        self.set_var("phone", phone)
        self._log_step("wait until element is visible    ${loc_phoneTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_phoneTextField}", "${WAIT}")
        self._log_step("input text    ${loc_phoneTextField}    ${phone}")
        self.run_step("input text", "${loc_phoneTextField}", "${phone}")
        return None

    def select_brand_dropdown_option_in_lead_information(self, brand= None):
        '''Select Brand Dropdown Option In Lead Information - MIGRATED\nSelects the given brand in the Brand dropdown.\nArguments:\n| ${brand} | Brand to be selected in Brand dropdown |'''
        self._log_keyword_start("Select Brand Dropdown Option In Lead Information")
        self.set_var("brand", brand)
        self._log_step("wait until element is visible    ${loc_brandDropDown}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_brandDropDown}", "${WAIT}")
        self._log_step("click element    ${loc_brandDropDown}")
        self.run_step("click element", "${loc_brandDropDown}")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    select from list by Value    ${loc_brandDropDown}    ${brand}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "select from list by Value", "${loc_brandDropDown}", "${brand}")
        return None

    def select_lead_source_dropdown_option_in_lead_information(self, leadsource= None):
        '''Select Lead Source Dropdown Option In Lead Information - MIGRATED\nSelects the given lead source in the Lead Source dropdown.\nArguments:\n| ${leadSource} | Lead Source to be selected in Lead Source dropdown |'''
        self._log_keyword_start("Select Lead Source Dropdown Option In Lead Information")
        self.set_var("leadsource", leadsource)
        self._log_step("wait until element is visible    ${loc_leadSourceDropDown}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_leadSourceDropDown}", "${WAIT}")
        self._log_step("click element    ${loc_leadSourceDropDown}")
        self.run_step("click element", "${loc_leadSourceDropDown}")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    select from list by Value    ${loc_leadSourceDropDown}    ${leadSource}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "select from list by Value", "${loc_leadSourceDropDown}", "${leadSource}")
        return None

    def input_other_lead_source_in_lead_information(self, otherleadsource= None):
        '''Input Other Lead Source In Lead Information - MIGRATED\nInputs the given other lead source in the Other Lead Source field.\nArguments:\n| ${otherLeadSource} | Other Lead Source to be entered in Other Lead Source Field |'''
        self._log_keyword_start("Input Other Lead Source In Lead Information")
        self.set_var("otherleadsource", otherleadsource)
        self._log_step("wait until element is visible    ${loc_otherLeadSourceTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_otherLeadSourceTextField}", "${WAIT}")
        self._log_step("input text    ${loc_otherLeadSourceTextField}    ${otherLeadSource}")
        self.run_step("input text", "${loc_otherLeadSourceTextField}", "${otherLeadSource}")
        return None

    def input_email_in_lead_information(self, email= None):
        '''Input Email In Lead Information - MIGRATED\nInputs the given email in the Email field.\nArguments:\n| ${email} | Email to be entered in Email Field |'''
        self._log_keyword_start("Input Email In Lead Information")
        self.set_var("email", email)
        self._log_step("wait until element is visible    ${loc_emailTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_emailTextField}", "${WAIT}")
        self._log_step("input text    ${loc_emailTextField}    ${email}")
        self.run_step("input text", "${loc_emailTextField}", "${email}")
        return None

    def input_campaign_in_lead_information(self, campaign= None):
        '''Input Campaign In Lead Information - MIGRATED\nInputs the given campaign in the Campaign field.\nArguments:\n| ${campaign} | Campaign to be entered in Campaign Field |'''
        self._log_keyword_start("Input Campaign In Lead Information")
        self.set_var("campaign", campaign)
        self._log_step("wait until element is visible    ${loc_campaignTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_campaignTextField}", "${WAIT}")
        self._log_step("input text    ${loc_campaignTextField}    ${campaign}")
        self.run_step("input text", "${loc_campaignTextField}", "${campaign}")
        return None

    def input_primary_campaign_in_lead_information(self, primarycampaign= None):
        '''Input Primary Campaign In Lead Information - MIGRATED\nInputs the given primary campaign in the Primary Campaign field.\nArguments:\n| ${primaryCampaign} | Primary Campaign to be entered in Primary Campaign Field |'''
        self._log_keyword_start("Input Primary Campaign In Lead Information")
        self.set_var("primarycampaign", primarycampaign)
        self._log_step("wait until element is visible    ${loc_primaryCampaignTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_primaryCampaignTextField}", "${WAIT}")
        self._log_step("input text    ${loc_primaryCampaignTextField}    ${primaryCampaign}")
        self.run_step("input text", "${loc_primaryCampaignTextField}", "${primaryCampaign}")
        return None

    def input_street_in_address_information(self, street= None):
        '''Input Street In Address Information - MIGRATED\nInputs the given street in the Street field.\nArguments:\n| ${street} | Street to be entered in Street Field |'''
        self._log_keyword_start("Input Street In Address Information")
        self.set_var("street", street)
        self._log_step("wait until element is visible    ${loc_streetTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_streetTextField}", "${WAIT}")
        self._log_step("input text    ${loc_streetTextField}    ${street}")
        self.run_step("input text", "${loc_streetTextField}", "${street}")
        return None

    def input_city_in_address_information(self, city= None):
        '''Input City In Address Information - MIGRATED\nInputs the given city in the City field.\nArguments:\n| ${city} | City to be entered in City Field |'''
        self._log_keyword_start("Input City In Address Information")
        self.set_var("city", city)
        self._log_step("wait until element is visible    ${loc_cityTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_cityTextField}", "${WAIT}")
        self._log_step("input text    ${loc_cityTextField}    ${city}")
        self.run_step("input text", "${loc_cityTextField}", "${city}")
        return None

    def input_state_in_address_information(self, state= None):
        '''Input State In Address Information - MIGRATED\nInputs the given state in the State field.\nArguments:\n| ${state} | State to be entered in State Field |'''
        self._log_keyword_start("Input State In Address Information")
        self.set_var("state", state)
        self._log_step("wait until element is visible    ${loc_stateTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_stateTextField}", "${WAIT}")
        self._log_step("input text    ${loc_stateTextField}    ${state}")
        self.run_step("input text", "${loc_stateTextField}", "${state}")
        return None

    def input_zip_in_address_information(self, zip= None):
        '''Input Zip In Address Information - MIGRATED\nInputs the given zip in the Zip Code field.\nArguments:\n| ${zip} | Zip to be entered in Zip Code Field |'''
        self._log_keyword_start("Input Zip In Address Information")
        self.set_var("zip", zip)
        self._log_step("wait until element is visible    ${loc_zipCodeTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_zipCodeTextField}", "${WAIT}")
        self._log_step("input text    ${loc_zipCodeTextField}    ${zip}")
        self.run_step("input text", "${loc_zipCodeTextField}", "${zip}")
        return None

    def input_country_in_address_information(self, country= None):
        '''Input Country In Address Information - MIGRATED\nInputs the given country in the Country field.\nArguments:\n| ${country} | Country to be entered in Country Field |'''
        self._log_keyword_start("Input Country In Address Information")
        self.set_var("country", country)
        self._log_step("wait until element is visible    ${loc_countryTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_countryTextField}", "${WAIT}")
        self._log_step("input text    ${loc_countryTextField}    ${country}")
        self.run_step("input text", "${loc_countryTextField}", "${country}")
        return None

    def click_new_lead_save_button(self):
        '''Click New Lead Save Button - MIGRATED\nClicks on the Save button in New Lead page.'''
        self._log_keyword_start("Click New Lead Save Button")
        self._log_step("wait until element is visible    ${loc_newLead_saveButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_newLead_saveButton}", "${WAIT}")
        self._log_step("click element    ${loc_newLead_saveButton}")
        self.run_step("click element", "${loc_newLead_saveButton}")
        return None

    def fill_out_and_submit_new_lead_form(self, informationdict= None):
        '''Fill Out And Submit New Lead Form - MIGRATED\nFills out the new lead form and submits it to create the new lead.\nArguments:\n| &{informationDict} | Dictionary containing all the necessary arguments for all fields |'''
        self._log_keyword_start("Fill Out And Submit New Lead Form")
        self.set_var("informationdict", informationdict)
        self._log_step("Input Company In Lead Information    ${informationDict['Company']}")
        self.run_step("Input Company In Lead Information", "${informationDict['Company']}")
        self._log_step("Input First Name In Lead Information    ${informationDict['First Name']}")
        self.run_step("Input First Name In Lead Information", "${informationDict['First Name']}")
        self._log_step("Input Last Name In Lead Information    ${informationDict['Last Name']}")
        self.run_step("Input Last Name In Lead Information", "${informationDict['Last Name']}")
        self._log_step("Input Phone In Lead Information    ${informationDict['Phone']}")
        self.run_step("Input Phone In Lead Information", "${informationDict['Phone']}")
        self._log_step("Select Brand Dropdown Option In Lead Information    ${informationDict['Brand']}")
        self.run_step("Select Brand Dropdown Option In Lead Information", "${informationDict['Brand']}")
        self._log_step("Select Lead Source Dropdown Option In Lead Information    ${informationDict['Lead Source']}")
        self.run_step("Select Lead Source Dropdown Option In Lead Information", "${informationDict['Lead Source']}")
        self._log_step("Input Other Lead Source In Lead Information    ${informationDict['Lead Source']}")
        self.run_step("Input Other Lead Source In Lead Information", "${informationDict['Lead Source']}")
        self._log_step("Input Email In Lead Information    ${informationDict['Email']}")
        self.run_step("Input Email In Lead Information", "${informationDict['Email']}")
        self._log_step("Input Campaign In Lead Information    ${informationDict['Campaign']}")
        self.run_step("Input Campaign In Lead Information", "${informationDict['Campaign']}")
        self._log_step("Input Primary Campaign In Lead Information    ${informationDict['Campaign']}")
        self.run_step("Input Primary Campaign In Lead Information", "${informationDict['Campaign']}")
        self._log_step("Enter Partner In Lead Information    ${informationDict['Partner']}")
        self.run_step("Enter Partner In Lead Information", "${informationDict['Partner']}")
        self._log_step("Input Street In Address Information    ${informationDict['Street']}")
        self.run_step("Input Street In Address Information", "${informationDict['Street']}")
        self._log_step("Input City In Address Information    ${informationDict['City']}")
        self.run_step("Input City In Address Information", "${informationDict['City']}")
        self._log_step("Input State In Address Information    ${informationDict['State']}")
        self.run_step("Input State In Address Information", "${informationDict['State']}")
        self._log_step("Input Zip In Address Information    ${informationDict['Zip']}")
        self.run_step("Input Zip In Address Information", "${informationDict['Zip']}")
        self._log_step("Input Country In Address Information    ${informationDict['Country']}")
        self.run_step("Input Country In Address Information", "${informationDict['Country']}")
        self._log_step("Click New Lead Save Button")
        self.run_step("Click New Lead Save Button")
        self._log_step("sleep    10s    # Allow time for lead to get created")
        self.run_step("sleep", "10s", "# Allow time for lead to get created")
        return None

    def select_partner_in_lead_information(self):
        '''Select Partner In Lead Information - MIGRATED\nOpens and selects the first lookup name in the Partner lookup window'''
        self._log_keyword_start("Select Partner In Lead Information")
        self._log_step("Wait Until Element Is Visible    ${loc_partnerLookupIcon}")
        self.run_step("Wait Until Element Is Visible", "${loc_partnerLookupIcon}")
        self._log_step("Click Element    ${loc_partnerLookupIcon}")
        self.run_step("Click Element", "${loc_partnerLookupIcon}")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    Switch Window    new")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "Switch Window", "new")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    Select Frame    ${loc_partnerFrame}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "Select Frame", "${loc_partnerFrame}")
        self._log_step("Wait Until Element Is Visible    ${loc_partnerFirstLookupName}")
        self.run_step("Wait Until Element Is Visible", "${loc_partnerFirstLookupName}")
        self._log_step("Click Element    ${loc_partnerFirstLookupName}")
        self.run_step("Click Element", "${loc_partnerFirstLookupName}")
        self._log_step("Switch Window    main")
        self.run_step("Switch Window", "main")
        return None

    def enter_partner_in_lead_information(self, partner= None):
        '''Enter Partner In Lead Information - MIGRATED\nInputs the given country in the Partner field.\nArguments:\n| ${partner} | Partner to be entered in Partner Field |'''
        self._log_keyword_start("Enter Partner In Lead Information")
        self.set_var("partner", partner)
        self._log_step("wait until element is visible    ${loc_partnerTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_partnerTextField}", "${WAIT}")
        self._log_step("input text    ${loc_partnerTextField}    ${partner}")
        self.run_step("input text", "${loc_partnerTextField}", "${partner}")
        return None

    def fill_out_and_submit_new_lead_form_for_df(self, informationdict= None):
        '''Fill Out And Submit New Lead Form For DF - MIGRATED\nFills out the new lead form for demandforce new lead\nArguments:\n- &{informationDict} - Dictionary containing all the necessary arguments for all fields'''
        self._log_keyword_start("Fill Out And Submit New Lead Form For DF")
        self.set_var("informationdict", informationdict)
        self._log_step("Input Company In Lead Information    ${informationDict['Company']}")
        self.run_step("Input Company In Lead Information", "${informationDict['Company']}")
        self._log_step("Input First Name In Lead Information    ${informationDict['First Name']}")
        self.run_step("Input First Name In Lead Information", "${informationDict['First Name']}")
        self._log_step("Input Last Name In Lead Information    ${informationDict['Last Name']}")
        self.run_step("Input Last Name In Lead Information", "${informationDict['Last Name']}")
        self._log_step("Select Industry On New Lead Page    ${informationDict['industry']}")
        self.run_step("Select Industry On New Lead Page", "${informationDict['industry']}")
        self._log_step("Select Lead Source Dropdown Option In Lead Information    ${informationDict['Lead Source']}")
        self.run_step("Select Lead Source Dropdown Option In Lead Information", "${informationDict['Lead Source']}")
        self._log_step("Select Lead Source Detail Option On New Lead Page    1")
        self.run_step("Select Lead Source Detail Option On New Lead Page", "1")
        self._log_step("Click New Lead Save Button")
        self.run_step("Click New Lead Save Button")
        self._log_step("sleep    10s    #wait for lead info to submit")
        self.run_step("sleep", "10s", "#wait for lead info to submit")
        self._log_step("# There's currently no specialty name or management system for any industry on staging skipping these steps for now")
        return None

    def select_record_type_on_new_lead_page(self, type= None):
        '''Select Record Type On New Lead Page - MIGRATED\nSelects record type on new leads page\nArguments:\n- ${type} - Record type to select'''
        self._log_keyword_start("Select Record Type On New Lead Page")
        self.set_var("type", type)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_recordType_pNewLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_recordType_pNewLead}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_recordType_pNewLead}    ${type}")
        self.run_step("Select From List", "${loc_dropdown_recordType_pNewLead}", "${type}")
        return None

    def click_continue_on_new_lead_page(self):
        '''Click Continue On New Lead Page - MIGRATED\nClicks continue button on new lead page'''
        self._log_keyword_start("Click Continue On New Lead Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_continue_pNewLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_continue_pNewLead}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_continue_pNewLead}")
        self.run_step("Click Element", "${loc_btn_continue_pNewLead}")
        return None

    def select_industry_on_new_lead_page(self, industry= None):
        '''Select Industry On New Lead Page - MIGRATED\nSelects industry on new lead page\n*Argument:*\n- ${industry} - Industry to select'''
        self._log_keyword_start("Select Industry On New Lead Page")
        self.set_var("industry", industry)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_industry_pNewLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_industry_pNewLead}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_industry_pNewLead}    ${industry}")
        self.run_step("Select From List", "${loc_dropdown_industry_pNewLead}", "${industry}")
        return None

    def select_lead_source_detail_option_on_new_lead_page(self, detail= None):
        '''Select Lead Source Detail Option On New Lead Page - MIGRATED\nSelects lead source detail option on new lead page\n*Argument:*\n- ${detail} - Detail should be displayed or not'''
        self._log_keyword_start("Select Lead Source Detail Option On New Lead Page")
        self.set_var("detail", detail)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_leadSourceDetail_pNewLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_leadSourceDetail_pNewLead}", "${WAIT}")
        self._log_step("Select From List By Index    ${loc_dropdown_leadSourceDetail_pNewLead}    ${detail}")
        self.run_step("Select From List By Index", "${loc_dropdown_leadSourceDetail_pNewLead}", "${detail}")
        return None
