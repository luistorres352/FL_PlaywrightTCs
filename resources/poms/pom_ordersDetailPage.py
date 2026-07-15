from library.robot_resource_base import RobotResourceBase


class PomOrdersDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_ordersDetailHeader = "xpath=//h2[@class='mainTitle' and text()='Order Detail']"
        self._variables["loc_ordersDetailHeader"] = self.__loc_ordersDetailHeader
        self.__loc_ordersInvoiceNumberLink = "xpath=//div[contains(@class,'bPageBlock ') and .//h3[text()='Invoices']]//tr[./td/a[text()='NAME']]/th/a    # Replace NAME with the matching account name"
        self._variables["loc_ordersInvoiceNumberLink"] = self.__loc_ordersInvoiceNumberLink
        self.__loc_link_jsonId_pOrdersDetail = "xpath=//div[contains(@class,'bPageBlock') and .//h3[text()='Json_history']]//th[@scope='row']/a"
        self._variables["loc_link_jsonId_pOrdersDetail"] = self.__loc_link_jsonId_pOrdersDetail
        self.__loc_link_jsonHistory_pOrdersDetail = "xpath=//a/span[@class='listTitle' and text()='Json_history']"
        self._variables["loc_link_jsonHistory_pOrdersDetail"] = self.__loc_link_jsonHistory_pOrdersDetail
        self.__loc_invoicesNavLink = "xpath=//a/span[@class='listTitle' and text()='Invoices']"
        self._variables["loc_invoicesNavLink"] = self.__loc_invoicesNavLink
        self.__loc_productsTableFrame = "xpath=//div[./h3[contains(., 'Products')]]/following-sibling::div[1]//iframe"
        self._variables["loc_productsTableFrame"] = self.__loc_productsTableFrame
        self.__loc_productsRowChargeName = "xpath=(//tr[contains(@class, 'dataRow')]/td[4])"
        self._variables["loc_productsRowChargeName"] = self.__loc_productsRowChargeName
        self.__loc_productsRowPriceType = "xpath=(//tr[contains(@class, 'dataRow')]/td[5])"
        self._variables["loc_productsRowPriceType"] = self.__loc_productsRowPriceType
        self.__loc_productsRowUnitPrice = "xpath=(//tr[contains(@class, 'dataRow')]/td[9])"
        self._variables["loc_productsRowUnitPrice"] = self.__loc_productsRowUnitPrice
        self.__loc_tr_cases_pOrdersDetail = "xpath=//h3[contains(text(),'Cases')]/../../../../../..//tr[contains(@class,'dataRow')]"
        self._variables["loc_tr_cases_pOrdersDetail"] = self.__loc_tr_cases_pOrdersDetail
        self.__loc_td_firstCaseNumber_pOrderDeatail = "${loc_tr_cases_pOrdersDetail}//th[1]"
        self._variables["loc_td_firstCaseNumber_pOrderDeatail"] = self.__loc_td_firstCaseNumber_pOrderDeatail
        self.__loc_ordersDetailStatusTextField = "xpath=//tr[./td[text()='Status']]/td[4]/div"
        self._variables["loc_ordersDetailStatusTextField"] = self.__loc_ordersDetailStatusTextField
        self.__loc_btn_updateOrderStatus_pOrderDetail = "css=input[value=\"Update Order Status\"]"
        self._variables["loc_btn_updateOrderStatus_pOrderDetail"] = self.__loc_btn_updateOrderStatus_pOrderDetail
        self.__loc_ordersDetailOrpcLink = "xpath=//a[contains(., 'Order Rate Plan Charges')]"
        self._variables["loc_ordersDetailOrpcLink"] = self.__loc_ordersDetailOrpcLink
        self.__loc_link_orderRatePlanChargesGoToList_pOrdersDetail = "xpath=//div[contains(@class,'listRelatedObject ')][.//h3[contains(text(),'Order Rate')]]//a[contains(text(),'Go to list')]"
        self._variables["loc_link_orderRatePlanChargesGoToList_pOrdersDetail"] = self.__loc_link_orderRatePlanChargesGoToList_pOrdersDetail
        self.__loc_text_cancelSubmissionDate_pOrdersDetail = "xpath=//tr[./td[contains(text(),'Cancellation Submission Date/Time')]]/td[4]"
        self._variables["loc_text_cancelSubmissionDate_pOrdersDetail"] = self.__loc_text_cancelSubmissionDate_pOrdersDetail
        self.__loc_text_serviceEndDate_pOrdersDetail = "xpath=//tr[./td/span[contains(text(),'Service End Date')]]/td/div"
        self._variables["loc_text_serviceEndDate_pOrdersDetail"] = self.__loc_text_serviceEndDate_pOrdersDetail
        self.__loc_btn_edit_pOrdersDetail = "xpath=//div[contains(@class,'pbHeader')]//input[@value=' Edit ']"
        self._variables["loc_btn_edit_pOrdersDetail"] = self.__loc_btn_edit_pOrdersDetail
        self.__locTemplate_btn_action_pOrderDetail = "xpath=//input[contains(@value,'__TEXT__')]"
        self._variables["locTemplate_btn_action_pOrderDetail"] = self.__locTemplate_btn_action_pOrderDetail
        self.__loc_link_baseOrderName_pOrderDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Base Orders')]]//th[contains(@class,'dataCell')]/a"
        self._variables["loc_link_baseOrderName_pOrderDetail"] = self.__loc_link_baseOrderName_pOrderDetail
        self.__loc_link_invoiceNumber_pOrderDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Invoices')]]//th[contains(@class,'dataCell')]/a"
        self._variables["loc_link_invoiceNumber_pOrderDetail"] = self.__loc_link_invoiceNumber_pOrderDetail
        self.__locTemplate_text_firstColumnDetail_pOrderDetail = "xpath=//tr[./td/span[contains(.,'__TEXT__')]]/td[2]"
        self._variables["locTemplate_text_firstColumnDetail_pOrderDetail"] = self.__locTemplate_text_firstColumnDetail_pOrderDetail
        self.__locTemplate_text_detailValue_pOrderDetail = "xpath=//td[contains(.,'__TEXT__')]/following-sibling::td"
        self._variables["locTemplate_text_detailValue_pOrderDetail"] = self.__locTemplate_text_detailValue_pOrderDetail

    def verify_orders_detail_page_loaded(self):
        '''Verify Orders Detail Page Loaded - MIGRATED\nVerifies that the Order Details Page is displayed.'''
        self._log_keyword_start("Verify Orders Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_ordersDetailHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_ordersDetailHeader}", "${WAIT}")
        self._log_step("Run Keyword If    '${BROWSER}' == 'firefox'    Sleep    3s    # Time for page to load")
        self.run_step("Run Keyword If", "'${BROWSER}' == 'firefox'", "Sleep", "3s", "# Time for page to load")
        return None

    def click_order_detail_invoice_number_link(self, accountname= None):
        '''Click Order Detail Invoice Number Link - MIGRATED\nClicks the Invoice Number based on the given Account Name.\n*Argument(s):* ${accountName} - String that will be used to match the Invoice Number'''
        self._log_keyword_start("Click Order Detail Invoice Number Link")
        self.set_var("accountname", accountname)
        self._log_step("Wait Until Element Is Visible    ${loc_invoicesNavLink}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoicesNavLink}")
        self._log_step("Click Element    ${loc_invoicesNavLink}")
        self.run_step("Click Element", "${loc_invoicesNavLink}")
        self._log_step("${locator}=    Replace String    ${loc_ordersInvoiceNumberLink}    NAME    ${accountName}")
        _result = self.run_step("Replace String", "${loc_ordersInvoiceNumberLink}", "NAME", "${accountName}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_json_id_link_on_order_detail_page(self):
        '''Click Json Id Link On Order Detail Page - MIGRATED\nClicks the first Json_id link in the Json_history section of the page.'''
        self._log_keyword_start("Click Json Id Link On Order Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_jsonHistory_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_jsonHistory_pOrdersDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_jsonHistory_pOrdersDetail}")
        self.run_step("Click Element", "${loc_link_jsonHistory_pOrdersDetail}")
        self._log_step("Wait Until Element Is Visible    ${loc_link_jsonId_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_jsonId_pOrdersDetail}", "${WAIT}")
        self._log_step("${jsonID}=    Get Text    ${loc_link_jsonId_pOrdersDetail}")
        _result = self.run_step("Get Text", "${loc_link_jsonId_pOrdersDetail}")
        self.set_var("jsonID", _result)
        self._log_step("Click Element    ${loc_link_jsonId_pOrdersDetail}")
        self.run_step("Click Element", "${loc_link_jsonId_pOrdersDetail}")
        self._log_step("Return From Keyword    ${jsonID}")
        self.run_step("Return From Keyword", "${jsonID}")
        return None

    def get_recurring_price_type_on_orders_detail_page(self):
        '''Get Recurring Price Type On Orders Detail Page - MIGRATED\nReturns one of the following numbers based on the Price Type for the Recurring Fee\n'Monthly'=1, Quarterly=4, Semi Annual=6, Annual=12'''
        self._log_keyword_start("Get Recurring Price Type On Orders Detail Page")
        self._log_step("${priceType}=    Set Variable    ${0.0}")
        _result = self.run_step("Set Variable", "${0.0}")
        self.set_var("priceType", _result)
        self._log_step("${priceDict}=    Create Dictionary    Monthly=${1.0}    Quarterly=${4.0}    Semi Annual=${6.0}    Annual=${12.0}")
        _result = self.run_step("Create Dictionary", "Monthly=${1.0}", "Quarterly=${4.0}", "Semi Annual=${6.0}", "Annual=${12.0}")
        self.set_var("priceDict", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_productsTableFrame}")
        self.run_step("Wait Until Element Is Visible", "${loc_productsTableFrame}")
        self._log_step("Select Frame    ${loc_productsTableFrame}")
        self.run_step("Select Frame", "${loc_productsTableFrame}")
        self._log_step("Wait Until Element Is Visible    ${loc_productsRowChargeName}")
        self.run_step("Wait Until Element Is Visible", "${loc_productsRowChargeName}")
        self._log_step("${count}=    Get Element Count    ${loc_productsRowChargeName}")
        _result = self.run_step("Get Element Count", "${loc_productsRowChargeName}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count} + 1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count} + 1")
        self._log_step("${text}=    Get Text    ${loc_productsRowChargeName}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_productsRowChargeName}\\[${index}]")
        self.set_var("text", _result)
        self._log_step("${isRecurring}=    Run Keyword And Return Status    Should Contain    ${text}    Recurring    ignore_case=True")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${text}", "Recurring", "ignore_case=True")
        self.set_var("isRecurring", _result)
        self._log_step("Continue For Loop If    ${isRecurring}==${False}")
        self.run_step("Continue For Loop If", "${isRecurring}==${False}")
        self._log_step("${priceTypeText}=    Get Text    ${loc_productsRowPriceType}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_productsRowPriceType}\\[${index}]")
        self.set_var("priceTypeText", _result)
        self._log_step("${priceType}=    Set Variable    ${priceDict['${priceTypeText}']}")
        _result = self.run_step("Set Variable", "${priceDict['${priceTypeText}']}")
        self.set_var("priceType", _result)
        self._log_step("Exit For Loop")
        self.run_step("Exit For Loop")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        self._log_step("Return From Keyword    ${priceType}")
        self.run_step("Return From Keyword", "${priceType}")
        return None

    def get_number_of_cases_on_order_detail_page(self):
        '''Get Number Of Cases On Order Detail Page - MIGRATED\nReturns the number of cases in the Cases table'''
        self._log_keyword_start("Get Number Of Cases On Order Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_tr_cases_pOrdersDetail}    ${WAIT}    Cases did not load (${loc_tr_cases_pOrdersDetail})")
        self.run_step("Wait Until Element Is Visible", "${loc_tr_cases_pOrdersDetail}", "${WAIT}", "Cases did not load (${loc_tr_cases_pOrdersDetail})")
        self._log_step("${count}    Get Element Count    ${loc_tr_cases_pOrdersDetail}")
        _result = self.run_step("Get Element Count", "${loc_tr_cases_pOrdersDetail}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_first_case_number_on_order_detail_page(self):
        '''Click First Case Number On Order Detail Page - MIGRATED\nClicks the case number for the first case in the Cases table'''
        self._log_keyword_start("Click First Case Number On Order Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_td_firstCaseNumber_pOrderDeatail}    ${WAIT}    First Case Number did not load (${loc_td_firstCaseNumber_pOrderDeatail})")
        self.run_step("Wait Until Element Is Visible", "${loc_td_firstCaseNumber_pOrderDeatail}", "${WAIT}", "First Case Number did not load (${loc_td_firstCaseNumber_pOrderDeatail})")
        self._log_step("Click Element    ${loc_td_firstCaseNumber_pOrderDeatail}")
        self.run_step("Click Element", "${loc_td_firstCaseNumber_pOrderDeatail}")
        return None

    def get_current_order_status_on_orders_detail_page(self):
        '''Get Current Order Status On Orders Detail Page - MIGRATED\nReturns the current Status in the Orders Detail page'''
        self._log_keyword_start("Get Current Order Status On Orders Detail Page")
        self._log_step("wait until element is visible    ${loc_ordersDetailStatusTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_ordersDetailStatusTextField}", "${WAIT}")
        self._log_step("${text}=    get text    ${loc_ordersDetailStatusTextField}")
        _result = self.run_step("get text", "${loc_ordersDetailStatusTextField}")
        self.set_var("text", _result)
        self._log_step("[Return]    ${text}")
        self.run_step("[Return]", "${text}")
        return None

    def click_update_order_status_on_orders_detail_page(self):
        '''Click Update Order Status On Orders Detail Page - MIGRATED'''
        self._log_keyword_start("Click Update Order Status On Orders Detail Page")
        self._log_step("wait until element is visible    ${loc_btn_updateOrderStatus_pOrderDetail}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_btn_updateOrderStatus_pOrderDetail}", "${WAIT}")
        self._log_step("click element    ${loc_btn_updateOrderStatus_pOrderDetail}")
        self.run_step("click element", "${loc_btn_updateOrderStatus_pOrderDetail}")
        return None

    def click_order_rate_plan_charges_link_on_orders_detail_page(self):
        '''Click Order Rate Plan Charges Link On Orders Detail Page - MIGRATED\nClicks the Order Rate Plan Charges link'''
        self._log_keyword_start("Click Order Rate Plan Charges Link On Orders Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_ordersDetailOrpcLink}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_ordersDetailOrpcLink}", "${WAIT}")
        self._log_step("Click Element    ${loc_ordersDetailOrpcLink}")
        self.run_step("Click Element", "${loc_ordersDetailOrpcLink}")
        return None

    def get_service_end_date_field_on_orders_detail_page(self):
        '''Get Service End Date Field On Orders Detail Page - MIGRATED\nReturns service end date on orders detail page\n*Returns:*\n- ${date} - Service end date'''
        self._log_keyword_start("Get Service End Date Field On Orders Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_serviceEndDate_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_serviceEndDate_pOrdersDetail}", "${WAIT}")
        self._log_step("${date}    Get Text    ${loc_text_serviceEndDate_pOrdersDetail}")
        _result = self.run_step("Get Text", "${loc_text_serviceEndDate_pOrdersDetail}")
        self.set_var("date", _result)
        self._log_step("Return From Keyword    ${date}")
        self.run_step("Return From Keyword", "${date}")
        return None

    def click_go_to_list_in_order_rate_plan_charge_on_orders_detail_page(self):
        '''Click Go To List In Order Rate Plan Charge On Orders Detail Page - MIGRATED\nClicks "go to list" button in order rate plan charges section on orders detail page'''
        self._log_keyword_start("Click Go To List In Order Rate Plan Charge On Orders Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_orderRatePlanChargesGoToList_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_orderRatePlanChargesGoToList_pOrdersDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_orderRatePlanChargesGoToList_pOrdersDetail}")
        self.run_step("Click Element", "${loc_link_orderRatePlanChargesGoToList_pOrdersDetail}")
        return None

    def get_cancel_submission_date_on_order_detail_page(self):
        '''Get Cancel Submission Date On Order Detail Page - MIGRATED\nGets invoice date on invoice detail page\n*Returns:*\n- ${date} - Value of the field'''
        self._log_keyword_start("Get Cancel Submission Date On Order Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_cancelSubmissionDate_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_cancelSubmissionDate_pOrdersDetail}", "${WAIT}")
        self._log_step("${date}    Get Text    ${loc_text_cancelSubmissionDate_pOrdersDetail}")
        _result = self.run_step("Get Text", "${loc_text_cancelSubmissionDate_pOrdersDetail}")
        self.set_var("date", _result)
        self._log_step("@{date}    Split String    ${date}    ${SPACE}")
        _result = self.run_step("Split String", "${date}", "${SPACE}")
        self.set_var("date", _result)
        self._log_step("Return From Keyword    ${date}[0]")
        self.run_step("Return From Keyword", "${date}[0]")
        return None

    def click_edit_btn_on_orders_detail_page(self):
        '''Click Edit Btn On Orders Detail Page - MIGRATED\nClicks edit button on orders detail page'''
        self._log_keyword_start("Click Edit Btn On Orders Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_edit_pOrdersDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_edit_pOrdersDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_edit_pOrdersDetail}")
        self.run_step("Click Element", "${loc_btn_edit_pOrdersDetail}")
        return None

    def click_action_btn_on_order_detail_page(self, action= None):
        '''Click Action Btn On Order Detail Page - MIGRATED\nClicks the button beside order detail header by text on order detail page\n*Argument:*\n- ${action} - Text of btn to click'''
        self._log_keyword_start("Click Action Btn On Order Detail Page")
        self.set_var("action", action)
        self._log_step("${btn_action_pOrderDetail}    Replace String    ${locTemplate_btn_action_pOrderDetail}    __TEXT__    ${action}")
        _result = self.run_step("Replace String", "${locTemplate_btn_action_pOrderDetail}", "__TEXT__", "${action}")
        self.set_var("btn_action_pOrderDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_action_pOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btn_action_pOrderDetail}", "${WAIT}")
        self._log_step("FOR    ${index}    IN RANGE    15")
        self.run_step("FOR", "${index}", "IN RANGE", "15")
        self._log_step("Click Element    ${btn_action_pOrderDetail}")
        self.run_step("Click Element", "${btn_action_pOrderDetail}")
        self._log_step("${hasAlert}    Run Keyword And Return Status    Wait Until Keyword Succeeds    30s    5s    Alert Should Be Present")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "30s", "5s", "Alert Should Be Present")
        self.set_var("hasAlert", _result)
        self._log_step("Return From Keyword If    \"${hasAlert}\" == \"${False}\"")
        self.run_step("Return From Keyword If", "\"${hasAlert}\" == \"${False}\"")
        self._log_step("Sleep    60s")
        self.run_step("Sleep", "60s")
        self._log_step("END")
        self.run_step("END")
        return None

    def click_base_order_name_link_on_orders_detail_page(self):
        '''Click Base Order Name Link On Orders Detail Page - MIGRATED\nClicks base order name link on orders detail page'''
        self._log_keyword_start("Click Base Order Name Link On Orders Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_baseOrderName_pOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_baseOrderName_pOrderDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_baseOrderName_pOrderDetail}")
        self.run_step("Click Element", "${loc_link_baseOrderName_pOrderDetail}")
        return None

    def click_invoice_number_link_on_order_detail_page(self):
        '''Click Invoice Number Link On Order Detail Page - MIGRATED\nClicks invoice number link on orders detail page'''
        self._log_keyword_start("Click Invoice Number Link On Order Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_invoiceNumber_pOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_invoiceNumber_pOrderDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_invoiceNumber_pOrderDetail}")
        self.run_step("Click Element", "${loc_link_invoiceNumber_pOrderDetail}")
        return None

    def get_first_column_value_on_order_detail_page(self, detail= None):
        '''Get First Column Value On Order Detail Page - MIGRATED\nReturns value of detail in the first column on orders detail page\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get First Column Value On Order Detail Page")
        self.set_var("detail", detail)
        self._log_step("${text_firstColumnDetail_pOrderDetail}    Replace String    ${locTemplate_text_firstColumnDetail_pOrderDetail}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_firstColumnDetail_pOrderDetail}", "__TEXT__", "${detail}")
        self.set_var("text_firstColumnDetail_pOrderDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${text_firstColumnDetail_pOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${text_firstColumnDetail_pOrderDetail}", "${WAIT}")
        self._log_step("${value}    Get Text    ${text_firstColumnDetail_pOrderDetail}")
        _result = self.run_step("Get Text", "${text_firstColumnDetail_pOrderDetail}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def get_detail_value_on_order_detail_page(self, detail= None):
        '''Get Detail Value On Order Detail Page - MIGRATED\nReturns value of detail in on orders detail page\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get Detail Value On Order Detail Page")
        self.set_var("detail", detail)
        self._log_step("${text_detail_pOrderDetail}    Replace String    ${locTemplate_text_detailValue_pOrderDetail}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_detailValue_pOrderDetail}", "__TEXT__", "${detail}")
        self.set_var("text_detail_pOrderDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${text_detail_pOrderDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${text_detail_pOrderDetail}", "${WAIT}")
        self._log_step("${value}    Get Text    ${text_detail_pOrderDetail}")
        _result = self.run_step("Get Text", "${text_detail_pOrderDetail}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None
