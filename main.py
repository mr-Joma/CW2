import flet as ft
from db import main_db


def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column(spacing=20)
    filter_type = "all"

    def load_products():
        product_list.controls.clear()
        for product_id, product, bought in main_db.get_products(filter_type=filter_type):
            product_list.controls.append(view_product(product_id=product_id, product_text=product, bought=bought))
        page.update()

    # Цех/Завод
    def view_product(product_id, product_text, bought=None):
        
        product_field = ft.TextField(read_only=True, value=product_text, expand=True)

        checkbox_product = ft.Checkbox(value=bool(bought), on_change=lambda e: toggle_product(product_id=product_id, is_bought=e.control.value))

        def delete_product(_):
            main_db.delete_product(product_id)
            product_list.controls.remove(product_row)
            page.update()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, icon_color=ft.Colors.RED, on_click=delete_product)

        product_row = ft.Row([
            checkbox_product,
            product_field,
            delete_button
        ])

        return product_row

    def toggle_product(product_id, is_bought):
        main_db.update_product(product_id=product_id, bought=int(is_bought))
        page.update()

    def add_product_db(_):
        if product_input.value:
            product_text = product_input.value
            product_id = main_db.add_product(product=product_text)
            product_list.controls.append(view_product(product_id=product_id, product_text=product_text))
            product_input.value = None
            page.update()

    product_input = ft.TextField(label="Введите товар", expand=True, on_submit=add_product_db)

    add_product_button = ft.ElevatedButton("ADD", on_click=add_product_db, icon=ft.Icons.ADD)

    main_object = ft.Row([product_input, add_product_button])

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_products()

    filter_buttons = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Купленные", on_click=lambda e: set_filter("bought")),
        ft.ElevatedButton("Не купленные", on_click=lambda e: set_filter("unbought"))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    page.add(main_object, filter_buttons, product_list)
    load_products()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(main)