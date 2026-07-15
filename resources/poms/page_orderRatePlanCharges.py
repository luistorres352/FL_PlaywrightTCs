from library.robot_resource_base import RobotResourceBase


class PageOrderRatePlanCharges(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pOrderRatePlanCharges = "xpath=//h1[contains(text(),'Order Rate Plan Charges')]"
        self._variables["loc_text_header_pOrderRatePlanCharges"] = self.__loc_text_header_pOrderRatePlanCharges
        self.__loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges = "xpath=//tr[contains(@class,'dataRow')][.//a[contains(text(),'Recurring Fee')]]//td[3]"
        self._variables["loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges"] = self.__loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges

    def verify_order_rate_plan_charges_page_loaded(self):
        '''Verify Order Rate Plan Charges Page Loaded - MIGRATED\nVerifies order rate plan charges page has loaded'''
        self._log_keyword_start("Verify Order Rate Plan Charges Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pOrderRatePlanCharges}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pOrderRatePlanCharges}", "${WAIT}")
        return None

    def get_recurring_fee_next_charge_date_on_order_rate_plan_charges_page(self):
        '''Get Recurring Fee Next Charge Date On Order Rate Plan Charges Page - MIGRATED\nReturns the next charge date on order rate plan charges page\n*Returns:*\n- ${date} - Next charge date'''
        self._log_keyword_start("Get Recurring Fee Next Charge Date On Order Rate Plan Charges Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges}", "${WAIT}")
        self._log_step("${date}    Get Text    ${loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges}")
        _result = self.run_step("Get Text", "${loc_text_recurringFeeNextChargeDate_pOrderRatePlanCharges}")
        self.set_var("date", _result)
        self._log_step("Return From Keyword    ${date}")
        self.run_step("Return From Keyword", "${date}")
        return None
