# Adobe Auto Export

Adobe Auto Export is a Python-based automation tool designed to streamline the video export process in Adobe Animate. Instead of manually exporting animations one by one, the application can automatically process and export hundreds of videos in a single run, significantly reducing production time and eliminating repetitive manual work.

Once configured and started, the tool operates independently, requiring no human intervention during the export process. It can continuously export large batches of Adobe Animate projects, making it ideal for e-learning content creators, animation studios, and teams managing high-volume video production workflows.

## Features

* Fully automated Adobe Animate video exports
* Batch processing of 200+ videos in a single session
* No manual interaction required after startup
* Saves hours of repetitive work
* Ideal for large-scale content production
* Reliable unattended execution
* Increases productivity and workflow efficiency

## Requirements

* Python 3.10+
* Adobe Animate installed
* Windows operating system
* Display scaling must remain at 100%
* System should remain active during export operations
* pip

## Installation

### Clone the Repository

```bash
git clone https://github.com/arav144/adobe_auto_export.git
cd adobe_auto_export
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Build Executable

Generate the executable file using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

After the build process completes, the executable will be available inside the `dist` folder.

## Running the Application

```bash
dist\main.exe
```

or simply double-click the generated executable.

## Usage

1. Install and configure Adobe Animate.
2. Set Windows display scaling to **100%**.
3. Build the executable file.
4. Launch the generated `.exe`.
5. Open Adobe Animate if required by the workflow.
6. Leave the system running while exports are processed.
7. The application will automatically export all configured videos without further user interaction.

## Benefits

* Replaces repetitive manual export tasks
* Can handle hundreds of exports automatically
* Reduces production time from days to hours
* Minimizes human error
* Operates without supervision
* Allows creators to focus on content rather than repetitive operations

## Repository

https://github.com/arav144/adobe_auto_export

## Author

Developed by Arav Jha.
