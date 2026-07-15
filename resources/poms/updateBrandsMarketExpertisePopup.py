from library.robot_resource_base import RobotResourceBase


class UpdateBrandsMarketExpertisePopup(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_brandsMarkExpButton = "xpath=//*[@id='topButtonRow']/input[@name='update_brands_markets_expertise']"
        self._variables["loc_brandsMarkExpButton"] = self.__loc_brandsMarkExpButton
        self.__loc_brandsMarkExpFrame = "id=theIframe"
        self._variables["loc_brandsMarkExpFrame"] = self.__loc_brandsMarkExpFrame
        self.__loc_brandsPopupMenu = "xpath=//form[@name='brands_aop']"
        self._variables["loc_brandsPopupMenu"] = self.__loc_brandsPopupMenu
        self.__loc_brandsSelectMenu = "xpath=//*[@id='Brand_Picklist']"
        self._variables["loc_brandsSelectMenu"] = self.__loc_brandsSelectMenu
        self.__loc_marketSelectMenu = "xpath=//*[@id='Market_Picklist']"
        self._variables["loc_marketSelectMenu"] = self.__loc_marketSelectMenu
        self.__loc_expertiseSelectMenu = "xpath=//*[@id='Expertise_Picklist']"
        self._variables["loc_expertiseSelectMenu"] = self.__loc_expertiseSelectMenu
        self.__loc_brandsMarkExpSaveBtn = "xpath=//button[text()='Save']"
        self._variables["loc_brandsMarkExpSaveBtn"] = self.__loc_brandsMarkExpSaveBtn
        self.__loc_brandsMarkExpCloseBtn = "xpath=//button[text()='Close']"
        self._variables["loc_brandsMarkExpCloseBtn"] = self.__loc_brandsMarkExpCloseBtn

    def verify_brands_market_expertise_popup_loaded(self):
        '''Verify Brands Market Expertise Popup Loaded - MIGRATED\nVerifies Brands Market Expertise Popup loaded.'''
        self._log_keyword_start("Verify Brands Market Expertise Popup Loaded")
        self._log_step("sleep    5s    #allow time for iFrame to load")
        self.run_step("sleep", "5s", "#allow time for iFrame to load")
        self._log_step("wait until keyword succeeds    30s    1s    select frame    ${loc_brandsMarkExpFrame}")
        self.run_step("wait until keyword succeeds", "30s", "1s", "select frame", "${loc_brandsMarkExpFrame}")
        self._log_step("wait until keyword succeeds    30s    1s    element should be visible    ${loc_brandsPopupMenu}")
        self.run_step("wait until keyword succeeds", "30s", "1s", "element should be visible", "${loc_brandsPopupMenu}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def click_brands_market_expertise_button_in_lead_details_page(self):
        '''Click Brands Market Expertise Button In Lead Details Page - MIGRATED\nClicks on the Update Brands/Market/Expertise button in the Lead Detail page.'''
        self._log_keyword_start("Click Brands Market Expertise Button In Lead Details Page")
        self._log_step("wait until element is visible    ${loc_brandsMarkExpButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_brandsMarkExpButton}", "${WAIT}")
        self._log_step("click element    ${loc_brandsMarkExpButton}")
        self.run_step("click element", "${loc_brandsMarkExpButton}")
        return None

    def select_brands_dropdown_option(self, brands= None):
        '''Select Brands Dropdown Option - MIGRATED\nSelects the given brands in the Brands dropdown option.\nArguments:\n| ${brands} | Brands option |'''
        self._log_keyword_start("Select Brands Dropdown Option")
        self.set_var("brands", brands)
        self._log_step("wait until element is visible    ${loc_brandsSelectMenu}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_brandsSelectMenu}", "${WAIT}")
        self._log_step("select from list by value    ${loc_brandsSelectMenu}    ${brands}")
        self.run_step("select from list by value", "${loc_brandsSelectMenu}", "${brands}")
        return None

    def select_market_dropdown_option(self, market= None):
        '''Select Market Dropdown Option - MIGRATED\nSelects the given market in the Market dropdown option.\nArguments:\n| ${market} | Market option |'''
        self._log_keyword_start("Select Market Dropdown Option")
        self.set_var("market", market)
        self._log_step("wait until element is visible    ${loc_marketSelectMenu}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_marketSelectMenu}", "${WAIT}")
        self._log_step("select from list by value    ${loc_marketSelectMenu}    ${market}")
        self.run_step("select from list by value", "${loc_marketSelectMenu}", "${market}")
        return None

    def select_expertise_dropdown_option(self, expertise= None):
        '''Select Expertise Dropdown Option - MIGRATED\nSelects the given expertise in the Expertise dropdown option.\nArguments:\n| ${expertise} | Expertise option |'''
        self._log_keyword_start("Select Expertise Dropdown Option")
        self.set_var("expertise", expertise)
        self._log_step("wait until element is visible    ${loc_expertiseSelectMenu}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_expertiseSelectMenu}", "${WAIT}")
        self._log_step("select from list by value    ${loc_expertiseSelectMenu}    ${expertise}")
        self.run_step("select from list by value", "${loc_expertiseSelectMenu}", "${expertise}")
        return None

    def select_brand_market_enterprise(self, informationdict= None):
        '''Select Brand Market Enterprise - MIGRATED\nSelects the given options for brand, market, and expertise.\nArguments:\n| &{informationDict} | Dictionary that will contain brand, market, and expertise to be selected |'''
        self._log_keyword_start("Select Brand Market Enterprise")
        self.set_var("informationdict", informationdict)
        self._log_step("select frame    ${loc_brandsMarkExpFrame}")
        self.run_step("select frame", "${loc_brandsMarkExpFrame}")
        self._log_step("Wait Until Keyword Succeeds    60s    5s    Select Brands Dropdown Option    ${informationDict['Brand']}")
        self.run_step("Wait Until Keyword Succeeds", "60s", "5s", "Select Brands Dropdown Option", "${informationDict['Brand']}")
        self._log_step("Select Market Dropdown Option    ${informationDict['Market']}")
        self.run_step("Select Market Dropdown Option", "${informationDict['Market']}")
        self._log_step("Select Expertise Dropdown Option    ${informationDict['Expertise']}")
        self.run_step("Select Expertise Dropdown Option", "${informationDict['Expertise']}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def click_brands_mark_exp_save_btn(self):
        '''Click Brands Mark Exp Save Btn - MIGRATED\nClicks on the Save button'''
        self._log_keyword_start("Click Brands Mark Exp Save Btn")
        self._log_step("select frame    ${loc_brandsMarkExpFrame}")
        self.run_step("select frame", "${loc_brandsMarkExpFrame}")
        self._log_step("wait until element is visible    ${loc_brandsMarkExpSaveBtn}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_brandsMarkExpSaveBtn}", "${WAIT}")
        self._log_step("click element    ${loc_brandsMarkExpSaveBtn}")
        self.run_step("click element", "${loc_brandsMarkExpSaveBtn}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        self._log_step("sleep    3s    # Allow changes to be saved")
        self.run_step("sleep", "3s", "# Allow changes to be saved")
        return None

    def click_brands_mark_exp_close_btn(self):
        '''Click Brands Mark Exp Close Btn - MIGRATED\nClicks on the Close button'''
        self._log_keyword_start("Click Brands Mark Exp Close Btn")
        self._log_step("select frame    ${loc_brandsMarkExpFrame}")
        self.run_step("select frame", "${loc_brandsMarkExpFrame}")
        self._log_step("wait until element is visible    ${loc_brandsMarkExpCloseBtn}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_brandsMarkExpCloseBtn}", "${WAIT}")
        self._log_step("click element    ${loc_brandsMarkExpCloseBtn}")
        self.run_step("click element", "${loc_brandsMarkExpCloseBtn}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        self._log_step("sleep    2s    # Allow popup to actually close")
        self.run_step("sleep", "2s", "# Allow popup to actually close")
        return None
