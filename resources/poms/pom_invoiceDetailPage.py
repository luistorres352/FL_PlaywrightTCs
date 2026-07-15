from library.robot_resource_base import RobotResourceBase


class PomInvoiceDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_invoiceDetailHeader = "xpath=//h2[@class='mainTitle' and text()='Invoice Detail']"
        self._variables["loc_invoiceDetailHeader"] = self.__loc_invoiceDetailHeader
        self.__loc_invoiceDetailCreditButton = "css=td#topButtonRow input[name='credit']"
        self._variables["loc_invoiceDetailCreditButton"] = self.__loc_invoiceDetailCreditButton
        self.__loc_invoiceDetailCriaText = "xpath=//tr[./td/span[text()='CRIA']]//td[@class='dataCol col02']"
        self._variables["loc_invoiceDetailCriaText"] = self.__loc_invoiceDetailCriaText
        self.__loc_invoiceDialog = "css=iframe#theIframe"
        self._variables["loc_invoiceDialog"] = self.__loc_invoiceDialog
        self.__loc_invoiceDialogCreditReasonDropdown = "xpath=//th[./label[text()='Credit Reason']]/following-sibling::td/select"
        self._variables["loc_invoiceDialogCreditReasonDropdown"] = self.__loc_invoiceDialogCreditReasonDropdown
        self.__loc_invoiceDialogCreditPaymentInput = "xpath=//th[./label[text()='Credit Payment Amount']]/following-sibling::td//input"
        self._variables["loc_invoiceDialogCreditPaymentInput"] = self.__loc_invoiceDialogCreditPaymentInput
        self.__loc_invoiceDialogNotesInput = "css=div.requiredInput textarea"
        self._variables["loc_invoiceDialogNotesInput"] = self.__loc_invoiceDialogNotesInput
        self.__loc_invoiceDialogConfirmButton = "css=input[value='Confirm']"
        self._variables["loc_invoiceDialogConfirmButton"] = self.__loc_invoiceDialogConfirmButton
        self.__loc_invoiceDialogCreatedPaymentButton = "css=center input"
        self._variables["loc_invoiceDialogCreatedPaymentButton"] = self.__loc_invoiceDialogCreatedPaymentButton
        self.__loc_invoiceStatus = "xpath=//tr[./td[contains(., 'Invoice Status')]]/td[4]"
        self._variables["loc_invoiceStatus"] = self.__loc_invoiceStatus
        self.__loc_invoicePaymentAllocationPaymentType = "xpath=(//tr[./th[contains(., 'PA-')]]/td[7])    #Selects first Payment Allocation by default"
        self._variables["loc_invoicePaymentAllocationPaymentType"] = self.__loc_invoicePaymentAllocationPaymentType
        self.__loc_invoicePaymentAllocationCreditReason = "xpath=//div[contains(@class,'bPageBlock')][.//h3[contains(text(),'Payments')]]//tr[contains(@class,'dataRow')]//td[10]    #Selects first Payment Allocation by default"
        self._variables["loc_invoicePaymentAllocationCreditReason"] = self.__loc_invoicePaymentAllocationCreditReason
        self.__loc_virtualTerminalPopup = "css=#opppopup"
        self._variables["loc_virtualTerminalPopup"] = self.__loc_virtualTerminalPopup
        self.__loc_virtualTerminalIframe = "css=#iframeContentId"
        self._variables["loc_virtualTerminalIframe"] = self.__loc_virtualTerminalIframe
        self.__loc_virtualTerminalCreditCardPaymentButton = "xpath=//input[@value='CreditCard Payment']"
        self._variables["loc_virtualTerminalCreditCardPaymentButton"] = self.__loc_virtualTerminalCreditCardPaymentButton
        self.__loc_virtualTerminalCardNumberField = "xpath=//td[contains(., 'Card Number')]/following-sibling::td//input"
        self._variables["loc_virtualTerminalCardNumberField"] = self.__loc_virtualTerminalCardNumberField
        self.__loc_virtualTerminalNameOnCardField = "xpath=//td[contains(., 'Name on Card')]/following-sibling::td//input"
        self._variables["loc_virtualTerminalNameOnCardField"] = self.__loc_virtualTerminalNameOnCardField
        self.__loc_virtualTerminalCardType = "xpath=//td[contains(., 'Card Type')]/following-sibling::td//select"
        self._variables["loc_virtualTerminalCardType"] = self.__loc_virtualTerminalCardType
        self.__loc_virtualTerminalCvvField = "xpath=//td[contains(., 'CVV')]/following-sibling::td//input"
        self._variables["loc_virtualTerminalCvvField"] = self.__loc_virtualTerminalCvvField
        self.__loc_virtualTerminalCardExpiryMonth = "xpath=(//td[contains(., 'Card Expiry Date')]/following-sibling::td//select)[1]"
        self._variables["loc_virtualTerminalCardExpiryMonth"] = self.__loc_virtualTerminalCardExpiryMonth
        self.__loc_virtualTerminalCardExpiryYear = "xpath=(//td[contains(., 'Card Expiry Date')]/following-sibling::td//select)[2]"
        self._variables["loc_virtualTerminalCardExpiryYear"] = self.__loc_virtualTerminalCardExpiryYear
        self.__loc_virtualTerminalSavePaymentDetails = "xpath=//td[contains(., 'Save')]/following-sibling::td//select"
        self._variables["loc_virtualTerminalSavePaymentDetails"] = self.__loc_virtualTerminalSavePaymentDetails
        self.__loc_virtualTerminalSubmitPaymentButton = "xpath=//input[@value='Submit Payment']"
        self._variables["loc_virtualTerminalSubmitPaymentButton"] = self.__loc_virtualTerminalSubmitPaymentButton
        self.__loc_virtualTerminalCloseAndRefreshButton = "xpath=//input[@value='Close And Refresh']"
        self._variables["loc_virtualTerminalCloseAndRefreshButton"] = self.__loc_virtualTerminalCloseAndRefreshButton
        self.__loc_paymentStatus = "xpath=//tr[./td[contains(., 'Payment Status')]]/td[4]"
        self._variables["loc_paymentStatus"] = self.__loc_paymentStatus
        self.__loc_paymentAllocationAmount = "xpath=(//tr[./th[contains(., 'PA-')]]/td[5])    # Selects first Payment Allocation by default"
        self._variables["loc_paymentAllocationAmount"] = self.__loc_paymentAllocationAmount
        self.__loc_transactionAmount = "xpath=(//tr[./th[contains(., 'TRX-')]]/td[4])    # Selects first transaction by default"
        self._variables["loc_transactionAmount"] = self.__loc_transactionAmount
        self.__loc_invoiceDetailVirtualTerminalButton = "css=td#topButtonRow input[title='Virtual Terminal']"
        self._variables["loc_invoiceDetailVirtualTerminalButton"] = self.__loc_invoiceDetailVirtualTerminalButton
        self.__loc_paymentsNumberLink = "xpath=//div[@class='pbHeader' and .//h3[.='Payments']]/following-sibling::div[@class='pbBody']//tr[contains(@class, 'dataRow')]/th[.='_COMPANY_']/following-sibling::td[1]/a"
        self._variables["loc_paymentsNumberLink"] = self.__loc_paymentsNumberLink
        self.__loc_text_CRIA_pInvoiceDetail = "xpath=//tr[./td[./span[contains(.,'CRIA')]]]//td[2]"
        self._variables["loc_text_CRIA_pInvoiceDetail"] = self.__loc_text_CRIA_pInvoiceDetail
        self.__loc_text_chargeStartDate_pInvoiceDetail = "xpath=//tr[contains(@class,'dataRow ')]//td[6]"
        self._variables["loc_text_chargeStartDate_pInvoiceDetail"] = self.__loc_text_chargeStartDate_pInvoiceDetail
        self.__loc_text_cancelPaymentAmount_pInvoiceDetail = "xpath=//tr[contains(@class,'dataRow')][./td[contains(text(),'Cancel')]]//td[6]"
        self._variables["loc_text_cancelPaymentAmount_pInvoiceDetail"] = self.__loc_text_cancelPaymentAmount_pInvoiceDetail
        self.__loc_text_invoiceDate_pInvoiceDetail = "xpath=//tr[./td[contains(text(),'Invoice Date')]]//td[4]"
        self._variables["loc_text_invoiceDate_pInvoiceDetail"] = self.__loc_text_invoiceDate_pInvoiceDetail
        self.__loc_text_suspensionPaymentAmount_pInvoiceDetail = "xpath=//tr[contains(@class,'dataRow')][./td[contains(text(),'Suspension')]]//td[6]"
        self._variables["loc_text_suspensionPaymentAmount_pInvoiceDetail"] = self.__loc_text_suspensionPaymentAmount_pInvoiceDetail
        self.__loc_text_paymentAllocationCreditDebit_pInvoiceDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Payment Allocations')]]//td[contains(@class,'dataCell')][7]"
        self._variables["loc_text_paymentAllocationCreditDebit_pInvoiceDetail"] = self.__loc_text_paymentAllocationCreditDebit_pInvoiceDetail
        self.__loc_text_paymentsAllocatedAmount_pInvoiceDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Payment Allocations')]]//td[contains(@class,'dataCell')][4]"
        self._variables["loc_text_paymentsAllocatedAmount_pInvoiceDetail"] = self.__loc_text_paymentsAllocatedAmount_pInvoiceDetail
        self.__loc_text_NCRIA_pInvoiceDetail = "xpath=//tr[./td[./span[contains(.,'NCRIA')]]]//td[2]"
        self._variables["loc_text_NCRIA_pInvoiceDetail"] = self.__loc_text_NCRIA_pInvoiceDetail
        self.__loc_link_paymentAllocation_pInvoiceDetail = "xpath=//div[contains(@class,'bPageBlock')][.//h3[contains(text(),'Payment Allocations')]]//tr[contains(@class,'dataRow')]/th/a"
        self._variables["loc_link_paymentAllocation_pInvoiceDetail"] = self.__loc_link_paymentAllocation_pInvoiceDetail
        self.__loc_text_paymentAllocationCreditDebit_pInvoiceDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Payment Allocations')]]//td[contains(@class,'dataCell')][7]"
        self._variables["loc_text_paymentAllocationCreditDebit_pInvoiceDetail"] = self.__loc_text_paymentAllocationCreditDebit_pInvoiceDetail
        self.__loc_text_paymentsAllocatedAmount_pInvoiceDetail = "xpath=//div[contains(@class,'bPageBlock ')][.//h3[contains(text(),'Payment Allocations')]]//td[contains(@class,'dataCell')][4]"
        self._variables["loc_text_paymentsAllocatedAmount_pInvoiceDetail"] = self.__loc_text_paymentsAllocatedAmount_pInvoiceDetail

    def verify_invoice_detail_page_loaded(self):
        '''Verify Invoice Detail Page Loaded - MIGRATED\nVerifies the Invoice Detail page is displayed.'''
        self._log_keyword_start("Verify Invoice Detail Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDetailHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDetailHeader}", "${WAIT}")
        return None

    def click_invoice_detail_credit_button(self):
        '''Click Invoice Detail Credit Button - MIGRATED\nClicks the Credit button in the Invoice Detail page and verifies a dialog appears.'''
        self._log_keyword_start("Click Invoice Detail Credit Button")
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDetailCreditButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDetailCreditButton}")
        self._log_step("${locator}=    Remove String    ${loc_invoiceDetailCreditButton}    css=")
        _result = self.run_step("Remove String", "${loc_invoiceDetailCreditButton}", "css=")
        self.set_var("locator", _result)
        self._log_step("Execute Javascript    var element = document.querySelector(\"${locator}\"); element.click();    # Issues with clicking in Firefox")
        self.run_step("Execute Javascript", "var element = document.querySelector(\"${locator}\"); element.click();", "# Issues with clicking in Firefox")
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialog}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialog}", "${WAIT}")
        return None

    def select_invoice_dialog_credit_reason_option(self, option= None):
        '''Select Invoice Dialog Credit Reason Option - MIGRATED\nSelects a given option from the Credit Reason dropdown in the dialog from the Invoice Detail page.\n*Argument(s):* ${option} - String of the option in the Credit Reason dropdown'''
        self._log_keyword_start("Select Invoice Dialog Credit Reason Option")
        self.set_var("option", option)
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialogCreditReasonDropdown}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialogCreditReasonDropdown}")
        self._log_step("Select From List    ${loc_invoiceDialogCreditReasonDropdown}    ${option}")
        self.run_step("Select From List", "${loc_invoiceDialogCreditReasonDropdown}", "${option}")
        return None

    def enter_invoice_dialog_credit_payment_amount(self, amount= None):
        '''Enter Invoice Dialog Credit Payment Amount - MIGRATED\nEnters a given amount in the Credit Payment Amount input of the Credit Payment dialog.\n*Argument(s):* ${amount} - A string of the amount to be entered.'''
        self._log_keyword_start("Enter Invoice Dialog Credit Payment Amount")
        self.set_var("amount", amount)
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialogCreditPaymentInput}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialogCreditPaymentInput}")
        self._log_step("Input Text    ${loc_invoiceDialogCreditPaymentInput}    ${amount}")
        self.run_step("Input Text", "${loc_invoiceDialogCreditPaymentInput}", "${amount}")
        return None

    def enter_invoice_dialog_notes(self, notes= None):
        '''Enter Invoice Dialog Notes - MIGRATED\nEnters a given string into the Notes section in the Invoice dialog\n*Argument(s):* ${notes} - String that will be entered in the Notes input'''
        self._log_keyword_start("Enter Invoice Dialog Notes")
        self.set_var("notes", notes)
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialogNotesInput}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialogNotesInput}")
        self._log_step("Input Text    ${loc_invoiceDialogNotesInput}    ${notes}")
        self.run_step("Input Text", "${loc_invoiceDialogNotesInput}", "${notes}")
        return None

    def click_invoice_dialog_confirm_button(self):
        '''Click Invoice Dialog Confirm Button - MIGRATED\nClicks the Confirm button in the Invoice dialog.'''
        self._log_keyword_start("Click Invoice Dialog Confirm Button")
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialogConfirmButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialogConfirmButton}")
        self._log_step("Click Element    ${loc_invoiceDialogConfirmButton}")
        self.run_step("Click Element", "${loc_invoiceDialogConfirmButton}")
        self._log_step("Wait Until Element Is Not Visible    ${loc_invoiceDialog}")
        self.run_step("Wait Until Element Is Not Visible", "${loc_invoiceDialog}")
        return None

    def enter_invoice_credit_payment(self, amount= None, reason= None, notes= None):
        '''Enter Invoice Credit Payment - MIGRATED\nEnters the given fields in the Credit Payment dialog of the Invoice Detail page.\n*Argument(s):*\n| ${amount} | String of the amount |\n| ${reason} | String of the reason \ |\n| ${notes} | String of the note |'''
        self._log_keyword_start("Enter Invoice Credit Payment")
        self.set_var("amount", amount)
        self.set_var("reason", reason)
        self.set_var("notes", notes)
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDialog}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDialog}")
        self._log_step("Select Frame    ${loc_invoiceDialog}")
        self.run_step("Select Frame", "${loc_invoiceDialog}")
        self._log_step("Enter Invoice Dialog Credit Payment Amount    ${amount}")
        self.run_step("Enter Invoice Dialog Credit Payment Amount", "${amount}")
        self._log_step("Select Invoice Dialog Credit Reason Option    ${reason}")
        self.run_step("Select Invoice Dialog Credit Reason Option", "${reason}")
        self._log_step("Enter Invoice Dialog Notes    ${notes}")
        self.run_step("Enter Invoice Dialog Notes", "${notes}")
        self._log_step("Click Invoice Dialog Confirm Button")
        self.run_step("Click Invoice Dialog Confirm Button")
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        self._log_step("Sleep    60s    # Need time for the Json_Message to be entered. Not a known time for it to be entered.")
        self.run_step("Sleep", "60s", "# Need time for the Json_Message to be entered. Not a known time for it to be entered.")
        return None

    def verify_invoice_status(self, status= None):
        '''Verify Invoice Status - MIGRATED\nChecks the Invoice Status and compares it to the given status'''
        self._log_keyword_start("Verify Invoice Status")
        self.set_var("status", status)
        self._log_step("wait until element is visible    ${loc_invoiceStatus}")
        self.run_step("wait until element is visible", "${loc_invoiceStatus}")
        self._log_step("${text}=    get text    ${loc_invoiceStatus}")
        _result = self.run_step("get text", "${loc_invoiceStatus}")
        self.set_var("text", _result)
        self._log_step("Should Be Equal As Strings    ${text}    ${status}    ignore_case=${TRUE}")
        self.run_step("Should Be Equal As Strings", "${text}", "${status}", "ignore_case=${TRUE}")
        return None

    def verify_payment_allocation_payment_type(self, paymenttype= None):
        '''Verify Payment Allocation Payment Type - MIGRATED\nChecks the Payment Allocation Payment Type and compares it to the given payment type'''
        self._log_keyword_start("Verify Payment Allocation Payment Type")
        self.set_var("paymenttype", paymenttype)
        self._log_step("wait until element is visible    ${loc_invoicePaymentAllocationPaymentType}")
        self.run_step("wait until element is visible", "${loc_invoicePaymentAllocationPaymentType}")
        self._log_step("${text}=    get text    ${loc_invoicePaymentAllocationPaymentType}")
        _result = self.run_step("get text", "${loc_invoicePaymentAllocationPaymentType}")
        self.set_var("text", _result)
        self._log_step("Should Be Equal As Strings    ${text}    ${paymentType}    ignore_case=${TRUE}")
        self.run_step("Should Be Equal As Strings", "${text}", "${paymentType}", "ignore_case=${TRUE}")
        return None

    def verify_payment_allocation_credit_reason(self, creditreason= None):
        '''Verify Payment Allocation Credit Reason - MIGRATED\nChecks the Payment Allocation Credit Reason and compares it to the given credit reason'''
        self._log_keyword_start("Verify Payment Allocation Credit Reason")
        self.set_var("creditreason", creditreason)
        self._log_step("wait until element is visible    ${loc_invoicePaymentAllocationCreditReason}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_invoicePaymentAllocationCreditReason}", "${WAIT}")
        self._log_step("${text}=    get text    ${loc_invoicePaymentAllocationCreditReason}")
        _result = self.run_step("get text", "${loc_invoicePaymentAllocationCreditReason}")
        self.set_var("text", _result)
        self._log_step("Should Be Equal As Strings    ${text}    ${creditReason}    ignore_case=${TRUE}")
        self.run_step("Should Be Equal As Strings", "${text}", "${creditReason}", "ignore_case=${TRUE}")
        return None

    def click_invoice_detail_virtual_terminal_button(self):
        '''Click Invoice Detail Virtual Terminal Button - MIGRATED\nClick Virtual Terminal button'''
        self._log_keyword_start("Click Invoice Detail Virtual Terminal Button")
        self._log_step("wait until element is visible    ${loc_invoiceDetailVirtualTerminalButton}")
        self.run_step("wait until element is visible", "${loc_invoiceDetailVirtualTerminalButton}")
        self._log_step("click element    ${loc_invoiceDetailVirtualTerminalButton}")
        self.run_step("click element", "${loc_invoiceDetailVirtualTerminalButton}")
        return None

    def verify_virtual_terminal_popup_loaded(self):
        '''Verify Virtual Terminal Popup Loaded - MIGRATED\nVerify the Virtual Terminal popup loaded'''
        self._log_keyword_start("Verify Virtual Terminal Popup Loaded")
        self._log_step("Wait Until Keyword Succeeds    60s    1s    Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Wait Until Keyword Succeeds", "60s", "1s", "Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCreditCardPaymentButton}    30s")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCreditCardPaymentButton}", "30s")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def click_credit_card_payment_button(self):
        '''Click Credit Card Payment Button - MIGRATED\nClicks the Credit Card Payment button in Virtual Terminal'''
        self._log_keyword_start("Click Credit Card Payment Button")
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCreditCardPaymentButton}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCreditCardPaymentButton}")
        self._log_step("click element    ${loc_virtualTerminalCreditCardPaymentButton}")
        self.run_step("click element", "${loc_virtualTerminalCreditCardPaymentButton}")
        self._log_step("sleep    2s    # Let next window load")
        self.run_step("sleep", "2s", "# Let next window load")
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        return None

    def input_card_number_in_virtual_terminal(self, cardnumber= None):
        '''Input Card Number In Virtual Terminal - MIGRATED\nInputs the given card number for card in Virtual Terminal'''
        self._log_keyword_start("Input Card Number In Virtual Terminal")
        self.set_var("cardnumber", cardnumber)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCardNumberField}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCardNumberField}")
        self._log_step("input text    ${loc_virtualTerminalCardNumberField}    ${cardNumber}")
        self.run_step("input text", "${loc_virtualTerminalCardNumberField}", "${cardNumber}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def input_name_on_card_in_virtual_terminal(self, nameoncard= None):
        '''Input Name On Card In Virtual Terminal - MIGRATED\nInputs the given name on card for card in Virtual Terminal'''
        self._log_keyword_start("Input Name On Card In Virtual Terminal")
        self.set_var("nameoncard", nameoncard)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalNameOnCardField}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalNameOnCardField}")
        self._log_step("input text    ${loc_virtualTerminalNameOnCardField}    ${nameOnCard}")
        self.run_step("input text", "${loc_virtualTerminalNameOnCardField}", "${nameOnCard}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def select_card_type_in_virtual_terminal(self, cardtype= None):
        '''Select Card Type In Virtual Terminal - MIGRATED\nSelects the given card type for card in Virtual Terminal'''
        self._log_keyword_start("Select Card Type In Virtual Terminal")
        self.set_var("cardtype", cardtype)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCardType}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCardType}")
        self._log_step("Select From List By Value    ${loc_virtualTerminalCardType}    ${cardType}")
        self.run_step("Select From List By Value", "${loc_virtualTerminalCardType}", "${cardType}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def input_cvv_in_virtual_terminal(self, cvv= None):
        '''Input CVV In Virtual Terminal - MIGRATED\nInputs the given cvv for card in Virtual Terminal'''
        self._log_keyword_start("Input CVV In Virtual Terminal")
        self.set_var("cvv", cvv)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCvvField}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCvvField}")
        self._log_step("input text    ${loc_virtualTerminalCvvField}    ${cvv}")
        self.run_step("input text", "${loc_virtualTerminalCvvField}", "${cvv}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def select_card_expiry_date_in_virtual_terminal(self, month= None, year= None):
        '''Select Card Expiry Date In Virtual Terminal - MIGRATED\nSelects the given month and year for card expiry date in Virtual Terminal'''
        self._log_keyword_start("Select Card Expiry Date In Virtual Terminal")
        self.set_var("month", month)
        self.set_var("year", year)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalCardExpiryMonth}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalCardExpiryMonth}")
        self._log_step("Select From List By Value    ${loc_virtualTerminalCardExpiryMonth}    ${month}")
        self.run_step("Select From List By Value", "${loc_virtualTerminalCardExpiryMonth}", "${month}")
        self._log_step("Select From List By Value    ${loc_virtualTerminalCardExpiryYear}    ${year}")
        self.run_step("Select From List By Value", "${loc_virtualTerminalCardExpiryYear}", "${year}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def save_payment_details_in_virtual_terminal(self, option= "yes"):
        '''Save Payment Details In Virtual Terminal - MIGRATED\nSelects the given option to save payment details in Virtual Terminal'''
        self._log_keyword_start("Save Payment Details In Virtual Terminal")
        self.set_var("option", option)
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalSavePaymentDetails}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalSavePaymentDetails}")
        self._log_step("Select From List By Value    ${loc_virtualTerminalSavePaymentDetails}    ${option}")
        self.run_step("Select From List By Value", "${loc_virtualTerminalSavePaymentDetails}", "${option}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def click_submit_payment_in_virtual_terminal(self):
        '''Click Submit Payment In Virtual Terminal - MIGRATED\nClicks the Click Submit button in Virtual Terminal'''
        self._log_keyword_start("Click Submit Payment In Virtual Terminal")
        self._log_step("Select Frame    ${loc_virtualTerminalIframe}")
        self.run_step("Select Frame", "${loc_virtualTerminalIframe}")
        self._log_step("wait until element is visible    ${loc_virtualTerminalSubmitPaymentButton}")
        self.run_step("wait until element is visible", "${loc_virtualTerminalSubmitPaymentButton}")
        self._log_step("click element    ${loc_virtualTerminalSubmitPaymentButton}")
        self.run_step("click element", "${loc_virtualTerminalSubmitPaymentButton}")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def fill_out_and_submit_credit_info_in_virtual_terminal(self, informationdict= None):
        '''Fill Out And Submit Credit Info In Virtual Terminal - MIGRATED\nFills out and submits credit information in Virtual Terminal'''
        self._log_keyword_start("Fill Out And Submit Credit Info In Virtual Terminal")
        self.set_var("informationdict", informationdict)
        self._log_step("Input Card Number In Virtual Terminal    ${INFORMATION_DICT['Card Number']}")
        self.run_step("Input Card Number In Virtual Terminal", "${INFORMATION_DICT['Card Number']}")
        self._log_step("Input Name On Card In Virtual Terminal    ${INFORMATION_DICT['Name on Card']}")
        self.run_step("Input Name On Card In Virtual Terminal", "${INFORMATION_DICT['Name on Card']}")
        self._log_step("Select Card Type In Virtual Terminal    ${INFORMATION_DICT['Card Type']}")
        self.run_step("Select Card Type In Virtual Terminal", "${INFORMATION_DICT['Card Type']}")
        self._log_step("Input CVV In Virtual Terminal    ${INFORMATION_DICT['CVV']}")
        self.run_step("Input CVV In Virtual Terminal", "${INFORMATION_DICT['CVV']}")
        self._log_step("Select Card Expiry Date In Virtual Terminal    ${INFORMATION_DICT['Card Expiry Month']}    ${INFORMATION_DICT['Card Expiry Year']}")
        self.run_step("Select Card Expiry Date In Virtual Terminal", "${INFORMATION_DICT['Card Expiry Month']}", "${INFORMATION_DICT['Card Expiry Year']}")
        self._log_step("Save Payment Details In Virtual Terminal")
        self.run_step("Save Payment Details In Virtual Terminal")
        self._log_step("Click Submit Payment In Virtual Terminal")
        self.run_step("Click Submit Payment In Virtual Terminal")
        self._log_step("sleep    30s    # Allow time for payment to go through")
        self.run_step("sleep", "30s", "# Allow time for payment to go through")
        return None

    def click_close_and_refresh_in_virtual_terminal(self):
        '''Click Close And Refresh In Virtual Terminal - MIGRATED\nClicks the Close and Refresh button in Virtual Terminal'''
        self._log_keyword_start("Click Close And Refresh In Virtual Terminal")
        self._log_step("Wait Until Keyword Succeeds    90s    10s    Select Frame    ${loc_virtualTerminalIframe}    # Give time in case payment is still submitting")
        self.run_step("Wait Until Keyword Succeeds", "90s", "10s", "Select Frame", "${loc_virtualTerminalIframe}", "# Give time in case payment is still submitting")
        self._log_step("Wait Until Keyword Succeeds    90s    10s    click element    ${loc_virtualTerminalCloseAndRefreshButton}    # Give time in case payment is still submitting")
        self.run_step("Wait Until Keyword Succeeds", "90s", "10s", "click element", "${loc_virtualTerminalCloseAndRefreshButton}", "# Give time in case payment is still submitting")
        self._log_step("unselect frame")
        self.run_step("unselect frame")
        return None

    def verify_payment_status(self, status= None):
        '''Verify Payment Status - MIGRATED\nChecks the Payment Status and compares it to the given status'''
        self._log_keyword_start("Verify Payment Status")
        self.set_var("status", status)
        self._log_step("Reload Page")
        self.run_step("Reload Page")
        self._log_step("wait until element is visible    ${loc_paymentStatus}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_paymentStatus}", "${WAIT}")
        self._log_step("${text}=    Wait Until Keyword Succeeds    ${WAIT}    1s    get text    ${loc_paymentStatus}")
        _result = self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "get text", "${loc_paymentStatus}")
        self.set_var("text", _result)
        self._log_step("Should Be Equal As Strings    ${text}    ${status}    ignore_case=${TRUE}")
        self.run_step("Should Be Equal As Strings", "${text}", "${status}", "ignore_case=${TRUE}")
        return None

    def verify_payment_allocation_amount_matches_transaction_amount(self):
        '''Verify Payment Allocation Amount Matches Transaction Amount - MIGRATED\nChecks payment in Payment Allocation and compare it to the transaction amount'''
        self._log_keyword_start("Verify Payment Allocation Amount Matches Transaction Amount")
        self._log_step("wait until element is visible    ${loc_paymentAllocationAmount}")
        self.run_step("wait until element is visible", "${loc_paymentAllocationAmount}")
        self._log_step("${amount}=    get text    ${loc_paymentAllocationAmount}")
        _result = self.run_step("get text", "${loc_paymentAllocationAmount}")
        self.set_var("amount", _result)
        self._log_step("${transactionAmount}=    get text    ${loc_transactionAmount}")
        _result = self.run_step("get text", "${loc_transactionAmount}")
        self.set_var("transactionAmount", _result)
        self._log_step("Should Be Equal As Strings    ${amount}    ${transactionAmount}")
        self.run_step("Should Be Equal As Strings", "${amount}", "${transactionAmount}")
        return None

    def click_payment_number_link(self, company= None):
        '''Click Payment Number Link - MIGRATED\nClicks the first payment number link of the matching given company link text'''
        self._log_keyword_start("Click Payment Number Link")
        self.set_var("company", company)
        self._log_step("${locator}=    Replace String    ${loc_paymentsNumberLink}    _COMPANY_    ${company}")
        _result = self.run_step("Replace String", "${loc_paymentsNumberLink}", "_COMPANY_", "${company}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def verify_payment_allocation_amount(self, pricetype= None):
        '''Verify Payment Allocation Amount - MIGRATED\nCalculates the payment based on the given Price Type and verifies it equals to the Payment Allocation\n*Argument(s):*\n| ${priceType} | Number of the Price Type: 1, 4, 6, 12 |'''
        self._log_keyword_start("Verify Payment Allocation Amount")
        self.set_var("pricetype", pricetype)
        self._log_step("Wait Until Element Is Visible    ${loc_paymentAllocationAmount}")
        self.run_step("Wait Until Element Is Visible", "${loc_paymentAllocationAmount}")
        self._log_step("${amount}=    Get Text    ${loc_paymentAllocationAmount}")
        _result = self.run_step("Get Text", "${loc_paymentAllocationAmount}")
        self.set_var("amount", _result)
        self._log_step("${amount}=    Remove String    ${amount}    ,")
        _result = self.run_step("Remove String", "${amount}", ",")
        self.set_var("amount", _result)
        self._log_step("${amount}=    Convert To Number    ${amount}")
        _result = self.run_step("Convert To Number", "${amount}")
        self.set_var("amount", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_invoiceDetailCriaText}")
        self.run_step("Wait Until Element Is Visible", "${loc_invoiceDetailCriaText}")
        self._log_step("${cria}=    Get Text    ${loc_invoiceDetailCriaText}")
        _result = self.run_step("Get Text", "${loc_invoiceDetailCriaText}")
        self.set_var("cria", _result)
        self._log_step("${cria}=    Remove String    ${cria}    ,")
        _result = self.run_step("Remove String", "${cria}", ",")
        self.set_var("cria", _result)
        self._log_step("${cria}=    Convert To Number    ${cria}")
        _result = self.run_step("Convert To Number", "${cria}")
        self.set_var("cria", _result)
        self._log_step("${afrc}=    Evaluate    round((${cria}*${priceType})*0.5, 2)")
        _result = self.run_step("Evaluate", "round((${cria}*${priceType})*0.5, 2)")
        self.set_var("afrc", _result)
        self._log_step("Should Be Equal    ${amount}    ${afrc}")
        self.run_step("Should Be Equal", "${amount}", "${afrc}")
        return None

    def get_cria_on_invoice_detail_page(self):
        '''Get CRIA On Invoice Detail Page - MIGRATED\nReturns CRIA value on invoice detail page\n*Returns:*\n- ${CRIA} - CRIA value on invoice detail page'''
        self._log_keyword_start("Get CRIA On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_CRIA_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_CRIA_pInvoiceDetail}", "${WAIT}")
        self._log_step("${CRIA}    Get Text    ${loc_text_CRIA_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_CRIA_pInvoiceDetail}")
        self.set_var("CRIA", _result)
        self._log_step("${CRIA}    Remove String    ${CRIA}    ,")
        _result = self.run_step("Remove String", "${CRIA}", ",")
        self.set_var("CRIA", _result)
        self._log_step("Return From Keyword    ${CRIA}")
        self.run_step("Return From Keyword", "${CRIA}")
        return None

    def get_charge_start_date_on_invoice_detail_page(self):
        '''Get Charge Start Date On Invoice Detail Page - MIGRATED\nReturns charge start date on invoice detail page\n*Returns:*\n- ${chargeStartDate} - Charge start date on invoice detail page'''
        self._log_keyword_start("Get Charge Start Date On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_chargeStartDate_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_chargeStartDate_pInvoiceDetail}", "${WAIT}")
        self._log_step("${chargeStartDate}    Get Text    ${loc_text_chargeStartDate_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_chargeStartDate_pInvoiceDetail}")
        self.set_var("chargeStartDate", _result)
        self._log_step("Return From Keyword    ${chargeStartDate}")
        self.run_step("Return From Keyword", "${chargeStartDate}")
        return None

    def get_cancel_payment_amount_on_invoice_detail_page(self):
        '''Get Cancel Payment Amount On Invoice Detail Page - MIGRATED\nReturns the amount of cancel payment on invoice detail page\n*Returns:*\n- ${amount} - Amount of cancel payment in payments chart'''
        self._log_keyword_start("Get Cancel Payment Amount On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_cancelPaymentAmount_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_cancelPaymentAmount_pInvoiceDetail}", "${WAIT}")
        self._log_step("${amount}    Get Text    ${loc_text_cancelPaymentAmount_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_cancelPaymentAmount_pInvoiceDetail}")
        self.set_var("amount", _result)
        self._log_step("Return From Keyword    ${amount}")
        self.run_step("Return From Keyword", "${amount}")
        return None

    def get_invoice_date_on_invoice_detail_page(self):
        '''Get Invoice Date On Invoice Detail Page - MIGRATED\nGets invoice date on invoice detail page\n*Returns:*\n- ${date} - Value of the field'''
        self._log_keyword_start("Get Invoice Date On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_invoiceDate_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_invoiceDate_pInvoiceDetail}", "${WAIT}")
        self._log_step("${date}    Get Text    ${loc_text_invoiceDate_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_invoiceDate_pInvoiceDetail}")
        self.set_var("date", _result)
        self._log_step("Return From Keyword    ${date}")
        self.run_step("Return From Keyword", "${date}")
        return None

    def get_suspension_payment_amount_on_invoice_detail_page(self):
        '''Get Suspension Payment Amount On Invoice Detail Page - MIGRATED\nReturns the amount of suspension payment on invoice detail page\n*Returns:*\n- ${amount} - Amount of suspension payment in payments chart'''
        self._log_keyword_start("Get Suspension Payment Amount On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_suspensionPaymentAmount_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_suspensionPaymentAmount_pInvoiceDetail}", "${WAIT}")
        self._log_step("${amount}    Get Text    ${loc_text_suspensionPaymentAmount_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_suspensionPaymentAmount_pInvoiceDetail}")
        self.set_var("amount", _result)
        self._log_step("Return From Keyword    ${amount}")
        self.run_step("Return From Keyword", "${amount}")
        return None

    def confirm_payment_allocation_credit_debit_reason_is_as_expected(self, expectedreason= None):
        '''Confirm Payment Allocation Credit Debit Reason Is As Expected - MIGRATED\nReturns boolean whether payment allocation credit debit reason is as expected or not\n*Argument:*\n- ${expectedReason} - Expected reason of credit/debit\n*Returns:*\n- ${isCorrect} - Reason as expected or not'''
        self._log_keyword_start("Confirm Payment Allocation Credit Debit Reason Is As Expected")
        self.set_var("expectedreason", expectedreason)
        self._log_step("Wait Until Element Is Visible    ${loc_text_paymentAllocationCreditDebit_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_paymentAllocationCreditDebit_pInvoiceDetail}", "${WAIT}")
        self._log_step("${text}=    Get Text    ${loc_text_paymentAllocationCreditDebit_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_paymentAllocationCreditDebit_pInvoiceDetail}")
        self.set_var("text", _result)
        self._log_step("${isCorrect}    Run Keyword And Return Status    Should Be Equal As Strings    ${text}    ${expectedReason}    ignore_case=${TRUE}")
        _result = self.run_step("Run Keyword And Return Status", "Should Be Equal As Strings", "${text}", "${expectedReason}", "ignore_case=${TRUE}")
        self.set_var("isCorrect", _result)
        self._log_step("Return From Keyword    ${isCorrect}")
        self.run_step("Return From Keyword", "${isCorrect}")
        return None

    def get_ncria_on_invoice_detail_page(self):
        '''Get NCRIA On Invoice Detail page - MIGRATED\nReturns NCRIA value on invoice detail page\n*Returns:*\n- ${NCRIA} - NCRIA value on invoice detail page'''
        self._log_keyword_start("Get NCRIA On Invoice Detail page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_NCRIA_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_NCRIA_pInvoiceDetail}", "${WAIT}")
        self._log_step("${NCRIA}    Get Text    ${loc_text_NCRIA_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_NCRIA_pInvoiceDetail}")
        self.set_var("NCRIA", _result)
        self._log_step("${NCRIA}    Remove String    ${NCRIA}    ,")
        _result = self.run_step("Remove String", "${NCRIA}", ",")
        self.set_var("NCRIA", _result)
        self._log_step("Return From Keyword    ${NCRIA}")
        self.run_step("Return From Keyword", "${NCRIA}")
        return None

    def get_payment_allocation_amount_on_invoice_detail_page(self):
        '''Get Payment Allocation Amount On Invoice Detail Page - MIGRATED\nGets payment alloctaion amount on invoice detail page\n*Returns:*\n- ${amount} - Value of the field'''
        self._log_keyword_start("Get Payment Allocation Amount On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_paymentsAllocatedAmount_pInvoiceDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_paymentsAllocatedAmount_pInvoiceDetail}", "${WAIT}")
        self._log_step("${amount}    Get Text    ${loc_text_paymentsAllocatedAmount_pInvoiceDetail}")
        _result = self.run_step("Get Text", "${loc_text_paymentsAllocatedAmount_pInvoiceDetail}")
        self.set_var("amount", _result)
        self._log_step("Return From Keyword    ${amount}")
        self.run_step("Return From Keyword", "${amount}")
        return None

    def click_payment_allocation_link_on_invoice_detail_page(self):
        '''Click Payment Allocation Link On Invoice Detail Page - MIGRATED\nClicks payment allocation link on invoice detail page'''
        self._log_keyword_start("Click Payment Allocation Link On Invoice Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_paymentAllocation_pInvoiceDetail}    ${WAIT}    There's no payment allocation link on invoice detail page")
        self.run_step("Wait Until Element Is Visible", "${loc_link_paymentAllocation_pInvoiceDetail}", "${WAIT}", "There's no payment allocation link on invoice detail page")
        self._log_step("Click Element    ${loc_link_paymentAllocation_pInvoiceDetail}")
        self.run_step("Click Element", "${loc_link_paymentAllocation_pInvoiceDetail}")
        return None
