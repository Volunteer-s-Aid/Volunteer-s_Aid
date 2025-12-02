from nicegui import ui

# ---------- COMPONENTS ----------
from components.header import app_header
from components.footer import app_footer
from components.volunteer_nav import volunteer_sidebar
from components.organization_nav import organisation_sidebar
from components.admin_nav import admin_sidebar

# ---------- VOLUNTEER PAGES ----------
from pages.home import home_page
from pages.login import login_page
from pages.signup_volunteer import signup_volunteer_page
from pages.signup_organization import signup_organization_page
from pages.volunteer_dashboard import volunteer_dashboard_page
from pages.volunteer_profile import volunteer_profile_page
from pages.skills import skills_page
from pages.opportunities import opportunities_page
from pages.notifications import notifications_page
from pages.history import history_page

# ---------- ORGANIZATION PAGES ----------
from pages.org_dashboard import org_dashboard_page
from pages.org_profile import org_profile_page
from pages.create_request import create_request_page
from pages.recommended_volunteers import recommended_volunteers_page
from pages.manage_requests import manage_requests_page
from pages.rate_volunteer import rate_volunteer_page

# ---------- GAMIFICATION PAGES ----------
from pages.leaderboard import leaderboard_page
from pages.volunteer_of_month import volunteer_of_month_page

# ---------- ADMIN PAGES ----------
from pages.admin_dashboard import admin_dashboard_page
from pages.manage_users import manage_users_page
from pages.manage_skills import manage_skills_page
from pages.system_stats import system_stats_page

ui.run()