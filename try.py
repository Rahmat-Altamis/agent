from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, Label

class InputWithRightTextApp(App):
    CSS = """
    #input-box {
        dock: bottom;
        height: 3;
        border: tall $accent;
        background: $surface;
        align-vertical: middle;
    }

    #input-box Input {
        width: 1fr;
        border: none;
        background: transparent;
        padding: 0 1;
    }

    #right-text {
        color: $text-muted;
        padding-right: 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Horizontal(id="input-box"):
            yield Input(placeholder="Type your text here")
            yield Label("Ctrl+S", id="right-text")  # Your static text on the right

if __name__ == "__main__":
    app = InputWithRightTextApp()
    app.run()
