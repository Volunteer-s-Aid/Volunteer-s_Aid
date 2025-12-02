from nicegui import ui

def org_profile_page():
    with ui.column().classes('flex-1'):
        ui.label('Organization Profile').classes('text-3xl font-bold mb-6')
        ui.label('Organization info, requests, and activity history.')
        