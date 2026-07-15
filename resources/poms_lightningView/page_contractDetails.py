from library.robot_resource_base import RobotResourceBase


class PageContractDetails(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_txt_deatilsField_pContractDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[contains(.,'__NAME__')] and contains(@class,'slds-form-element__control')]//span[contains(@class,'test-id__field-value')]    # Replace __NAME__ with field name."
        self._variables["locTemplate_txt_deatilsField_pContractDetails"] = self.__locTemplate_txt_deatilsField_pContractDetails

    def get_field_value_by_name_on_contract_details_page(self, txt_name= None):
        '''Get Field Value By Name On Contract Details Page - MIGRATED\nGet the text of specific field by name on details page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - The text of field value.'''
        self._log_keyword_start("Get Field Value By Name On Contract Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_deatilsField}    Replace String    ${locTemplate_txt_deatilsField_pContractDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_txt_deatilsField_pContractDetails}", "__NAME__", "${txt_name}")
        self.set_var("txt_deatilsField", _result)
        self._log_step("${status} =    Run Keyword And Return Status    Wait Until Keyword Succeeds     2m    2s    Page Should Contain Element     ${txt_deatilsField}    The value of '${txt_name}' is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Page Should Contain Element", "${txt_deatilsField}", "The value of '${txt_name}' is not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword Unless    ${status}     Return From Keyword    ${EMPTY}")
        self.run_step("Run Keyword Unless", "${status}", "Return From Keyword", "${EMPTY}")
        self._log_step("${txt_value}    Wait Until Keyword Succeeds     2m    2s    Get Text    ${txt_deatilsField}")
        _result = self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Get Text", "${txt_deatilsField}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None
