# reel-forge

Lightweight Python CLI using OpenCV to assemble 9:16 short-form videos from JSON manifests.

## Overview

`reel-forge` automates the creation of vertical (9:16) short-form videos by reading a structured JSON manifest and assembling clips, images, and overlays into a ready-to-publish video file using OpenCV.

## Project Structure

- `examples/` — Sample JSON manifests and usage examples
- `LICENSE` — MIT License
- `README.md` — Project documentation
- `reel_forge.py` — Main CLI script
- `requirements.txt` — Python dependencies

## Installation

1. Clone the repository:

    git clone https://github.com/zvh4b2p6rb-stack/reel-forge.git
    cd reel-forge

2. Install the required dependencies:

    pip install -r requirements.txt

## Usage

Run the CLI script by passing a JSON manifest from your project or the `examples/` folder:

    python reel_forge.py --help

Check the `examples/` directory for sample JSON manifest structures to get started quickly.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
