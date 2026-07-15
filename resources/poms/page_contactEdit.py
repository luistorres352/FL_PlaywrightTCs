from library.robot_resource_base import RobotResourceBase


class PageContactEdit(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pContactEdit = "xpath=//h2[contains(text(),'Contact Edit')]"
        self._variables["loc_text_header_pContactEdit"] = self.__loc_text_header_pContactEdit
        self.__loc_text_email_pContactEdit = "xpath=//td[./label[contains(text(),'Email')]]/following-sibling::td/input"
        self._variables["loc_text_email_pContactEdit"] = self.__loc_text_email_pContactEdit
        self.__loc_dropdown_contactRole_pContactEdit = "xpath=//td[./label[contains(text(),'Contact Role')]]/following-sibling::td//select"
        self._variables["loc_dropdown_contactRole_pContactEdit"] = self.__loc_dropdown_contactRole_pContactEdit
        self.__loc_btn_save_pContactEdit = "xpath=//input[contains(@value,'Save')]"
        self._variables["loc_btn_save_pContactEdit"] = self.__loc_btn_save_pContactEdit
        self.__loc_textbox_mailingStreet_pContactEdit = "css=textarea#con19street"
        self._variables["loc_textbox_mailingStreet_pContactEdit"] = self.__loc_textbox_mailingStreet_pContactEdit

    def verify_contact_edit_page_loaded(self):
        '''Verify Contact Edit Page Loaded - MIGRATED\nVerifies contact edit page loaded'''
        self._log_keyword_start("Verify Contact Edit Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pContactEdit}    ${WAIT}    Contact edit page header is not displayed")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pContactEdit}", "${WAIT}", "Contact edit page header is not displayed")
        return None

    def enter_email_on_contact_edit_page(self, text= None):
        '''Enter Email On Contact Edit Page - MIGRATED\nEnters text into email field on contact edit page\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Email On Contact Edit Page")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_text_email_pContactEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_email_pContactEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_text_email_pContactEdit}    ${text}")
        self.run_step("Input Text", "${loc_text_email_pContactEdit}", "${text}")
        return None

    def select_contact_role_on_contact_edit_page(self, role= None):
        '''Select Contact Role On Contact Edit Page - MIGRATED\nSelect contact role on contact edit page\n*Argument:*\n- ${role} - Role to select'''
        self._log_keyword_start("Select Contact Role On Contact Edit Page")
        self.set_var("role", role)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_contactRole_pContactEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_contactRole_pContactEdit}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_contactRole_pContactEdit}    ${role}")
        self.run_step("Select From List", "${loc_dropdown_contactRole_pContactEdit}", "${role}")
        return None

    def click_save_btn_on_contact_edit_page(self):
        '''Click Save Btn On Contact Edit Page - MIGRATED\nClicks save buton on contact edit page'''
        self._log_keyword_start("Click Save Btn On Contact Edit Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pContactEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pContactEdit}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pContactEdit}")
        self.run_step("Click Element", "${loc_btn_save_pContactEdit}")
        return None

    def enter_mailing_street_on_contact_edit_page(self, text= None):
        '''Enter Mailing Street On Contact Edit Page - MIGRATED\nEnters text into mailing street field on contact edit page\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Mailing Street On Contact Edit Page")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_mailingStreet_pContactEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_mailingStreet_pContactEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_mailingStreet_pContactEdit}    ${text}")
        self.run_step("Input Text", "${loc_textbox_mailingStreet_pContactEdit}", "${text}")
        return None
