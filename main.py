import arcade
import ui.main_menu

if __name__ == "__main__":
    window = arcade.Window(width=800, height=600, title="Magnetic Mind")

    main_window = ui.main_menu.MainMenu()

    window.show_view(main_window)

    arcade.run()