#!/usr/bin/env python3
"""
Converts a Markdown file into a single, JSON-compatible string.

This script reads the content of a markdown file and processes it to be
safely embedded as a string value within a JSON object. It handles escaping
quotes, backslashes, and newlines.

Usage:
  # To print the converted string to the console
  python your_script_name.py path/to/input.md

  # To save the converted string to a new file
  python your_script_name.py path/to/input.md --output path/to/output.txt
"""
import json
import os
import argparse
import sys

def markdown_to_json_string(markdown_content: str) -> str:
    """
    Converts a multi-line markdown string into a single-line string suitable
    for a JSON value. It correctly escapes double quotes, backslashes, and
    converts newlines to '\\n'.

    Args:
        markdown_content (str): The markdown content to convert.

    Returns:
        str: A single-line, JSON-escaped string representation of the markdown.
    """
    # The json.dumps() function is perfect for this. It takes a Python object
    # (in this case, our string) and returns a valid JSON representation of it.
    # This process automatically handles all necessary escaping.
    #
    # For example, it converts:
    #   " -> \"
    #   \ -> \\
    #   newline -> \n
    #   etc.
    #
    # The output of json.dumps() on a string is a full JSON string literal,
    # which includes the outer double quotes. Example: '"my string"'
    # Since we want only the *content* for the JSON value, we slice off
    # the first and last characters (the surrounding quotes).
    
    json_literal = json.dumps(markdown_content)
    return json_literal[1:-1]

def process_markdown_file(file_path: str) -> str:
    """
    Reads a markdown file and converts its content to a JSON-compatible string.
    
    Args:
        file_path (str): The path to the markdown file.
        
    Returns:
        str: The converted string.
        
    Raises:
        FileNotFoundError: If the file at file_path does not exist.
        IOError: For other reading errors.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return markdown_to_json_string(content)

def main():
    """Main function to handle command-line arguments and execution."""
    parser = argparse.ArgumentParser(
        description="Converts a Markdown file's content into a single, JSON-compatible string.",
        formatter_class=argparse.RawTextHelpFormatter, # For better help text formatting
        epilog="""
Example usage:
  # Print to console
  python %(prog)s my_document.md

  # Write to a file
  python %(prog)s my_document.md -o json_string.txt
"""
    )
    
    parser.add_argument(
        "input_file",
        help="The path to the input markdown file."
    )
    
    parser.add_argument(
        "-o", "--output",
        metavar="OUTPUT_FILE",
        help="The path to the output file. If not provided, prints to standard output."
    )
    
    args = parser.parse_args()

    try:
        # Process the markdown file
        json_string = process_markdown_file(args.input_file)
        
        # Determine where to write the output
        if args.output:
            # Write to the specified output file
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(json_string)
            print(f"Successfully converted and saved to '{args.output}'")
        else:
            # Print to standard output (the console)
            print(json_string)
            
    except FileNotFoundError:
        print(f"Error: Input file not found at '{args.input_file}'", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Error: Could not read or write file. Details: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
