# from datetime import date
# from flet import Text, TextField

import flet as ft

def main(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT
    greeting_text = ft.Text(value='Hello world')

    greeting_history = []
    history_text = ft.Text(value='История приветствий:')

    favorites = []
    favorites_text = ft.Text(value='Любимые имена:')

    # greeting_text.value = 'Привет мир'
    # greeting_text.color = ft.Colors.GREEN

    def on_button_click(_):
        print(name_input.value)
        name = name_input.value.strip()


        if name:
            greeting_text.value = f'Hello {name}'
            greeting_text.color = None
            name_input.value = None

            greeting_history.append(name)

            greeting_history[:] = greeting_history[-5:]

            print(greeting_history)
            history_text.value = "История приветствий: \n" + "\n".join(greeting_history)
        else:
            greeting_text.value = 'Введите корректное имя'
            greeting_text.color = ft.Colors.RED
        page.update()

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click, expand=True)


    elevated_button = ft.ElevatedButton(
        text="send", 
        on_click=on_button_click, 
        icon=ft.Icons.SEND, 
        color=ft.Colors.GREEN, 
        icon_color=ft.Colors.RED
    )

    text_button = ft.TextButton(text='send', on_click=on_button_click, icon=ft.Icons.SEND)

    icon_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=on_button_click)



    def clear_history(_):
        greeting_history.clear()
        history_text.value = 'История приветствий:'
        greeting_text.value = 'История очищена'
        page.update()


    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)



    def add_to_favorites(_):
        if greeting_history:
            name = greeting_history[-1]
            favorites.append(name)
            favorites_text.value = "Любимые имена:\n" + "\n".join(favorites)
            page.update()


    favorite_button = ft.ElevatedButton("В избраное", on_click=add_to_favorites)

    page.add(
        greeting_text, 
        ft.Row([name_input, elevated_button, clear_button, favorite_button]), history_text,favorites_text)

ft.app(target=main, view=ft.WEB_BROWSER)
