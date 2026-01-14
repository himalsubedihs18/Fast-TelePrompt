# Fast-TelePrompt

A free, lightweight teleprompter application with video recording capabilities. Built for content creators who need a simple, watermark-free solution for professional video production.

## Features

- Clean, distraction-free teleprompter interface
- Built-in video recording functionality
- Automatic video format conversion
- No watermarks or limitations
- Runs locally on your machine

## Prerequisites

Before installing, ensure you have the following installed on your system:

- Python 3.8 or higher
- ffmpeg (for video processing)
- UV package manager

## Installation

1. Clone this repository to your local machine
2. Navigate to the project directory
3. Create a `static` folder in the root directory for video output:
   ```bash
   mkdir static
   ```
4. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

1. Start the application:
   ```bash
   uv run main.py
   ```
2. Open your web browser and navigate to `http://localhost:8000`
3. Begin using the teleprompter and recording your videos

Your recorded videos will be saved in the `static` folder. Please note that video processing may take a few moments as the application converts recordings to MP4 format.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to help improve this project.

## License

This project is open source and available for personal and commercial use.