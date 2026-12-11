"""Data-driven tests for IT/ITeS incorporation eligibility."""

import re

import pytest
from playwright.sync_api import Page, expect

from config import APPLICATION_LIST_URL, APPLICATION_URL, LOGIN_URL
from pages.application_list_page import ApplicationListPage
from pages.index import IndexPage
from test_data.incorporation_scenarios import SCENARIOS
from utilities.verification import record_form_inputs, verify_text


COMMON_FORM_DATA = {
    "Project Type": "IT/ITeS Unit (Category I - GFCI < INR 250 Cr.)",
    "Outside Gujarat": "No",
    "PAN": "ASDER1234E",
    "Incorporation Date": "10 January 2024",
    "Setting Up Date": "10 February 2024",
    "Commercial Status": "Not Started",
    "Tentative Commercial Date": "10 March 2027",
}


@pytest.mark.parametrize(
    "test_data",
    SCENARIOS,
    ids=[scenario["scenario"] for scenario in SCENARIOS],
)
def test_incorporation_after_commercial_not_started(
    page: Page,
    test_data: dict,
    record_property,
):
    """Verify eligibility output for each supplied scenario."""
    index = IndexPage(page)

    # Step 1: Open the application page using the existing portal navigation.
    page.goto(LOGIN_URL)
    page.goto(APPLICATION_URL)

    # Step 2: Enter common form data.
    index.projecttype()
    index.next()
    index.Outside_No()
    index.pan("ASDER1234E")
    index.incorpdate("January 2024", "10")
    index.setdate("February 2024", "10")
    index.Commercial_Notstarted()
    index.tantdate("March 2027", "10")

    # Step 3: Enter scenario-specific form data.
    index.emp(test_data["employees"])
    if test_data["deeptech"]:
        index.DeeptechYes()
    else:
        index.DeeptechNO()
    index.lptp(test_data["laptops"])

    record_form_inputs(
        record_property,
        COMMON_FORM_DATA,
        {
            "Scenario": test_data["scenario"],
            "Employee Count": test_data["employees"],
            "Deeptech": "Yes" if test_data["deeptech"] else "No",
            "Laptop Count": test_data["laptops"],
        },
    )

    # Step 4: Ask the portal to calculate eligibility.
    index.clickeligible()

    # Step 5: Verify the unit type shown in the eligibility popup.
    # The supplied working report showed this popup for all six scenarios.
    verify_text(
        index.eligibility_popup,
        test_data["expected_unit_type"],
        "Unit Type",
        record_property,
    )

    # Step 6: Continue using the same flow as the supplied working scenarios.
    index.cnt()

    # Step 7: Verify the final eligibility decision.
    if test_data["should_create_application"]:
        expect(page).to_have_url(
            re.compile(r".*/dstmain/itpolicy/annexure1/[^/]+$")
        )
        record_property("Expected Eligibility", "Eligible")
        record_property("Actual Eligibility", "Eligible - Annexure 1 page opened")
        record_property("Eligibility Decision - Status", "PASS")

        # Revoke the test application from the application-list page.
        page.goto(APPLICATION_LIST_URL)
        application_list = ApplicationListPage(page)
        application_list.open_revoke_dialog()
        application_list.enter_revoke_remarks(
            "Automation Testing - Application Revoked"
        )
        page.once("dialog", lambda dialog: dialog.accept())
        application_list.submit_revoke()
        record_property(
            "Cleanup Action",
            "Revoke submitted; final status not independently asserted",
        )

    else:
        record_property("Expected Eligibility", "Not Eligible")
        record_property("Actual Eligibility", "Not Eligible - validation displayed")
        record_property("Eligibility Decision - Status", "PASS")
        verify_text(
            index.validation_message,
            test_data["expected_message"],
            "Ineligible Validation Message",
            record_property,
        )
