from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Button

class CounterApp(App):
    """A simple interactive TUI counter."""

    # Optional: Inline CSS to style and center your widgets
    CSS = """
    Screen {
        align: center middle;
    }
    #count {
        margin-bottom: 1;
        text-style: bold;
    }
    Button {
        margin: 0 1;
    }
    """

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Static("Count: 0", id="count")
        yield Button("Add One", id="add", variant="success")
        yield Button("Reset", id="reset", variant="error")
        yield Footer()

    def on_mount(self) -> None:
        """Initialize state when the app starts."""
        self.count = 0

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button clicks."""
        if event.button.id == "add":
            self.count += 1
        elif event.button.id == "reset":
            self.count = 0
        
        # Update the text display widget
        self.query_one("#count", Static).update(f"Count: {self.count}")

if __name__ == "__main__":
    CounterApp().run()
