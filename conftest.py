"""Shared pytest fixtures for Playwright browser configuration."""

import pytest


@pytest.fixture(scope="session")
def browser_type_launch_args():
    """Launch a visible browser by default for interactive QA runs."""
    return {"headless": False}


@pytest.fixture(scope="session")
def browser_context_args():
    """Default browser viewport for portal testing."""
    return {"viewport": {"width": 1920, "height": 1080}}
