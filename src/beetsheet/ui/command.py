"""
Custom Command class for Beetsheet.

This provides a command structure compatible with our custom command palette.
"""

from typing import Callable, Optional


class Command:
    """A command that can be executed from the command palette."""

    def __init__(
        self,
        command_id: str,
        title: str,
        description: str,
        handler: Callable,
    ) -> None:
        """Initialize a command.

        Args:
            command_id: A unique identifier for the command
            title: The title displayed in the command palette
            description: A description of what the command does
            handler: The function to call when the command is executed
        """
        self.command_id = command_id
        self.title = title
        self.description = description
        self.handler = handler
