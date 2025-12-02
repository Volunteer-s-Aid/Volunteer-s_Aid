from nicegui import ui

def volunteer_of_month_page():
    with ui.column().classes('flex-1'):
        ui.label('Volunteer of the Month').classes('text-3xl font-bold mb-6')
        ui.label('Showcasing the most impactful volunteer this month.')
        