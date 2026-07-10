from library.robot_resource_base import RobotResourceBase


class PomLoginPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_usernameTextField = "xpath=//input[@id='username']"
        self._variables["loc_usernameTextField"] = self.__loc_usernameTextField
        self.__loc_passwordTextField = "xpath=//input[@id='password']"
        self._variables["loc_passwordTextField"] = self.__loc_passwordTextField
        self.__loc_loginButton = "xpath=//input[@id='Login']"
        self._variables["loc_loginButton"] = self.__loc_loginButton
        self.__loc_checkbox_rememberMe_pLoginPage = "css=#rememberUn"
        self._variables["loc_checkbox_rememberMe_pLoginPage"] = self.__loc_checkbox_rememberMe_pLoginPage

    def verify_login_page_loaded(self):
        '''Verify Login Page Loaded - MIGRATED\nVerifies that the Login Page loaded.'''
        self._log_keyword_start("Verify Login Page Loaded")
        self._log_step("Wait Until Element Is Attached    ${loc_loginButton}")
        self._get_locator(self.__loc_loginButton).wait_for(state="attached")
        return None

    def input_login_username(self, username= None):
        '''Input Login Username - MIGRATED\nInputs the username in the Username text field.\nArguments:\n| ${username} | Username you want to login as. |'''
        self._log_keyword_start("Input Login Username")
        self.set_var("username", username)
        self._log_step("Wait Until Element Is Attached    ${loc_usernameTextField}")
        self._get_locator(self.__loc_usernameTextField).wait_for(state="attached")
        self._log_step("input text    ${loc_usernameTextField}    ${username}")
        self._get_locator(self.__loc_usernameTextField).fill("" if username is None else str(username))
        return None

    def input_login_password(self, password= None):
        '''Input Login Password - MIGRATED\nInputs the password in the Password text field.\nArguments:\n| ${password} | Password for the username you want to login as. |'''
        self._log_keyword_start("Input Login Password")
        self.set_var("password", password)
        self._log_step("Wait Until Element Is Attached    ${loc_passwordTextField}")
        self._get_locator(self.__loc_passwordTextField).wait_for(state="attached")
        self._log_step("input text    ${loc_passwordTextField}    ${password}")
        self._get_locator(self.__loc_passwordTextField).fill("" if password is None else str(password))
        return None

    def click_login_button(self):
        '''Click Login Button - MIGRATED\nClicks on the Log In button.'''
        self._log_keyword_start("Click Login Button")
        self._log_step("click element    ${loc_loginButton}")
        self._get_locator(self.__loc_loginButton).click()
        return None

    def click_remember_me_checkbox_on_login_page(self):
        '''Click Remember Me Checkbox On Login Page - MIGRATED\nClicks on the Remember me checkbox on login page.'''
        self._log_keyword_start("Click Remember Me Checkbox On Login Page")
        self._log_step("Click Element    ${loc_checkbox_rememberMe_pLoginPage}")
        self._get_locator(self.__loc_checkbox_rememberMe_pLoginPage).click()
        return None

    def _context_var(self, name: str, default=None):
        value = self.context.get(name)
        if value in (None, ""):
            value = self._variables.get(name, default)
        if value in (None, ""):
            for resource in self._resource_registry.values():
                if resource is self:
                    continue
                shared_value = resource.context.get(name)
                if shared_value not in (None, ""):
                    value = shared_value
                    break
                shared_value = resource._variables.get(name, default)
                if shared_value not in (None, ""):
                    value = shared_value
                    break
        return value if value not in (None, "") else default

    def _resolve_login_credentials(self, ver: str) -> tuple[str, str]:
        ver_l = (ver or "").lower()
        username = self._context_var("SMB_USERNAME") if ver_l == "smb" else self._context_var("DF_USERNAME")
        password = self._context_var("SMB_PASSWORD") if ver_l == "smb" else self._context_var("DF_PASSWORD")

        env = str(self._context_var("ENVIRONMENT", "")).lower()
        env_username_map = {
            "staging": self._context_var("STAG_USERNAME"),
            "uat": self._context_var("UAT_USERNAME"),
            "fullcopy": self._context_var("FULLCOPY_USERNAME"),
            "regression": self._context_var("REGRESSION_USERNAME"),
            "qa2": self._context_var("QA2_USERNAME"),
            "qa": self._context_var("QA_USERNAME"),
        }
        env_password_map = {
            "staging": self._context_var("STAG_PASSWORD"),
            "uat": self._context_var("UAT_PASSWORD"),
            "fullcopy": self._context_var("FULLCOPY_PASSWORD"),
            "regression": self._context_var("REGRESSION_PASSWORD"),
            "qa2": self._context_var("QA2_PASSWORD"),
            "qa": self._context_var("QA_PASSWORD"),
        }

        username = env_username_map.get(env) or username or ""
        password = env_password_map.get(env) or password or ""
        self.logger.warning("[LOGIN-CREDS] env=%s ver=%s username_key=QA_USERNAME", env, ver_l)
        return str(username), str(password)

    def submit_login(self, ver= "${VERTICAL.lower()}"):
        '''Submit Login - MIGRATED\nInputs the given username and password and clicks on the Log In button.'''
        self._log_keyword_start("Submit Login")
        ver_value = str(self.resolve_token(ver))
        self.set_var("ver", ver_value)
        username, password = self._resolve_login_credentials(ver_value)
        self.set_var("username", username)
        self.set_var("password", password)

        self._log_step("Input Login Username    ${username}")
        self.input_login_username(username)
        self._log_step("Click Login Button (username step)")
        self.click_login_button()
        self._log_step("Input Login Password    ${password}")
        self.input_login_password(password)
        self._log_step("#    Click Remember Me Checkbox On Login Page    #Remove this step due to username gray when login again")
        self._log_step("Click Login Button (password step)")
        self.click_login_button()
        self._log_step("#    Verify Lightning View Enabled")
        self._log_step("#    Wait Until Keyword Succeeds    2min    1    Location Should Contain    /home    User doesn't login successfully.")
        return None
