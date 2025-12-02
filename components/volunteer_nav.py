from nicegui import ui

def volunteer_sidebar():
    with ui.column().classes('w-64 bg-gray-100 min-h-screen p-6 gap-4 shadow-md'):
        ui.label('Volunteer Menu').classes('text-lg font-bold mb-4')
        ui.link('Dashboard', '/dashboard-volunteer')
        ui.link('Profile', '/profile-volunteer')
        ui.link('My Applications', '/volunteer-applications')
        ui.link('Opportunities', '/opportunities')
        ui.link('Logout', '/logout')
        