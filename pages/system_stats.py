from nicegui import ui

def system_stats_page():
    with ui.column().classes('flex-1'):
        ui.label('System Stats').classes('text-3xl font-bold mb-6')
        ui.label('View system usage, total volunteers, and request statistics.')
        