from nicegui import ui

def login_page():
    with ui.column().classes('flex-1 p-10'):
        ui.label('Login').classes('text-3xl font-bold mb-6')
        ui.input('Email')
        ui.input('Password', password=True)
        ui.button('Login').classes('mt-4')
        ui.link('Forgot Password?', '/forgot-password').classes('mt-2')
        ui.link("Don't have an account? Sign up", '/signup').classes('mt-2')
        