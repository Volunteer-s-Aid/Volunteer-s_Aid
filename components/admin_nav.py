from nicegui import ui

def admin_sidebar():
    with ui.column().classes('w-64 bg-gray-100 min-h-screen p-6 gap-4 shadow-md'):
        ui.label('Admin Panel').classes('text-lg font-bold mb-4')
        ui.link('Dashboard', '/dashboard-admin')
        ui.link('Manage Volunteers', '/admin-volunteers')
        ui.link('Manage Organisations', '/admin-organisations')
        ui.link('Reports', '/admin-reports')
        ui.link('Logout', '/logout')