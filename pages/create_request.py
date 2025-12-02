from nicegui import ui

def create_request_page():
    with ui.column().classes('flex-1'):
        ui.label('Create Volunteer Request').classes('text-3xl font-bold mb-6')
        ui.input('Request Title')
        ui.input('Description', multiline=True)
        ui.input('Required Skills')
        ui.input('Frequency (hours per week)')
        ui.button('Create Request').classes('mt-4')
        