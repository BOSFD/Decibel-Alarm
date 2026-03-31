import flet as ft

def main(page: ft.Page):
    page.title = "Manual Noise Monitor Test"
    page.padding = 30
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # 1. UI Elements
    db_text = ft.Text("0", size=60, weight="bold", color="blue")
    status_msg = ft.Text("Enter a value to test logic", italic=True)
    
    # 2. Logic for Fixed Input
    def test_input(e):
        try:
            val = float(input_field.value)
            db_text.value = f"{val}"
            
            # Logic: If variable exceeds 70dB
            if val > 70:
                db_text.color = "red"
                status_msg.value = "User has exceeded maximum decibel reading"
                status_msg.color = "red"
            else:
                db_text.color = "blue"
                status_msg.value = "Safe Levels"
                status_msg.color = "green"
        except ValueError:
            status_msg.value = "Please enter a valid number"
            status_msg.color = "orange"
        
        page.update()

    # 3. Input Field for testing
    input_field = ft.TextField(
        label="Enter Decibel Level", 
        width=200, 
        on_submit=test_input
    )
    
    test_button = ft.ElevatedButton("Check Level", on_click=test_input)

    # 4. Layout
    page.add(
        ft.Column(
            [
                ft.Text("Decibel Level Simulator", size=20),
                ft.Container(content=db_text, padding=20),
                status_msg,
                ft.Divider(height=40, color="transparent"),
                input_field,
                test_button
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)
