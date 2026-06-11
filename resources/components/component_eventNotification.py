from library.robot_resource_base import RobotResourceBase


class ComponentEventNotification(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_eventNotice_cEventNotification = "xpath=//span[contains(text(),'Event Reminder Notification')]"
        self._variables["loc_block_eventNotice_cEventNotification"] = self.__loc_block_eventNotice_cEventNotification
        self.__loc_btn_closeNotice_cEventNotification = "xpath=(//button[@title=\"Dismiss notification\"])"
        self._variables["loc_btn_closeNotice_cEventNotification"] = self.__loc_btn_closeNotice_cEventNotification

    def is_event_notification_displayed(self):
        '''Is Event Notification Displayed - MIGRATED\nReturns a boolean indicating whether the event notification is visible or not.'''
        self._log_keyword_start("Is Event Notification Displayed")
        selector = self._variables.get("loc_block_eventNotice_cEventNotification", "xpath=//span[contains(text(),'Event Reminder Notification')]")
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=3000)
            is_visible = True
        except Exception:
            is_visible = False
        self.set_var("isVisible", is_visible)
        return is_visible

    def get_count_of_event_notification(self):
        '''Get Count Of Event Notification - MIGRATED\nReturns the count of the event notification.'''
        self._log_keyword_start("Get Count Of Event Notification")
        selector = self._variables.get("loc_block_eventNotice_cEventNotification", "xpath=//span[contains(text(),'Event Reminder Notification')]")
        count = self.page.locator(selector).count()
        self.set_var("count", count)
        return count

    def click_close_button_by_index_in_event_notification(self, index=None):
        '''Click Close Button By Index In Event Notification - MIGRATED\nClicks on the close button by given index in Event Notification.\n*Argument:*\n- ${index} - The index of the event notification (1-based).'''
        self._log_keyword_start("Click Close Button By Index In Event Notification")
        self.set_var("index", index)
        # Use nth() for positional selection — XPath [n] appended to xpath= prefix is invalid in Playwright
        idx = int(index) - 1  # convert 1-based to 0-based
        base_selector = self._variables.get("loc_btn_closeNotice_cEventNotification", "xpath=(//button[@title=\"Dismiss notification\"])")
        locator = self.page.locator(base_selector).nth(idx)
        locator.wait_for(state="visible", timeout=30000)
        locator.click()
        return None

    def close_all_event_notifications(self):
        '''Close All Event Notifications - MIGRATED\nClose all event notifications if it is visible.'''
        self._log_keyword_start("Close All Event Notifications")
        is_visible = self.is_event_notification_displayed()
        if not is_visible:
            return None
        count = self.get_count_of_event_notification()
        btn_selector = self._variables.get("loc_btn_closeNotice_cEventNotification", "xpath=(//button[@title=\"Dismiss notification\"])")
        for _ in range(int(count)):
            try:
                btn_locator = self.page.locator(btn_selector).first
                btn_locator.wait_for(state="visible", timeout=5000)
                btn_locator.click()
                import time
                time.sleep(3)
            except Exception:
                break
        self.run_step("Reload Page")
        return None
