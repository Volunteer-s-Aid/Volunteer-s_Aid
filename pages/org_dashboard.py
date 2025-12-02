from nicegui import ui

def org_dashboard_page():
    with ui.column().classes('flex-1'):
        ui.label('Organization Dashboard').classes('text-3xl font-bold mb-6')
        ui.label('Overview of requests, volunteers, and activity.')
        