import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_linkedin_credentials() -> tuple[Optional[str], Optional[str]]:
    """
    Retrieve LinkedIn credentials from environment variables.

    Returns:
        tuple: (username, password) or (None, None) if not found

    Raises:
        ValueError: If credentials are not found in environment variables
    """
    username = os.getenv("LINKEDIN_USERNAME")
    password = os.getenv("LINKEDIN_PASSWORD")

    if not username or not password:
        raise ValueError(
            "LinkedIn credentials not found. Please set LINKEDIN_USERNAME "
            "and LINKEDIN_PASSWORD environment variables."
        )

    return username, password


def get_env_variable(var_name: str, default: Optional[str] = None) -> Optional[str]:
    """
    Get environment variable with optional default value.

    Args:
        var_name: Name of the environment variable
        default: Default value if variable is not found

    Returns:
        str: Environment variable value or default
    """
    return os.getenv(var_name, default)


def validate_environment() -> bool:
    """
    Validate that all required environment variables are set.

    Returns:
        bool: True if all required variables are present
    """
    required_vars = ["LINKEDIN_USERNAME", "LINKEDIN_PASSWORD"]

    for var in required_vars:
        if not os.getenv(var):
            print(f"Missing required environment variable: {var}")
            return False

    print("All required environment variables are set.")
    return True
