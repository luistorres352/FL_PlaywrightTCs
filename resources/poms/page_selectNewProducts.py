from library.robot_resource_base import RobotResourceBase


class PageSelectNewProducts(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pSelectNewProduct = "xpath=//h3[contains(text(),'Select New Products')]"
        self._variables["loc_text_header_pSelectNewProduct"] = self.__loc_text_header_pSelectNewProduct
        self.__locTemplate_option_product_pSelectNewProduct = "xpath=//tr[./td[contains(@class,'dataCell')][./span[contains(text(),'__TEXT__')]]]//img[@id]"
        self._variables["locTemplate_option_product_pSelectNewProduct"] = self.__locTemplate_option_product_pSelectNewProduct
        self.__loc_btn_save_pSelectNewProduct = "xpath=//input[@value='Save']"
        self._variables["loc_btn_save_pSelectNewProduct"] = self.__loc_btn_save_pSelectNewProduct

    def verify_select_new_product_page_loaded(self):
        '''Verify Select New Product Page Loaded - MIGRATED\nVerifies select new product page \ loaded'''
        self._log_keyword_start("Verify Select New Product Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pSelectNewProduct}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pSelectNewProduct}", "${WAIT}")
        return None

    def select_option_on_select_new_product_page(self, text= None):
        '''Select Option On Select New Product Page - MIGRATED\nSelects product by text on select new product page\n*Argument:*\n- ${text} - Text of product to select'''
        self._log_keyword_start("Select Option On Select New Product Page")
        self.set_var("text", text)
        self._log_step("${optionLocator}    Replace String    ${locTemplate_option_product_pSelectNewProduct}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_option_product_pSelectNewProduct}", "__TEXT__", "${text}")
        self.set_var("optionLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${optionLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${optionLocator}", "${WAIT}")
        self._log_step("Click Element    ${optionLocator}")
        self.run_step("Click Element", "${optionLocator}")
        self._log_step("Sleep    5s    #Wait for options to load")
        self.run_step("Sleep", "5s", "#Wait for options to load")
        return None

    def click_save_on_select_new_product_page(self):
        '''Click Save On Select New Product Page - MIGRATED\nClicks save button'''
        self._log_keyword_start("Click Save On Select New Product Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pSelectNewProduct}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pSelectNewProduct}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pSelectNewProduct}")
        self.run_step("Click Element", "${loc_btn_save_pSelectNewProduct}")
        return None
