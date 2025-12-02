from nicegui import ui

def app_footer():
    with ui.row().classes(
        'w-full bg-gray-900 text-white p-4 justify-between items-center mt-10'
    ):
        # Left side text
        ui.label('© 2025 Volunteers Aid. All rights reserved.')

        # Social icons
        with ui.row().classes('gap-4 items-center'):
            with ui.link('https://www.linkedin.com').classes('text-white'):
                ui.icon('linkedin').classes('text-2xl')

            with ui.link('https://www.facebook.com').classes('text-white'):
                ui.icon('facebook').classes('text-2xl')
                