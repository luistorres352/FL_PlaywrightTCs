from library.robot_resource_base import RobotResourceBase


class PageAccountEdit(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pAccountEdit = "xpath=//h2[contains(text(),'Account Edit')]"
        self._variables["loc_text_header_pAccountEdit"] = self.__loc_text_header_pAccountEdit
        self.__locTemplate_textbox_fieldByText_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][./*[contains(text(),'__TEXT__')]]/following-sibling::td/input"
        self._variables["locTemplate_textbox_fieldByText_pAccountEdit"] = self.__locTemplate_textbox_fieldByText_pAccountEdit
        self.__locTemplate_dropdown_fieldByText_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][./*[contains(text(),'__TEXT__')]]/following-sibling::td//select"
        self._variables["locTemplate_dropdown_fieldByText_pAccountEdit"] = self.__locTemplate_dropdown_fieldByText_pAccountEdit
        self.__loc_btn_save_pAccountEdit = "xpath=//input[contains(@value,'Save')]"
        self._variables["loc_btn_save_pAccountEdit"] = self.__loc_btn_save_pAccountEdit
        self.__loc_textbox_address_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][./label[text()='Address']]/following-sibling::td//input[not(@type='hidden')]"
        self._variables["loc_textbox_address_pAccountEdit"] = self.__loc_textbox_address_pAccountEdit
        self.__loc_text_managementSystem_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][.//*[contains(text(),'Management System')]]/following-sibling::td//input[not(@type='hidden')]"
        self._variables["loc_text_managementSystem_pAccountEdit"] = self.__loc_text_managementSystem_pAccountEdit
        self.__loc_textbox_phone_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][./*[contains(text(),'Phone')]]/following-sibling::td//input"
        self._variables["loc_textbox_phone_pAccountEdit"] = self.__loc_textbox_phone_pAccountEdit
        self.__loc_textbox_datamartId_pAccountEdit = "xpath=//td[contains(@class,'labelCol')][.//*[contains(text(),'Datamart ID')]]/following-sibling::td//input"
        self._variables["loc_textbox_datamartId_pAccountEdit"] = self.__loc_textbox_datamartId_pAccountEdit

    def verify_account_edit_page_loaded(self):
        '''Verify Account Edit Page Loaded - MIGRATED\nVerified account edit page has loaded'''
        self._log_keyword_start("Verify Account Edit Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pAccountEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pAccountEdit}", "${WAIT}")
        return None

    def fill_out_contact_info_on_account_edit_page(self):
        '''Fill Out Contact Info On Account Edit Page - MIGRATED\nFills out the contact info on account edit page'''
        self._log_keyword_start("Fill Out Contact Info On Account Edit Page")
        self._log_step("@{textbox}    Create List    Business Email    Primary Email    Primary Contact")
        _result = self.run_step("Create List", "Business Email", "Primary Email", "Primary Contact")
        self.set_var("textbox", _result)
        self._log_step("FOR    ${field}    IN    @{textbox}")
        self.run_step("FOR", "${field}", "IN", "@{textbox}")
        self._log_step("${fieldLocator}    Replace String    ${locTemplate_textbox_fieldByText_pAccountEdit}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_textbox_fieldByText_pAccountEdit}", "__TEXT__", "${field}")
        self.set_var("fieldLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${fieldLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${fieldLocator}", "${WAIT}")
        self._log_step("Input Text    ${fieldLocator}    ${DF_INFO_DICT[\"${field}\"]}")
        self.run_step("Input Text", "${fieldLocator}", "${DF_INFO_DICT[\"${field}\"]}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("@{dropdown}    Create List    Bill To    Brand")
        _result = self.run_step("Create List", "Bill To", "Brand")
        self.set_var("dropdown", _result)
        self._log_step("FOR    ${field}    IN    @{dropdown}")
        self.run_step("FOR", "${field}", "IN", "@{dropdown}")
        self._log_step("${fieldLocator}    Replace String    ${locTemplate_dropdown_fieldByText_pAccountEdit}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_fieldByText_pAccountEdit}", "__TEXT__", "${field}")
        self.set_var("fieldLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${fieldLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${fieldLocator}", "${WAIT}")
        self._log_step("Select From List    ${fieldLocator}    ${DF_INFO_DICT[\"${field}\"]}")
        self.run_step("Select From List", "${fieldLocator}", "${DF_INFO_DICT[\"${field}\"]}")
        self._log_step("END")
        self.run_step("END")
        return None

    def fill_out_business_info_on_account_edit_page(self):
        '''Fill Out Business Info On Account Edit Page - MIGRATED\nFills out the informations required in business info section on account edit page'''
        self._log_keyword_start("Fill Out Business Info On Account Edit Page")
        self._log_step("@{textbox}    Create List    Billing Street    Billing City    Billing State/Province    Billing Zip/Postal Code    Billing Country")
        _result = self.run_step("Create List", "Billing Street", "Billing City", "Billing State/Province", "Billing Zip/Postal Code", "Billing Country")
        self.set_var("textbox", _result)
        self._log_step("@{dictionaryTitle}    Create List    Street    City    State    Zip    Country")
        _result = self.run_step("Create List", "Street", "City", "State", "Zip", "Country")
        self.set_var("dictionaryTitle", _result)
        self._log_step("${length}    Get Length    ${textbox}")
        _result = self.run_step("Get Length", "${textbox}")
        self.set_var("length", _result)
        self._log_step("FOR    ${index}    IN RANGE    ${length}")
        self.run_step("FOR", "${index}", "IN RANGE", "${length}")
        self._log_step("${fieldLocator}    Replace String    ${locTemplate_textbox_fieldByText_pAccountEdit}    __TEXT__    ${textbox}[${index}]")
        _result = self.run_step("Replace String", "${locTemplate_textbox_fieldByText_pAccountEdit}", "__TEXT__", "${textbox}[${index}]")
        self.set_var("fieldLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${fieldLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${fieldLocator}", "${WAIT}")
        self._log_step("Input Text    ${fieldLocator}    ${DF_INFO_DICT[\"${dictionaryTitle}[${index}]\"]}")
        self.run_step("Input Text", "${fieldLocator}", "${DF_INFO_DICT[\"${dictionaryTitle}[${index}]\"]}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Input Text    ${loc_textbox_address_pAccountEdit}    ${DF_INFO_DICT[\"Address\"]}")
        self.run_step("Input Text", "${loc_textbox_address_pAccountEdit}", "${DF_INFO_DICT[\"Address\"]}")
        self._log_step("Input Text    ${loc_textbox_phone_pAccountEdit}    ${DF_INFO_DICT[\"Phone\"]}")
        self.run_step("Input Text", "${loc_textbox_phone_pAccountEdit}", "${DF_INFO_DICT[\"Phone\"]}")
        return None

    def click_save_btn_on_account_edit_page(self):
        '''Click Save Btn On Account Edit Page - MIGRATED\nClicks save btn on account edit page'''
        self._log_keyword_start("Click Save Btn On Account Edit Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pAccountEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pAccountEdit}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pAccountEdit}")
        self.run_step("Click Element", "${loc_btn_save_pAccountEdit}")
        return None

    def enter_management_system_on_account_edit_page(self, text= None):
        '''Enter Management System On Account Edit Page - MIGRATED\nEnters text into management system field on account edit page\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Management System On Account Edit Page")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_text_managementSystem_pAccountEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_managementSystem_pAccountEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_text_managementSystem_pAccountEdit}    ${text}")
        self.run_step("Input Text", "${loc_text_managementSystem_pAccountEdit}", "${text}")
        return None

    def enter_datamart_id_on_account_edit_page(self, id= None):
        '''Enter Datamart ID On Account Edit Page - MIGRATED\nEnters text into data id field on account edit page\n*Argument:*\n- ${id} - ID to enter'''
        self._log_keyword_start("Enter Datamart ID On Account Edit Page")
        self.set_var("id", id)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_datamartId_pAccountEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_datamartId_pAccountEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_datamartId_pAccountEdit}    ${id}")
        self.run_step("Input Text", "${loc_textbox_datamartId_pAccountEdit}", "${id}")
        return None
