from nicegui import ui

def app_header(title='Volunteers Aid'):
    with ui.row().classes(
        'w-full bg-blue-600 text-white p-4 items-center justify-between shadow-md'
    ):
        ui.label(title).classes('text-xl font-bold')

        with ui.row().classes('gap-5 text-white'):
            ui.link('Home', '/')
            ui.link('Login', '/login')
            ui.link('Sign Up', '/signup-volunteer')
            ui.link('Sign Up Organization', '/signup-organization')
            