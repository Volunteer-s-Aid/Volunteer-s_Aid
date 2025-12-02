from nicegui import ui

def signup_volunteer_page():
    with ui.column().classes('flex-1 p-10'):
        ui.label('Volunteer Signup').classes('text-3xl font-bold mb-6')
        ui.input('Full Name')
        ui.input('Email')
        ui.input('Password', password=True)
        ui.button('Sign Up').classes('mt-4')
        ui.link('Already have an account? Login', '/login').classes('mt-2')
        