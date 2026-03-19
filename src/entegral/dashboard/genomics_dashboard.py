"""Legacy entry point for the Genomics Dashboard.

This module re-exports the dashboard application for backward compatibility.
The canonical location is ``entegral.dashboard.app``.

Usage::

    streamlit run src/entegral/dashboard/genomics_dashboard.py
"""

# Re-export everything from the main app module so that running this file
# with ``streamlit run`` works exactly the same as before.
from entegral.dashboard.app import *  # noqa: F401,F403
