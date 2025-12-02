from nicegui import ui

def leaderboard_page():
    with ui.column().classes('flex-1'):
        ui.label('Leaderboard').classes('text-3xl font-bold mb-6')
        ui.label('Top volunteers of the month and points ranking.')
        