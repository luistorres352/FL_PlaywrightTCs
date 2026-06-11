from library.robot_resource_base import RobotResourceBase


class PomOpportunitiesDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_btn_opportunitiesEdit_pOpportunitiesDetail = "xpath=//*[contains(@class,'slds-button-group-list')]//button[contains(.,'Edit')]"
        self._variables["loc_btn_opportunitiesEdit_pOpportunitiesDetail"] = self.__loc_btn_opportunitiesEdit_pOpportunitiesDetail
        self.__loc_opportunityAddProducts = "xpath=//div[@class='opportunityBlock']//b[contains(., 'Add Products') or contains(., 'Add Bundle')]"
        self._variables["loc_opportunityAddProducts"] = self.__loc_opportunityAddProducts
        self.__loc_opportunityDetailHeader = "xpath=//h2[@class='mainTitle' and text()='Opportunity Detail']"
        self._variables["loc_opportunityDetailHeader"] = self.__loc_opportunityDetailHeader
        self.__locTemplate_link_orderName_pOpportunitiesDetail = "xpath=//div[contains(@class,'bPageBlock') and .//img[@title='Order']]//th/a[text()='NAME']    # Replace NAME with a matching orde name"
        self._variables["locTemplate_link_orderName_pOpportunitiesDetail"] = self.__locTemplate_link_orderName_pOpportunitiesDetail
        self.__loc_link_ordersNav_pOpportunitiesDetail = "xpath=//a/span[@class='listTitle' and text()='Orders']"
        self._variables["loc_link_ordersNav_pOpportunitiesDetail"] = self.__loc_link_ordersNav_pOpportunitiesDetail
        self.__loc_detailListIframe = "css=.detailList iframe"
        self._variables["loc_detailListIframe"] = self.__loc_detailListIframe
        self.__loc_opportunityAddOnboardingInformation = "xpath=//td[@id='topButtonRow']/input[@name='onboarding_information']"
        self._variables["loc_opportunityAddOnboardingInformation"] = self.__loc_opportunityAddOnboardingInformation
        self.__loc_opportunityOwnerChange = "css=#opp1_ileinner > a"
        self._variables["loc_opportunityOwnerChange"] = self.__loc_opportunityOwnerChange
        self.__loc_btn_onboardingInformation_pOpportunitiesDetail = "xpath=//input[contains(@value,'Onboarding Information')]"
        self._variables["loc_btn_onboardingInformation_pOpportunitiesDetail"] = self.__loc_btn_onboardingInformation_pOpportunitiesDetail
        self.__loc_link_orderName_pOpportunityDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Orders')]]//th[contains(@class,'dataCell')]/a"
        self._variables["loc_link_orderName_pOpportunityDetail"] = self.__loc_link_orderName_pOpportunityDetail
        self.__loc_newOpportunitiesButton = "xpath=//input[@name='new']"
        self._variables["loc_newOpportunitiesButton"] = self.__loc_newOpportunitiesButton
        self.__loc_opportunityNameLink = "xpath=//th[@scope='row']/a[text()='NAME']    # Replace NAME with the matching Opportunity Name."
        self._variables["loc_opportunityNameLink"] = self.__loc_opportunityNameLink
        self.__loc_text_header_pOpportunities = "xpath=//h2[contains(text(),'Opportunity Detail')]"
        self._variables["loc_text_header_pOpportunities"] = self.__loc_text_header_pOpportunities
        self.__locTemplate_btn_action_pOpportunityDetail = "xpath=//td[@id='topButtonRow']//input[contains(@value,'__TEXT__')]"
        self._variables["locTemplate_btn_action_pOpportunityDetail"] = self.__locTemplate_btn_action_pOpportunityDetail

    def verify_opportunity_detail_page_loaded(self):
        '''Verify Opportunity Detail Page Loaded - MIGRATED\nVerifies the Opportunity Detail page is loaded.'''
        self._log_keyword_start("Verify Opportunity Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_opportunityDetailHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_opportunityDetailHeader}", "${WAIT}")
        return None

    def click_opportunity_edit_btn_on_opportunities_detail_page(self):
        '''Click Opportunity Edit Btn On Opportunities Detail Page - MIGRATED'''
        self._log_keyword_start("Click Opportunity Edit Btn On Opportunities Detail Page")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${loc_btn_opportunitiesEdit_pOpportunitiesDetail}    ${WAIT}")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_btn_opportunitiesEdit_pOpportunitiesDetail}", "${WAIT}")
        try:
            btn = self.page.locator(self.__loc_btn_opportunitiesEdit_pOpportunitiesDetail).first
            btn.scroll_into_view_if_needed(timeout=5000)
            try:
                btn.click(timeout=5000)
            except Exception:
                btn.click(force=True, timeout=5000)
            return None
        except Exception:
            pass
        locator = str(self.__loc_btn_opportunitiesEdit_pOpportunitiesDetail).replace("xpath=", "", 1)
        self._log_step("Execute Javascript    var element = document.evaluate(\"${locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if (element) { element.click(); }")
        self.run_step("Execute Javascript", f"var element = document.evaluate(\"{locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if (element) {{ element.click(); }}")
        return None

    def click_add_products_btn_on_opportunities_detail_page(self):
        '''Click Add Products Btn On Opportunities Detail Page - MIGRATED\nClicks the "Add Products" button in the Opportunity Detail section.'''
        self._log_keyword_start("Click Add Products Btn On Opportunities Detail Page")
        self._log_step("select frame    ${loc_detailListIframe}")
        self.run_step("select frame", "${loc_detailListIframe}")
        self._log_step("Wait Until Element Is Visible    ${loc_opportunityAddProducts}")
        self.run_step("Wait Until Element Is Visible", "${loc_opportunityAddProducts}")
        self._log_step("${locator}=    Remove String    ${loc_opportunityAddProducts}    xpath=")
        _result = self.run_step("Remove String", "${loc_opportunityAddProducts}", "xpath=")
        self.set_var("locator", _result)
        self._log_step("Comment    Execute Javascript    var element = document.evaluate(\"${locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; element.click();    # Issues with clicking in Firefox")
        self.run_step("Comment", "Execute Javascript", "var element = document.evaluate(\"${locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; element.click();", "# Issues with clicking in Firefox")
        self._log_step("Click Element    ${loc_opportunityAddProducts}")
        self.run_step("Click Element", "${loc_opportunityAddProducts}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def click_order_link_on_opportunities_detail_page(self, ordername= None):
        '''Click Order Link On Opportunities Detail Page - MIGRATED\nClicks the matching Order Name in the Opportunity Detail page.\n*Argument(s):* ${orderName} - Matching string of the order name'''
        self._log_keyword_start("Click Order Link On Opportunities Detail Page")
        self.set_var("ordername", ordername)
        self._log_step("Wait Until Element Is Visible    ${loc_link_ordersNav_pOpportunitiesDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_ordersNav_pOpportunitiesDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_ordersNav_pOpportunitiesDetail}")
        self.run_step("Click Element", "${loc_link_ordersNav_pOpportunitiesDetail}")
        self._log_step("${locator}=    Replace String    ${locTemplate_link_orderName_pOpportunitiesDetail}    NAME    ${orderName}")
        _result = self.run_step("Replace String", "${locTemplate_link_orderName_pOpportunitiesDetail}", "NAME", "${orderName}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_opportunity_add_onboarding_information_button(self):
        '''Click Opportunity Add Onboarding Information Button - MIGRATED\nClicks the "Add Onboarding Information" button in the Opportunity Detail section.'''
        self._log_keyword_start("Click Opportunity Add Onboarding Information Button")
        self._log_step("Wait Until Element Is Visible    ${loc_opportunityAddOnboardingInformation}")
        self.run_step("Wait Until Element Is Visible", "${loc_opportunityAddOnboardingInformation}")
        self._log_step("${locator}    Remove String    ${loc_opportunityAddOnboardingInformation}    xpath=")
        _result = self.run_step("Remove String", "${loc_opportunityAddOnboardingInformation}", "xpath=")
        self.set_var("locator", _result)
        self._log_step("Execute Javascript    var element = document.evaluate(\"${locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; element.click();    # Issues with clicking in Firefox")
        self.run_step("Execute Javascript", "var element = document.evaluate(\"${locator}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; element.click();", "# Issues with clicking in Firefox")
        return None

    def click_opportunity_owner_change_link(self):
        '''Click Opportunity Owner Change Link - MIGRATED\nClicks the change link in the Opportunity Owner link'''
        self._log_keyword_start("Click Opportunity Owner Change Link")
        self._log_step("Wait Until Element Is Visible    ${loc_opportunityOwnerChange}")
        self.run_step("Wait Until Element Is Visible", "${loc_opportunityOwnerChange}")
        self._log_step("Click Element    ${loc_opportunityOwnerChange}")
        self.run_step("Click Element", "${loc_opportunityOwnerChange}")
        return None

    def click_onboarding_information_btn_on_opportunity_detail_page(self):
        '''Click Onboarding Information Btn On Opportunity Detail Page - MIGRATED\nClicks onboarding information button on opportunity detail page'''
        self._log_keyword_start("Click Onboarding Information Btn On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_onboardingInformation_pOpportunitiesDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_onboardingInformation_pOpportunitiesDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_onboardingInformation_pOpportunitiesDetail}")
        self.run_step("Click Element", "${loc_btn_onboardingInformation_pOpportunitiesDetail}")
        return None

    def click_order_name_link_on_opportunity_detail_page(self):
        '''Click Order Name Link On Opportunity Detail Page - MIGRATED\nClick the first order name link on opportunity detail page'''
        self._log_keyword_start("Click Order Name Link On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_orderName_pOpportunityDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_orderName_pOpportunityDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_orderName_pOpportunityDetail}")
        self.run_step("Click Element", "${loc_link_orderName_pOpportunityDetail}")
        return None

    def click_on_new_opportunity_button(self):
        '''Click On New Opportunity Button - MIGRATED\nClicks on 'new' button in the Opportunities page.'''
        self._log_keyword_start("Click On New Opportunity Button")
        self._log_step("Wait Until Element Is Visible    ${loc_newOpportunitiesButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_newOpportunitiesButton}")
        self._log_step("Click Element    ${loc_newOpportunitiesButton}")
        self.run_step("Click Element", "${loc_newOpportunitiesButton}")
        return None

    def click_opportunity_name(self, name= None):
        '''Click Opportunity Name - MIGRATED\nClicks the matching opportunity name in the Opportunities page.\n*Argument(s)*: ${name} - String of the matching opportunity name'''
        self._log_keyword_start("Click Opportunity Name")
        self.set_var("name", name)
        self._log_step("${locator}=    Replace String    ${loc_opportunityNameLink}    NAME    ${name}")
        _result = self.run_step("Replace String", "${loc_opportunityNameLink}", "NAME", "${name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_action_btn_on_opportunity_detail_page(self, text= None):
        '''Click Action Btn On Opportunity Detail Page - MIGRATED\nClicks action button beside title on opportunity detail page\n*Argument:*\n- ${text} - Text of button to click.'''
        self._log_keyword_start("Click Action Btn On Opportunity Detail Page")
        self.set_var("text", text)
        self._log_step("${btn_action_pOpportunityDetail}    Replace String    ${locTemplate_btn_action_pOpportunityDetail}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_btn_action_pOpportunityDetail}", "__TEXT__", "${text}")
        self.set_var("btn_action_pOpportunityDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_action_pOpportunityDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btn_action_pOpportunityDetail}", "${WAIT}")
        self._log_step("Click Element    ${btn_action_pOpportunityDetail}")
        self.run_step("Click Element", "${btn_action_pOpportunityDetail}")
        return None
