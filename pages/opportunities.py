from nicegui import ui

def opportunities_page():
    with ui.column().classes('flex-1'):
        ui.label('Opportunities').classes('text-3xl font-bold mb-6')
        ui.label('Browse volunteer opportunities available to you.')
        