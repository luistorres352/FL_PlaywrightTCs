from library.robot_resource_base import RobotResourceBase


class PageAddressValidation(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_container_pAddressValidation = "xpath=//div[contains(@class,\"slds-template_iframe\")]/iframe"
        self._variables["loc_iframe_container_pAddressValidation"] = self.__loc_iframe_container_pAddressValidation
        self.__loc_div_header_pAddressValidation = "xpath=//h2[contains(@class,\"mainTitle\")][contains(.,\"Validate Address\")]"
        self._variables["loc_div_header_pAddressValidation"] = self.__loc_div_header_pAddressValidation
        self.__loc_table_validatedAddresses_pAddressValidation = "xpath=//table//div[contains(@class,\"apexp\")][.//div[contains(@class,\"pbHeader\")][contains(.,\"Validated\")]]//div[contains(@class,\"pbBody\")]//tbody"
        self._variables["loc_table_validatedAddresses_pAddressValidation"] = self.__loc_table_validatedAddresses_pAddressValidation

    def verify_address_validation_page_loaded(self):
        '''Verify Address Validation Page Loaded - MIGRATED\nVerifies the Address Validation loaded'''
        self._log_keyword_start("Verify Address Validation Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_iframe_container_pAddressValidation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_container_pAddressValidation}", "${WAIT}")
        return None

    def get_validated_address_on_address_validation_page(self):
        '''Get Validated Address On Address Validation Page - MIGRATED\nReturns the validated address displayed'''
        self._log_keyword_start("Get Validated Address On Address Validation Page")
        self._log_step("Select Frame    ${loc_iframe_container_pAddressValidation}")
        self.run_step("Select Frame", "${loc_iframe_container_pAddressValidation}")
        self._log_step("Wait Until Element Is Visible    ${loc_table_validatedAddresses_pAddressValidation}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_table_validatedAddresses_pAddressValidation}", "${WAIT}")
        self._log_step("${text}    Get Text    ${loc_table_validatedAddresses_pAddressValidation}")
        _result = self.run_step("Get Text", "${loc_table_validatedAddresses_pAddressValidation}")
        self.set_var("text", _result)
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        self._log_step("Return From Keyword    ${text.strip().replace('\\n',' ').replace('Shipping Address ', '')}")
        self.run_step("Return From Keyword", "${text.strip().replace('\\n',' ').replace('Shipping Address ', '')}")
        return None
