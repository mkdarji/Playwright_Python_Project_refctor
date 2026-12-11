"""Page object for application-list actions such as revoking an application."""

from playwright.sync_api import Page


class ApplicationListPage:
    revoke_button = "#revokemodalbtn"
    remarks_textarea = "textarea[name='remarks']"

    def __init__(self, page: Page):
        self.page = page

    def open_revoke_dialog(self):
        self.page.locator(self.revoke_button).click()

    def enter_revoke_remarks(self, remark: str):
        self.page.locator(self.remarks_textarea).fill(remark)

    def submit_revoke(self):
        self.page.get_by_role("button", name="Revoke", exact=True).click()
