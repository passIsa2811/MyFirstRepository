import flet as ft

# Functions 
def main(page: ft.Page):
    def updateText(e):
        resultText.value = text_field.value

        words = len(text_field.value.split()) 
        characters = len(text_field.value) 

        word_count.value = f"words: {words}"
        character_count.value = f"characters: {characters}"
        
    def resetText(e: ft.Event[ft.Button]):
       resultText.value = ""
       text_field.value = ""

       word_count.value = "words: 0"
       character_count.value = "characters: 0"
 

    page.update()

# Controls 
    text_field = ft.TextField(multiline= True, hint_text = "Write Something", on_change=updateText)
    reset_button = ft.Button("RESET", on_click=resetText)
    resultText = ft.Text(value="", 
                         size=30, 
                         color=ft.Colors.WHITE, 
                         bgcolor=ft.Colors.BLUE)
    
    word_count = ft.Text  ("words: 0")
    character_count = ft.Text("characters: 0")

# Page Setup
    page.add(text_field, reset_button, resultText, word_count, character_count)
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    
ft.run(main=main)