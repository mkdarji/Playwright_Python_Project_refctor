"""Helpers for recording expected-versus-actual test verification."""

from playwright.sync_api import expect


def verify_text(locator, expected: str, verification_name: str, record_property):
    """Capture actual text, add report properties, then assert expected text."""
    actual = locator.inner_text()
    status = "PASS" if expected in actual else "FAIL"

    record_property(f"{verification_name} - Expected", expected)
    record_property(f"{verification_name} - Actual", actual)
    record_property(f"{verification_name} - Status", status)

    print(f"\nVerification: {verification_name}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    print(f"Status: {status}")

    # The assertion makes the test fail if the expected text is absent.
    expect(locator).to_contain_text(expected)
    return actual


def record_form_inputs(record_property, common_data: dict, scenario_data: dict):
    """Attach the actual test inputs to the pytest-html test report."""
    for field_name, value in common_data.items():
        record_property(f"Input - {field_name}", str(value))

    for field_name, value in scenario_data.items():
        record_property(f"Input - {field_name}", str(value))
