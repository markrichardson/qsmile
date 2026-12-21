"""Root conftest for the project test suite (tests/).

Security Notes:
- S101 (assert usage): Asserts are appropriate in test code for validating conditions
"""

import os

# Keep plots headless without importing the optional plotting dependency.
os.environ["MPLBACKEND"] = "Agg"
