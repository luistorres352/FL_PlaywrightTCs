from library.robot_resource_base import RobotResourceBase


class PageEmailAddressLookup(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pEmailAddressLookup = "css=.bPageTitle"
        self._variables["loc_text_header_pEmailAddressLookup"] = self.__loc_text_header_pEmailAddressLookup
        self.__loc_block_contacts_pEmailAddressLookup = "xpath=(//select[@title='Contacts:']/option)"
        self._variables["loc_block_contacts_pEmailAddressLookup"] = self.__loc_block_contacts_pEmailAddressLookup
        self.__locTemplate_button_specific_pEmailAddressLookup = "xpath=(//input[@value='__VALUE__'])"
        self._variables["locTemplate_button_specific_pEmailAddressLookup"] = self.__locTemplate_button_specific_pEmailAddressLookup

    def verify_email_address_lookup_page_loaded(self):
        '''Verify Email Address Lookup Page Loaded - MIGRATED\nVerify if the Email Address Lookup Page is loaded or not.'''
        self._log_keyword_start("Verify Email Address Lookup Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pEmailAddressLookup}    ${WAIT}    The Email Address Lookup Page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pEmailAddressLookup}", "${WAIT}", "The Email Address Lookup Page is not loaded.")
        return None

    def get_all_options_count_in_contacts_list_on_email_address_lookup_page(self):
        '''Get All Options Count In Contacts List On Email Address Lookup Page - MIGRATED\nGets all the options in contacts list on the email address lookup page.\n*Retuns:*\n- ${count} - The number of all the options in contacts list.'''
        self._log_keyword_start("Get All Options Count In Contacts List On Email Address Lookup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_contacts_pEmailAddressLookup}    ${WAIT}    The Email Address Lookup Page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_contacts_pEmailAddressLookup}", "${WAIT}", "The Email Address Lookup Page is not loaded.")
        self._log_step("${count}    Get Element Count    ${loc_block_contacts_pEmailAddressLookup}")
        _result = self.run_step("Get Element Count", "${loc_block_contacts_pEmailAddressLookup}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_option_by_index_from_contacts_list_on_email_address_lookup_page(self, index= None):
        '''Click Option By Index From Contacts List On Email Address Lookup Page - MIGRATED\nSelects the specific option by index on the email address lookup page.\n*Arguments:*\n- ${index} - The index of option.'''
        self._log_keyword_start("Click Option By Index From Contacts List On Email Address Lookup Page")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible    ${loc_block_contacts_pEmailAddressLookup}\\[${index}]    ${WAIT}    The Email Address Lookup Page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_contacts_pEmailAddressLookup}\\[${index}]", "${WAIT}", "The Email Address Lookup Page is not loaded.")
        self._log_step("Click Element    ${loc_block_contacts_pEmailAddressLookup}\\[${index}]")
        self.run_step("Click Element", "${loc_block_contacts_pEmailAddressLookup}\\[${index}]")
        return None

    def click_specific_button_on_email_address_lookup_page(self, txt_btn= None, index= 1):
        '''Click Specific Button On Email Address Lookup Page - MIGRATED\nClicks the specifc button on the email address lookup page.\n*Arguments:*\n- ${txt_btn} - The text of button.\n- ${index} - The index of button.'''
        self._log_keyword_start("Click Specific Button On Email Address Lookup Page")
        self.set_var("txt_btn", txt_btn)
        self.set_var("index", index)
        self._log_step("${button_specific_pEmailAddressLookup}    Replace String    ${locTemplate_button_specific_pEmailAddressLookup}    __VALUE__    ${txt_btn}")
        _result = self.run_step("Replace String", "${locTemplate_button_specific_pEmailAddressLookup}", "__VALUE__", "${txt_btn}")
        self.set_var("button_specific_pEmailAddressLookup", _result)
        self._log_step("Wait Until Element Is Visible    ${button_specific_pEmailAddressLookup}\\[${index}]    ${WAIT}    The Email Address Lookup Page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${button_specific_pEmailAddressLookup}\\[${index}]", "${WAIT}", "The Email Address Lookup Page is not loaded.")
        self._log_step("Click Element    ${button_specific_pEmailAddressLookup}\\[${index}]")
        self.run_step("Click Element", "${button_specific_pEmailAddressLookup}\\[${index}]")
        return None
