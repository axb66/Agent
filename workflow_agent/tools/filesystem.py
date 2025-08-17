"""
This module implements the FileSystem tool for the workflow agent.
"""
import os
from typing import List

class FileSystem:
    """A tool for interacting with the file system."""

    def create_file(self, path: str, content: str = "") -> str:
        """
        Creates a new file at the specified path with optional content.
        If the directory does not exist, it will be created.
        """
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"File '{path}' created successfully."
        except Exception as e:
            return f"Error creating file '{path}': {e}"

    def write_to_file(self, path: str, content: str) -> str:
        """
        Writes (appends) content to an existing file.
        """
        try:
            with open(path, 'a', encoding='utf-8') as f:
                f.write(content)
            return f"Content successfully written to file '{path}'."
        except FileNotFoundError:
            return f"Error: File '{path}' not found."
        except Exception as e:
            return f"Error writing to file '{path}': {e}"

    def read_file(self, path: str) -> str:
        """
        Reads the content of a file.
        """
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: File '{path}' not found."
        except Exception as e:
            return f"Error reading file '{path}': {e}"

    def list_directory_contents(self, path: str = ".") -> List[str]:
        """
        Lists the contents of a directory.
        """
        try:
            return os.listdir(path)
        except FileNotFoundError:
            return [f"Error: Directory '{path}' not found."]
        except Exception as e:
            return [f"Error listing directory '{path}': {e}"]
