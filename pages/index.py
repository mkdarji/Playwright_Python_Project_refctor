"""Page object for the IT/ITeS incorporation application form."""

from datetime import datetime

from playwright.sync_api import Page


class IndexPage:
    """Locators and actions for the initial incorporation application page."""

    project_type = "#project_type"
    next_button = "button[type='submit'].btn.btn-secondary"
    outside_yes = "#is_reg_out_gujarat_yes"
    outside_no = "#is_reg_out_gujarat_no"
    pan_number = "#pan_number"
    incorporation_date = "#incorporation_date"
    settingup_date = "#settingup_gujarat_date"
    commercial_yes = "#yes"
    commercial_no = "#no"
    actual_date = "#com_op_date"
    tentative_date = "#tent_com_op_date"
    employee_count = "#employee_count"
    deeptech_yes = "#has_deeptech_service_yes"
    deeptech_no = "#has_deeptech_service_no"
    laptop_count = "#workstation_laptop_count"
    eligibility_button = "#addentitySubmit"
    continue_button = "button.swal2-confirm.swal2-styled"

    def __init__(self, page: Page):
        self.page = page

    @property
    def validation_message(self):
        """Ineligible validation message exposed with the alert role."""
        return self.page.get_by_role("alert")

    @property
    def eligibility_popup(self):
        """Eligibility confirmation popup shown for eligible applications."""
        return self.page.locator("#swal2-content")

    def projecttype(self):
        self.page.locator(self.project_type).select_option(
            label="IT/ITeS Unit (Category I - GFCI < INR 250 Cr.)"
        )

    def next(self):
        self.page.locator(self.next_button).click()

    def Outside_No(self):
        self.page.locator(self.outside_no).click()

    def Outside_Yes(self):
        self.page.locator(self.outside_yes).click()

    def pan(self, pno: str):
        self.page.locator(self.pan_number).fill(pno)

    def select_calendar_date(self, field_locator: str, month_year: str, day: str):
        """Select a date using the portal's calendar-only date picker."""
        target = datetime.strptime(month_year, "%B %Y")
        self.page.locator(field_locator).click()
        datepicker = self.page.locator(".datepicker:visible").first

        datepicker.locator(".datepicker-days .datepicker-switch").click()
        datepicker.locator(".datepicker-months .datepicker-switch").click()
        datepicker.locator(".datepicker-years .year").get_by_text(
            str(target.year), exact=True
        ).click()
        datepicker.locator(".datepicker-months .month").get_by_text(
            target.strftime("%b"), exact=True
        ).click()
        datepicker.locator(
            ".datepicker-days td.day:not(.old):not(.new)"
        ).get_by_text(str(int(day)), exact=True).click()

    def incorpdate(self, month_year: str, day: str):
        self.select_calendar_date(self.incorporation_date, month_year, day)

    def setdate(self, month_year: str, day: str):
        self.select_calendar_date(self.settingup_date, month_year, day)

    def Commercial_Notstarted(self):
        self.page.locator(self.commercial_no).click()

    def Commercial_started(self):
        self.page.locator(self.commercial_yes).click()

    def actdate(self, month_year: str, day: str):
        self.select_calendar_date(self.actual_date, month_year, day)

    def tantdate(self, month_year: str, day: str):
        self.select_calendar_date(self.tentative_date, month_year, day)

    def emp(self, count: str):
        self.page.locator(self.employee_count).fill(count)

    def DeeptechYes(self):
        self.page.locator(self.deeptech_yes).click()

    def DeeptechNO(self):
        self.page.locator(self.deeptech_no).click()

    def lptp(self, count: str):
        self.page.locator(self.laptop_count).fill(count)

    def clickeligible(self):
        self.page.locator(self.eligibility_button).click()

    def cnt(self):
        self.page.locator(self.continue_button).click()

    # Kept for compatibility with earlier test code; confirm its page usage
    # before using it in new tests.
    def vrfval(self):
        return self.page.locator(
            "#applicantcontent > div > section > div:nth-child(2) > div"
        ).inner_text()
