from library.robot_resource_base import RobotResourceBase


class PomOnboardingInformationPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_addAttributesHeader = "xpath=//h2[text()='Add Attributes Page']"
        self._variables["loc_addAttributesHeader"] = self.__loc_addAttributesHeader
        self.__loc_saveButtonOnboardingPage = "xpath=//input[@value='Save']"
        self._variables["loc_saveButtonOnboardingPage"] = self.__loc_saveButtonOnboardingPage
        self.__loc_cancelButtonOnboardingPage = "xpath=//input[@value='Cancel']"
        self._variables["loc_cancelButtonOnboardingPage"] = self.__loc_cancelButtonOnboardingPage
        self.__loc_skinId = "xpath=//div[@class='pbSubsection']//tr/th[contains(.,'Skin Id')]/following-sibling::td[1]//select"
        self._variables["loc_skinId"] = self.__loc_skinId
        self.__loc_requestedDomain = "xpath=(//div[@class='pbSubsection']//tr/th[contains(.,'Requested Domain')]/following-sibling::td[1]//input)    ### Note: there are 2 of these!"
        self._variables["loc_requestedDomain"] = self.__loc_requestedDomain
        self.__loc_domainRegYears = "xpath=(//div[@class='pbSubsection']//tr/th[contains(.,'Domain Registration Years')]/following-sibling::td[1]//input)    ### Note: there are 2 of these!"
        self._variables["loc_domainRegYears"] = self.__loc_domainRegYears
        self.__loc_domainRequest = "xpath=(//div[@class='pbSubsection']//tr/th[contains(.,'Domain Request')]/following-sibling::td[1]//select)    ### Note: there are 2 of these!"
        self._variables["loc_domainRequest"] = self.__loc_domainRequest

    def verify_onboarding_information_page_loaded(self):
        '''Verify Onboarding Information Page Loaded - MIGRATED\nVerify Onboarding Information Page Loaded'''
        self._log_keyword_start("Verify Onboarding Information Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_addAttributesHeader}")
        self.run_step("Wait Until Element Is Visible", "${loc_addAttributesHeader}")
        return None

    def click_onboarding_save_button(self):
        '''Click Onboarding Save Button - MIGRATED\nClick Save Button on Onboarding Information Page'''
        self._log_keyword_start("Click Onboarding Save Button")
        self._log_step("Wait Until Element Is Visible    ${loc_saveButtonOnboardingPage}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_saveButtonOnboardingPage}", "${WAIT}")
        self._log_step("Click Element    ${loc_saveButtonOnboardingPage}")
        self.run_step("Click Element", "${loc_saveButtonOnboardingPage}")
        return None

    def click_onboarding_cancel_button(self):
        '''Click Onboarding Cancel Button - MIGRATED\nClick Save Button on Onboarding Information Page'''
        self._log_keyword_start("Click Onboarding Cancel Button")
        self._log_step("Wait Until Element Is Visible    ${loc_cancelButtonOnboardingPage}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_cancelButtonOnboardingPage}", "${WAIT}")
        self._log_step("Click Element    ${loc_cancelButtonOnboardingPage}")
        self.run_step("Click Element", "${loc_cancelButtonOnboardingPage}")
        return None

    def fill_out_onboarding_information_form(self, skinid= None, requesteddomain= None):
        '''Fill Out Onboarding Information Form - MIGRATED\nFill Out Onboarding Information Form. Skin is picked randomly. Use arguments for Requested Domain'''
        self._log_keyword_start("Fill Out Onboarding Information Form")
        self.set_var("skinid", skinid)
        self.set_var("requesteddomain", requesteddomain)
        self._log_step("# choose random skin")
        self._log_step("select from list by Value    ${loc_skinId}    ${skinId}")
        self.run_step("select from list by Value", "${loc_skinId}", "${skinId}")
        self._log_step("Input Text    ${loc_requestedDomain}\\[1]    ${requestedDomain}")
        self.run_step("Input Text", "${loc_requestedDomain}\\[1]", "${requestedDomain}")
        self._log_step("Input Text    ${loc_requestedDomain}\\[2]    ${requestedDomain}")
        self.run_step("Input Text", "${loc_requestedDomain}\\[2]", "${requestedDomain}")
        return None

    def verify_data_on_onboarding_information_matches_expected_values(self, requested_domain= None, domain_reg_years= None, domain_request= None):
        '''Verify Data On Onboarding Information Matches Expected Values - MIGRATED\nVerify Data On Onboarding Information Matches Expected Values'''
        self._log_keyword_start("Verify Data On Onboarding Information Matches Expected Values")
        self.set_var("requested_domain", requested_domain)
        self.set_var("domain_reg_years", domain_reg_years)
        self.set_var("domain_request", domain_request)
        self._log_step("${reqdomain1 shown} =    Get Element Attribute    ${loc_requestedDomain}\\[1]    value")
        _result = self.run_step("Get Element Attribute", "${loc_requestedDomain}\\[1]", "value")
        self.set_var("reqdomain1 shown", _result)
        self._log_step("Should Be Equal    ${reqdomain1 shown}    dgtest.com")
        self.run_step("Should Be Equal", "${reqdomain1 shown}", "dgtest.com")
        self._log_step("${reqdomain2 shown} =    Get Element Attribute    ${loc_requestedDomain}\\[2]    value")
        _result = self.run_step("Get Element Attribute", "${loc_requestedDomain}\\[2]", "value")
        self.set_var("reqdomain2 shown", _result)
        self._log_step("Should Be Equal    ${reqdomain2 shown}    dgtest.com")
        self.run_step("Should Be Equal", "${reqdomain2 shown}", "dgtest.com")
        self._log_step("${domainRegYears1 shown} =    Get Element Attribute    ${loc_domainRegYears}\\[1]    value")
        _result = self.run_step("Get Element Attribute", "${loc_domainRegYears}\\[1]", "value")
        self.set_var("domainRegYears1 shown", _result)
        self._log_step("Should Be Equal    ${domainRegYears1 shown}    10")
        self.run_step("Should Be Equal", "${domainRegYears1 shown}", "10")
        self._log_step("${domainRegYears2 shown} =    Get Element Attribute    ${loc_domainRegYears}\\[2]    value")
        _result = self.run_step("Get Element Attribute", "${loc_domainRegYears}\\[2]", "value")
        self.set_var("domainRegYears2 shown", _result)
        self._log_step("Should Be Equal    ${domainRegYears2 shown}    10")
        self.run_step("Should Be Equal", "${domainRegYears2 shown}", "10")
        self._log_step("${domain request1 shown} =    Get selected List Value    ${loc_domainRequest}\\[1]")
        _result = self.run_step("Get selected List Value", "${loc_domainRequest}\\[1]")
        self.set_var("domain request1 shown", _result)
        self._log_step("Should Be Equal    ${domain request1 shown}    Temporary")
        self.run_step("Should Be Equal", "${domain request1 shown}", "Temporary")
        self._log_step("${domain request2 shown} =    Get selected List Value    ${loc_domainRequest}\\[2]")
        _result = self.run_step("Get selected List Value", "${loc_domainRequest}\\[2]")
        self.set_var("domain request2 shown", _result)
        self._log_step("Should Be Equal    ${domain request2 shown}    Temporary")
        self.run_step("Should Be Equal", "${domain request2 shown}", "Temporary")
        return None
