from nicegui import ui
from components.header import app_header
from components.footer import app_footer
 
@ui.page('/')
def home_page():
    with ui.column().classes('flex-1 p-10'):
        ui.label('Welcome to Volunteers Aid!').classes('text-3xl font-bold mb-4')
        ui.label('Pairing volunteers with organizations effectively.')
        ui.button('Get Started').classes('mt-6')
        