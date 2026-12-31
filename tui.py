from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, Input, Label

prjkname = "HEI ANTEK ANTEK ASING"

class CustomInputApp(App):
    CSS = """
    #text {
        dock: top;
        width: 100%;
        content-align: center middle;
    }

    #input-bar {
        dock: bottom;
        height: auto;
    }

    /* Inner container that acts as the visual input box */
    #input-box {
        width: 1fr;
        height: 3;
        border: tall $accent;
        background: $surface;
        align-vertical: middle;
    }

    /* Highlight the outer box border when typing inside */
    #input-box:focus-within {
        border: tall $accent-lighten-2;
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
        yield Label(prjkname, id="text")
        with Horizontal(id="input-bar"):
            with Horizontal(id="input-box"):
                yield Input(placeholder="Type your text here")
                yield Label("ctrl + q to exit", id="right-text")
            yield Button("Send", variant="primary")

if __name__ == "__main__":
    app = CustomInputApp()
    app.run()
