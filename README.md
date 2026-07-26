# Keyboard Translator

A tool for macOS that fixes text typed with the wrong keyboard layout, converting between English and Hebrew.

Instead of deleting and retyping the text, simply select it and use a keyboard shortcut to instantly convert it between English and Hebrew.

## Features

- Converts text between English and Hebrew keyboard layouts.
- Global keyboard shortcut (`⌘ + Shift + X`).
- Automatically copies, translates, and pastes the selected text.
- Runs locally on macOS.

## Technologies

- Python
- pynput
- pyperclip

## Usage

Run:

```bash
./run_keyboard_translator.command
```

Select text and press:

```
⌘ + Shift + X
```

The selected text will be translated automatically.

## Example

Before:

```
יקךךם ׳םרךג
```

After:

```
hello world
```