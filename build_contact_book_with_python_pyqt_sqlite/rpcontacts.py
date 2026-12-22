# -----------------------------------------------------------------------------
# File: rpcontacts.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides RP Contacts entry point script."""

# Import the main() entry-point function from the rpcontacts package's main module
from rpcontacts.main import main

# Ensure main() only runs when this file is executed directly as a script
# (and not if it is ever imported as a module by another script)
if __name__ == "__main__":
    main()
    
