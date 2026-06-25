# CodeAlpha - Language Translation Tool

A desktop-based Language Translation Tool built as part of the **CodeAlpha Artificial Intelligence Internship**. This application provides a user-friendly graphical interface (GUI) that allows users to input text, automatically detect or select a source language, choose a target language, and receive instant translations.

## Features
* **Interactive UI**: Clean, desktop interface built using Python's native `Tkinter` library.
* **Smart Language Detection**: Built-in "Auto Detect" option to identify the source text language automatically.
* **Extensive Language Support**: Full access to all languages supported by the Google Translate engine.
* **Robust Error Handling**: Smoothly manages connection and translation errors gracefully without crashing.

## Tech Stack & Libraries
* **Language**: Python 3.13+
* **GUI Framework**: `Tkinter` & `ttk`
* **Translation Engine**: `googletrans==4.0.0-rc1` (Google Translate API Wrapper)
* **Compatibility Patch**: `legacy-cgi` (For Python 3.13 forward-compatibility)

## Setup & Installation

1. **Install Required Dependencies**:
   Open your terminal or command prompt and install the translation package and its compatibility bridge:
   ```bash
   pip install googletrans==4.0.0-rc1 legacy-cgi
