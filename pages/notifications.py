from nicegui import ui

def notifications_page():
    with ui.column().classes('flex-1'):
        ui.label('Notifications').classes('text-3xl font-bold mb-6')
        ui.label('All updates and messages from organizations.')
        