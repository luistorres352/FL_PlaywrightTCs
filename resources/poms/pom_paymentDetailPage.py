from library.robot_resource_base import RobotResourceBase


class PomPaymentDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_paymentDetailHeader = "xpath=//h2[@class='mainTitle' and text()='Payment Detail']"
        self._variables["loc_paymentDetailHeader"] = self.__loc_paymentDetailHeader

    def verify_payment_detail_page_loaded(self):
        '''Verify Payment Detail Page Loaded - MIGRATED\nVerifies the Payment Detail Page is displayed.'''
        self._log_keyword_start("Verify Payment Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_paymentDetailHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_paymentDetailHeader}", "${WAIT}")
        return None
