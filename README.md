# Revit Arch Automation

An open-source collection of **pyRevit** and **Revit API** Python scripts designed to help architects and BIM teams automate repetitive modeling, sheet setup, and quantity takeoff (QTO) tasks.

## Features & Included Scripts

| Script | Path | Description |
| :--- | :--- | :--- |
| **Room Area QTO Exporter** | `scripts/room_area_export.py` | Extracts placed rooms (Number, Name, Level, Area in m², Perimeter in m) and exports a UTF-8 CSV ready for Excel and BOQ schedules. |
| **Batch Sheet Creator** | `scripts/batch_sheet_creator.py` | Rapidly generates multiple architectural sheets using a chosen Title Block, custom prefix, and sequential numbering while preventing duplicates. |

## Requirements

- **Autodesk Revit** (2020 – 2025)
- **pyRevit** (v4.8 or later)

## Installation & Usage

1. Clone or download this repository:
   ```bash
   git clone [https://github.com/theamrei/revit-arch-automation.git](https://github.com/theamrei/revit-arch-automation.git)
