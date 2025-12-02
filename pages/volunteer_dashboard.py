from nicegui import ui

def volunteer_dashboard_page():
    with ui.column().classes('flex-1'):
        ui.label('Volunteer Dashboard').classes('text-3xl font-bold mb-6')
        ui.label('Here you can view your assigned projects, hours volunteered, and more.')
        