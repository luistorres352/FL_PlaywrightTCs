from library.robot_resource_base import RobotResourceBase


class PageContractAgreement(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pContractAgreement = "xpath=//h2[contains(text(),'Contract Agreement')]"
        self._variables["loc_text_header_pContractAgreement"] = self.__loc_text_header_pContractAgreement
        self.__loc_link_editOrder_pContractAgreement = "xpath=//a[contains(.,'quoteId')]"
        self._variables["loc_link_editOrder_pContractAgreement"] = self.__loc_link_editOrder_pContractAgreement

    def verify_contract_agreement_page_loaded(self):
        '''Verify Contract Agreement Page Loaded - MIGRATED\nVerifies contract agreement page loaded'''
        self._log_keyword_start("Verify Contract Agreement Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pContractAgreement}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pContractAgreement}", "${WAIT}")
        return None

    def click_send_order_link_on_contract_agreement_page(self):
        '''Click Send Order Link On Contract Agreement Page - MIGRATED\nClick the link to go to edit order page on contract agreement page'''
        self._log_keyword_start("Click Send Order Link On Contract Agreement Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_editOrder_pContractAgreement}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_editOrder_pContractAgreement}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_editOrder_pContractAgreement}")
        self.run_step("Click Element", "${loc_link_editOrder_pContractAgreement}")
        return None
