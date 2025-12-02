from nicegui import ui

def organisation_sidebar():
    with ui.column().classes('w-64 bg-gray-100 min-h-screen p-6 gap-4 shadow-md'):
        ui.label('Organization Menu').classes('text-lg font-bold mb-4')
        ui.link('Dashboard', '/dashboard-organisation')
        ui.link('Create Opportunity', '/create-opportunity')
        ui.link('Manage Applications', '/applications-organisation')
        ui.link('Events', '/organisation-events')
        ui.link('Logout', '/logout')
        