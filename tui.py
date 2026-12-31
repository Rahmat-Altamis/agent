from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, Input, Label

prjkname = "HEI ANTEK ANTEK ASING"

class CustomInputApp(App):
    CSS = """
    #input-bar {
        dock: bottom;
        height: auto;
    }

    #input-bar Input {
        width: 1fr;  /* Takes up all remaining space on the left */
    }

    #right-text {
        color: $text-muted;
        padding-right: 1;
        }

    #text {
        dock: top;
        position: center;
        height: auto;
        }
    """

    def compose(self) -> ComposeResult:
        with Horizontal(id="input-bar"):
            yield Label(prjkname, id="text")
            yield Input(placeholder="Type your text here")
            yield Label("ctrl + q to exit", id="right-text")
            yield Button("Send", variant="primary")

if __name__ == "__main__":
    app = CustomInputApp()
    app.run()
