from library.robot_resource_base import RobotResourceBase


class PageOrderTask(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_link_inHeader_pOrderTask = "xpath=//div[contains(@class,'oneContent active')]//*[contains(@class,'slds-page-header__detail-row')]//div[.//span[@title='__NAME__']]//a    #Replace '__NAME__' with field name, e,g. Related To, Account Name"
        self._variables["locTemplate_link_inHeader_pOrderTask"] = self.__locTemplate_link_inHeader_pOrderTask
        self.__locTemplate_text_deatilsField_pOrderTask = "xpath=//div[contains(@class,'oneContent active')]//div[contains(@class,'slds-form-element') and .//span[.='__NAME__']]//span[contains(@class,'test-id__field-value')]   #Replace __NAME__ with field name."
        self._variables["locTemplate_text_deatilsField_pOrderTask"] = self.__locTemplate_text_deatilsField_pOrderTask
        self.__locTemplate_btn_editPencil_pOrderTask = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[.='__NAME__'] and contains(@class,'slds-form-element_edit')]//*[contains(@class,'test-id__inline-edit-trigger')]    # Replace __NAME__ with field name."
        self._variables["locTemplate_btn_editPencil_pOrderTask"] = self.__locTemplate_btn_editPencil_pOrderTask
        self.__locTemplate_img_checkboxField_pOrderTask = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[.='__NAME__'] and contains(@class,'slds-form-element_edit')]//img[@alt='True']    # Replace __NAME__ with field name."
        self._variables["locTemplate_img_checkboxField_pOrderTask"] = self.__locTemplate_img_checkboxField_pOrderTask
        self.__loc_block_editMode_pOrderTask = "css=div.riseTransitionEnabled div.footer.active"
        self._variables["loc_block_editMode_pOrderTask"] = self.__loc_block_editMode_pOrderTask
        self.__locTemplate_link_thName_pOrderTask = "xpath=//div[contains(@class,'oneContent active')]//tbody//tr[__INDEX__]//th//a   # Replace __INDEX__ with row num."
        self._variables["locTemplate_link_thName_pOrderTask"] = self.__locTemplate_link_thName_pOrderTask
        self.__loc_block_detailsField_pOrderTask = "xpath=(//div[contains(@class,'oneContent active')]//div[contains(@class,'slds-form-element')]//span[contains(@class,'test-id__field-value')])[1]"
        self._variables["loc_block_detailsField_pOrderTask"] = self.__loc_block_detailsField_pOrderTask

    def verify_order_details_page_loaded(self):
        '''Verify Order Details Page Loaded - MIGRATED\nVerify whether the order details page loaded or not.'''
        self._log_keyword_start("Verify Order Details Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    5m    1    Wait Until Element Is Visible     ${loc_block_detailsField_pOrderTask}    ${WAIT}    The order details page was not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "5m", "1", "Wait Until Element Is Visible", "${loc_block_detailsField_pOrderTask}", "${WAIT}", "The order details page was not loaded.")
        return None

    def get_head_link_text_on_order_task_page(self, txt_name= None):
        '''Get Head Link Text On Order Task Page - MIGRATED\nGet the related to case link value in head on Order or Task page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - Text of case value.'''
        self._log_keyword_start("Get Head Link Text On Order Task Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_inHeader_pOrderTask}    Replace String    ${locTemplate_link_inHeader_pOrderTask}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_inHeader_pOrderTask}", "__NAME__", "${txt_name}")
        self.set_var("link_inHeader_pOrderTask", _result)
        self._log_step("Wait Until Element Is Visible     ${link_inHeader_pOrderTask}    ${WAIT}    The head link is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_inHeader_pOrderTask}", "${WAIT}", "The head link is not visible.")
        self._log_step("${txt_value}    Get Text    ${link_inHeader_pOrderTask}")
        _result = self.run_step("Get Text", "${link_inHeader_pOrderTask}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def get_field_value_by_name_on_order_task_page(self, txt_name= None):
        '''Get Field Value By Name On Order Task Page - MIGRATED\nGet the text of specific field by name on Order or Task page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - The text of field value.'''
        self._log_keyword_start("Get Field Value By Name On Order Task Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${text_deatilsField_pOrderTask}    Replace String    ${locTemplate_text_deatilsField_pOrderTask}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_deatilsField_pOrderTask}", "__NAME__", "${txt_name}")
        self.set_var("text_deatilsField_pOrderTask", _result)
        self._log_step("Wait Until Keyword Succeeds     30s    2s    Wait Until Element Is Visible     ${text_deatilsField_pOrderTask}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "30s", "2s", "Wait Until Element Is Visible", "${text_deatilsField_pOrderTask}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("Scroll To Element    ${text_deatilsField_pOrderTask}")
        self.run_step("Scroll To Element", "${text_deatilsField_pOrderTask}")
        self._log_step("${txt_value}    Get Text    ${text_deatilsField_pOrderTask}")
        _result = self.run_step("Get Text", "${text_deatilsField_pOrderTask}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def click_name_th_link_by_index_on_order_task_page(self, index= None):
        '''Click Name Th Link By Index On Order Task Page - MIGRATED\nClick name link at column 2 by index in related view page.\n*Argument:*\n- ${index} - Num of row.'''
        self._log_keyword_start("Click Name Th Link By Index On Order Task Page")
        self.set_var("index", index)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${link_thName_pOrderTask}    Replace String    ${locTemplate_link_thName_pOrderTask}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_link_thName_pOrderTask}", "__INDEX__", "${index}")
        self.set_var("link_thName_pOrderTask", _result)
        self._log_step("Wait Until Element Is Visible    ${link_thName_pOrderTask}    ${WAIT}    The payment number link on row '${index}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_thName_pOrderTask}", "${WAIT}", "The payment number link on row '${index}' is not visible.")
        self._log_step("Click Element Using Javascript    ${link_thName_pOrderTask}")
        self.run_step("Click Element Using Javascript", "${link_thName_pOrderTask}")
        return None

    def click_edit_button_of_specific_field_on_order_task_page(self, txt_name= None):
        '''Click Edit Button Of Specific Field On Order Task Page - MIGRATED\nClick the edit button of specific field by name on Order or Task page.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Edit Button Of Specific Field On Order Task Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_editPencil_pOrderTask}    Replace String    ${locTemplate_btn_editPencil_pOrderTask}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_editPencil_pOrderTask}", "__NAME__", "${txt_name}")
        self.set_var("btn_editPencil_pOrderTask", _result)
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Page Should Contain Element     ${btn_editPencil_pOrderTask}    The edit button of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Page Should Contain Element", "${btn_editPencil_pOrderTask}", "The edit button of '${txt_name}' is not visible.")
        self._log_step("Scroll To Element    ${btn_editPencil_pOrderTask}")
        self.run_step("Scroll To Element", "${btn_editPencil_pOrderTask}")
        self._log_step("Click Element Using Javascript     ${btn_editPencil_pOrderTask}")
        self.run_step("Click Element Using Javascript", "${btn_editPencil_pOrderTask}")
        return None

    def is_specific_checkbox_field_checked_on_order_task_page(self, fieldname= None):
        '''Is Specific Checkbox Field Checked On Order Task Page - MIGRATED\nReturns a boolean indicating whether the checkbox checked or not.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${isChecked} - (Boolean) True if the field is checked. False otherwise.'''
        self._log_keyword_start("Is Specific Checkbox Field Checked On Order Task Page")
        self.set_var("fieldname", fieldname)
        self._log_step("${img_checkboxField_pOrderTask}    Replace String    ${locTemplate_img_checkboxField_pOrderTask}    __NAME__    ${fieldName}")
        _result = self.run_step("Replace String", "${locTemplate_img_checkboxField_pOrderTask}", "__NAME__", "${fieldName}")
        self.set_var("img_checkboxField_pOrderTask", _result)
        self._log_step("${isChecked}    Run Keyword And Return Status    Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${img_checkboxField_pOrderTask}    ${WAIT}    The edit button of '${fieldName}' is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${img_checkboxField_pOrderTask}", "${WAIT}", "The edit button of '${fieldName}' is not visible.")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        return None

    def confirm_order_page_is_editable_on_order_task_page(self):
        '''Confirm Order Page Is Editable On Order Task Page - MIGRATED\nVerify the order page is on edit mode or not.'''
        self._log_keyword_start("Confirm Order Page Is Editable On Order Task Page")
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${loc_block_editMode_pOrderTask}    ${WAIT}    The edit mode of order details page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_block_editMode_pOrderTask}", "${WAIT}", "The edit mode of order details page is not visible.")
        return None

    def click_field_link_by_name_on_order_task_page(self, txt_name= None):
        '''Click Field Link By Name On Order Task Page - MIGRATED\nClick specific field by name on Order or Task page.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Field Link By Name On Order Task Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${text_deatilsField_pOrderTask}    Replace String    ${locTemplate_text_deatilsField_pOrderTask}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_deatilsField_pOrderTask}", "__NAME__", "${txt_name}")
        self.set_var("text_deatilsField_pOrderTask", _result)
        self._log_step("Wait Until Keyword Succeeds     30s    2s    Wait Until Element Is Visible     ${text_deatilsField_pOrderTask}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "30s", "2s", "Wait Until Element Is Visible", "${text_deatilsField_pOrderTask}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("Scroll To Element    ${text_deatilsField_pOrderTask}")
        self.run_step("Scroll To Element", "${text_deatilsField_pOrderTask}")
        self._log_step("Click Element Using Javascript    ${text_deatilsField_pOrderTask}")
        self.run_step("Click Element Using Javascript", "${text_deatilsField_pOrderTask}")
        return None
