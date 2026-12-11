"""Data sets for incorporation-after-commercial-operation-not-started tests."""

SCENARIOS = [
    {
        "scenario": "SC1 - Deeptech Yes - Employee count below 33",
        "employees": "30",
        "deeptech": True,
        "laptops": "30",
        "expected_message": (
            "Currently you are not eligible for Incentive Application "
            "as your employee count is less than 33."
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": False,
    },
    {
        "scenario": "SC2 - Deeptech Yes - Laptop allocation below 80%",
        "employees": "33",
        "deeptech": True,
        "laptops": "10",
        "expected_message": (
            "According to para 2.5.11 of G.R. No: ITP/10/2021/583612/IT "
            "a workstation, laptop, or any IT device must be allocated "
            "to at least 80% of the total employees."
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": False,
    },
    {
        "scenario": "SC3 - Deeptech Yes - Eligible application",
        "employees": "50",
        "deeptech": True,
        "laptops": "60",
        "expected_message": (
            "IT/ITeS New Unit - Existing Unit Outside Gujarat "
            "starting new operation in Gujarat"
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": True,
    },
    {
        "scenario": "SC4 - Deeptech No - Employee count below 50",
        "employees": "40",
        "deeptech": False,
        "laptops": "40",
        "expected_message": (
            "Currently you are not eligible for Incentive Application "
            "as your employee count is less than 50."
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": False,
    },
    {
        "scenario": "SC5 - Deeptech No - Laptop allocation below 80%",
        "employees": "50",
        "deeptech": False,
        "laptops": "30",
        "expected_message": (
            "According to para 2.5.11 of G.R. No: ITP/10/2021/583612/IT "
            "a workstation, laptop, or any IT device must be allocated "
            "to at least 80% of the total employees."
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": False,
    },
    {
        "scenario": "SC6 - Deeptech No - Eligible application",
        "employees": "100",
        "deeptech": False,
        "laptops": "100",
        "expected_message": (
            "IT/ITeS New Unit - Existing Unit Outside Gujarat "
            "starting new operation in Gujarat"
        ),
        "expected_unit_type": "IT/ITeS New Unit",
        "should_create_application": True,
    },
]
