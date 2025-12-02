from nicegui import ui

def signup_organization_page():
    with ui.column().classes('flex-1 p-10'):
        ui.label('Organization Signup').classes('text-3xl font-bold mb-6')
        ui.input('Organization Name')
        ui.input('Email')
        ui.input('Password', password=True)
        ui.button('Sign Up').classes('mt-4')
        ui.link('Already have an account? Login', '/login').classes('mt-2')
