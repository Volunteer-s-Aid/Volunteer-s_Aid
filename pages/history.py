from nicegui import ui

def history_page():
    with ui.column().classes('flex-1'):
        ui.label('History').classes('text-3xl font-bold mb-6')
        ui.label('Your volunteering history and contributions.')
        