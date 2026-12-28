"""Start with: streamlit run main.py --server.address localhost"""

from __future__ import annotations

import streamlit as st

from smart_attendance.config import ConfigError
from smart_attendance.database.attendance_database import DatabaseError
from smart_attendance.ui import (
    group_photo_page,
    live_page,
    registration_page,
    reports_page,
    setup_page,
)
from smart_attendance.ui.common import get_database, get_settings, require_passcode


def main() -> None:
    try:
        settings = get_settings()
        get_database()
    except (ConfigError, DatabaseError) as error:
        st.error(f"The application cannot start. {error}")
        st.stop()

    st.set_page_config(
        page_title=settings.app_name, page_icon=":material/how_to_reg:", layout="wide"
    )
    require_passcode()
    page = st.navigation(
        [
            st.Page(
                live_page.render,
                title="Live attendance",
                url_path="live",
                icon=":material/videocam:",
                default=True,
            ),
            st.Page(
                group_photo_page.render,
                title="Group photo",
                url_path="photo",
                icon=":material/groups:",
            ),
            st.Page(
                registration_page.render,
                title="Members",
                url_path="members",
                icon=":material/person_add:",
            ),
            st.Page(setup_page.render, title="Setup", url_path="setup", icon=":material/settings:"),
            st.Page(
                reports_page.render,
                title="Reports",
                url_path="reports",
                icon=":material/table_chart:",
            ),
        ]
    )
    with st.sidebar:
        st.markdown(f"**{settings.organization_name}**")
        st.caption(settings.app_name)
        if settings.is_cloud:
            st.warning(
                "Demo: your data is temporary and is deleted when you leave. "
                "Only use photos of people who agreed to it."
            )
    page.run()


main()
