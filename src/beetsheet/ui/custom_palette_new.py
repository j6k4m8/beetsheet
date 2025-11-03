"""
Custom command palette for Beetsheet.
"""

from typing import List, Optional, Dict, Any
from textual.screen import Screen
from textual.widgets import Input, OptionList
from textual import events
from textual.app import ComposeResult
from textual.binding import Binding
from textual.message import Message

class CustomCommandPalette(Screen):
    """A command palette for quickly accessing app commands."""

    BINDINGS = [
        Binding("escape", "app.pop_screen", "Close", show=False),
        Binding("enter", "select_command", "Select", show=False),
    ]

    CSS = """
    CustomCommandPalette {
        layout: grid;
        grid-size: 1;
        grid-rows: auto 1fr;
        background: $surface;
        border: tall $accent;
        height: auto;
        max-height: 60%;
        width: 80%;
        margin: 2 4;
    }

    #search {
        margin: 1 2;
        border: tall $accent-darken-2;
        background: $surface;
        color: $text;
    }

    #results {
        height: auto;
        max-height: 20;
        margin: 0 1 1 1;
        background: $surface;
        border: tall $accent-darken-1;
        color: $text;
    }
    """

    def __init__(self):
        super().__init__()
        self.commands = []
        self.filtered_commands = []
        # Store command IDs to look them up
        self.command_lookup = {}

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Input(placeholder="Type to search commands...", id="search")
        yield OptionList(id="results")

    def on_mount(self) -> None:
        """Set up the palette when mounted."""
        # Get commands from the app
        self.commands = list(self.app.commands())
        self.filtered_commands = self.commands.copy()

        # Map commands to IDs for easy lookup
        self.command_lookup = {cmd.command_id: cmd for cmd in self.commands}

        # Populate the option list
        self.update_command_list()

        # Focus the search input
        search_input = self.query_one("#search", Input)
        search_input.focus()

    def update_command_list(self) -> None:
        """Update the command list with filtered commands."""
        results = self.query_one("#results", OptionList)

        # Create option list options for each command
        options = []
        for cmd in self.filtered_commands:
            option_text = f"{cmd.title} - {cmd.description}"
            # Use command_id as the option ID
            options.append((option_text, cmd.command_id))

        # Set all options at once
        results.clear_options()
        if options:
            results.add_options(options)

    def on_input_changed(self, event: Input.Changed) -> None:
        """Filter the commands as the user types."""
        query = event.value.lower()
        if query:
            self.filtered_commands = [
                cmd for cmd in self.commands
                if query in cmd.title.lower() or query in cmd.description.lower()
            ]
        else:
            self.filtered_commands = self.commands.copy()

        self.update_command_list()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        """Handle selection of an option."""
        command_id = event.option_id
        if command_id in self.command_lookup:
            self.app.pop_screen()
            self.command_lookup[command_id].handler()

    def action_select_command(self) -> None:
        """Select the currently highlighted command."""
        results = self.query_one("#results", OptionList)
        highlighted = results.highlighted
        if highlighted is not None:
            # Simulate a click to trigger the OptionList.OptionSelected event
            results.action_select()
