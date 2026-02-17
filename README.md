# Move Object Origin

A Blender addon that sets an object's origin to a chosen corner of its bounding box and optionally moves the object to the global origin (0,0,0).

It is useful to me as using the Blender FabEx addon for CNC it is always useful to move the origin of pieces to control how it should CNC

## Requirements

- Blender 4.2 or newer (including Blender 5.x)

## Installation

1. Zip the `myaddon` folder (must contain `__init__.py` and `blender_manifest.toml`)
2. In Blender: **Edit > Preferences > Get Extensions**
3. Click the dropdown arrow and choose **Install from Disk**
4. Select the zip file
5. Enable the addon

## Usage

1. Select a mesh object in Object mode
2. Run via one of:
   - **Object menu** (3D Viewport header) > Move Object Origin
   - **Right-click context menu** > Move Object Origin
3. A popup dialog appears with the following options:

| Option | Choices | Description |
|--------|---------|-------------|
| Z (Up/Down) | Bottom / Top | Bottom or top of bounding box |
| X (Left/Right) | Left / Right | Left (negative X) or right (positive X) side |
| Y (Front/Back) | Front / Back | Front (negative Y) or back (positive Y) side |
| Move to Global Origin | Checkbox | Move the object so the new origin sits at 0,0,0 |

4. Click **OK** to apply

## How It Works

The addon calculates the target point from the object's world-space bounding box based on the user's axis choices (e.g. Bottom-Left-Front = min X, min Y, min Z). It then moves the object's origin to that point using the 3D cursor method. If "Move to Global Origin" is checked, the object is repositioned so the new origin is at (0, 0, 0).
