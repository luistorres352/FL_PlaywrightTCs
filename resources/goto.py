from library.robot_resource_base import RobotResourceBase


class Goto(RobotResourceBase):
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

    def go_to_specific_page_with_id(self, pageid= None, pagename= "Account"):
        '''Go To Specific Page With Id - MIGRATED\nGo to the specific page with page id.\n*Argument(s):*\n- ${pageID} - Page name.\n- ${pageID} - Text of page id.'''
        self._log_keyword_start("Go To Specific Page With Id")
        self.set_var("pageid", pageid)
        self.set_var("pagename", pagename)
        self._log_step("${basicURL} =    Set Variable If    '${ENVIRONMENT.lower()}' == 'uat'   https://bondhealth--uat.sandbox.lightning.force.com/lightning/r/    '${ENVIRONMENT.lower()}' == 'fullcopy' https://bondhealth--fullcopy.sandbox.lightning.force.com/    https://bondhealth--regression.sandbox.lightning.force.com/lightning/r/")
        _result = self.run_step("Set Variable If", "'${ENVIRONMENT.lower()}' == 'uat'", "https://bondhealth--uat.sandbox.lightning.force.com/lightning/r/", "'${ENVIRONMENT.lower()}' == 'fullcopy' https://bondhealth--fullcopy.sandbox.lightning.force.com/", "https://bondhealth--regression.sandbox.lightning.force.com/lightning/r/")
        self.set_var("basicURL", _result)
        self._log_step("${urlSuffix}    Run Keyword If    'Account' == '${pageName}'    Set Variable    Account\\/${pageID}\\/view    ELSE IF 'Opportunity' == '${pageName}' Set Variable Opportunity\\/${pageID}\\/view    ELSE IF 'Quote' == '${pageName}' Set Variable SBQQ__Quote__c\\/${pageID}\\/view    ELSE IF 'Lead' == '${pageName}' Set Variable Lead\\/${pageID}\\/view")
        _result = self.run_step("Run Keyword If", "'Account' == '${pageName}'", "Set Variable", "Account\\/${pageID}\\/view", "ELSE IF 'Opportunity' == '${pageName}' Set Variable Opportunity\\/${pageID}\\/view", "ELSE IF 'Quote' == '${pageName}' Set Variable SBQQ__Quote__c\\/${pageID}\\/view", "ELSE IF 'Lead' == '${pageName}' Set Variable Lead\\/${pageID}\\/view")
        self.set_var("urlSuffix", _result)
        self._log_step("Go To    ${basicURL}${urlSuffix}")
        self.run_step("Go To", "${basicURL}${urlSuffix}")
        self._log_step("Sleep   5s    Wait page loaded.")
        self.run_step("Sleep", "5s", "Wait page loaded.")
        self._log_step("Verify Lightning View Enabled")
        self.run_step("Verify Lightning View Enabled")
        return None

    def generate_specific_page_with_account_id(self, pageid= None):
        '''Generate Specific Page With Account Id - MIGRATED\nReturns the specific page url with page id.\n*Argument(s):*\n- ${pageID} - Text of page id.\n*Returns:*\n- ${url}'''
        self._log_keyword_start("Generate Specific Page With Account Id")
        self.set_var("pageid", pageid)
        self._log_step("${basicURL} =    Set Variable If    '${ENVIRONMENT.lower()}' == 'uat'   https://bondhealth--uat.sandbox.lightning.force.com/    https://bondhealth--regression.sandbox.lightning.force.com/")
        _result = self.run_step("Set Variable If", "'${ENVIRONMENT.lower()}' == 'uat'", "https://bondhealth--uat.sandbox.lightning.force.com/", "https://bondhealth--regression.sandbox.lightning.force.com/")
        self.set_var("basicURL", _result)
        self._log_step("${url}    Set Variable    ${basicURL}${pageID}")
        _result = self.run_step("Set Variable", "${basicURL}${pageID}")
        self.set_var("url", _result)
        self._log_step("Return From Keyword    ${url}")
        self.run_step("Return From Keyword", "${url}")
        return None

    def go_to_validate_shipping_address_page_for_specific_account(self, accountid= None):
        '''Go To Validate Shipping Address Page For Specific Account - MIGRATED\nNavigate to specific account page and click validate shipping address button.\n*Argument(s):*\n- ${accountId} - The id of the account.'''
        self._log_keyword_start("Go To Validate Shipping Address Page For Specific Account")
        self.set_var("accountid", accountid)
        self._log_step("Go To Specific Page With Id    ${accountId}")
        self.run_step("Go To Specific Page With Id", "${accountId}")
        self._log_step("Verify Details Page By Name Loaded    Account")
        self.run_step("Verify Details Page By Name Loaded", "Account")
        self._log_step("Click Show More Action Button In Details Page")
        self.run_step("Click Show More Action Button In Details Page")
        self._log_step("Click Option By Name In Recent List Views Dropdown In Details Page    Validate Shipping Address")
        self.run_step("Click Option By Name In Recent List Views Dropdown In Details Page", "Validate Shipping Address")
        return None
