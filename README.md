# Cyberdelia Resolutions

<p align="center">
  <img src="assets/icon.png" alt="Cyberdelia Resolutions icon" width="200">
</p>

[![Tests](https://github.com/cyberdeliaAI/ComfyUI-Cyberdelia-Resolutions/actions/workflows/tests.yml/badge.svg)](https://github.com/cyberdeliaAI/ComfyUI-Cyberdelia-Resolutions/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Use the same three ComfyUI nodes across different image models to choose a starting size, align Impact Pack detailer crops, and resize images. The nodes work without loading a model or changing sampler settings.

**Upgrading from Anima Resolutions?** Update your existing installation. The package ID (`comfyui-anima-resolutions`) and all three node IDs are unchanged, so saved workflows keep working.

## Nodes

Find all three nodes under **Cyberdelia → Resolutions**.

### Cyberdelia Resolutions

Pick a resolution group (`1024`, `1280`, or `1536`) and a preset from the `ratio` menu. Connect `width` and `height` to the corresponding inputs on your latent node. The `resolution` output gives the group size. All three outputs are integers.

For example, choose `1024` and `896x1120 (4:5)` for a portrait, or `1120x896 (5:4)` for landscape. Both orientations are available in all three groups.

### Cyberdelia Detailer Align Hook

Connect `detailer_hook` to the matching input on an Impact Pack detailer node, such as Detailer For Each. The hook rounds the crop width and height up to a multiple of 8, 16, 32 (default), or 64. Select `none` to keep the original dimensions.

This node requires [ComfyUI Impact Pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack). The other nodes work without Impact Pack.

### Cyberdelia Image Scale By Multiple

Scale an `IMAGE` by a chosen factor while keeping the resulting width and height divisible by 8, 16, 32, or 64. The node also outputs the final `width`, `height`, and actual average `applied_scale`. Set `max_long_edge` to `0` for no limit.

ComfyUI handles resizing with nearest-exact, bilinear, area, bicubic, or Lanczos (default).

## Example First-Pass Resolutions

These examples cover roughly 1 to 1.6 megapixels. Check your model's recommended dimensions before choosing a preset. Higher resolutions can take longer and use more VRAM.

| Size | Best for | Megapixels |
| --- | --- | --- |
| 1024x1024 | square / general use | 1.05 MP |
| 896x1120 | portrait (4:5) | 1.00 MP |
| 1120x896 | landscape (5:4) | 1.00 MP |
| 896x1344 | portrait | 1.20 MP |
| 1024x1536 | high portrait | 1.57 MP |
| 1344x896 | landscape | 1.20 MP |
| 1536x1024 | wide landscape | 1.57 MP |
| 1536x864 | cinematic wide | 1.33 MP |

If your workflow uses the optional 1.5x image scale, the final image will be larger than the selected first-pass size. For example, `1024x1536` becomes `1536x2304`. The scale node snaps the result to the selected multiple when necessary.

## Installation

### Via ComfyUI Manager (Recommended)
1. Open ComfyUI Manager
2. Search for **Cyberdelia Resolutions** or the package ID `comfyui-anima-resolutions`
3. Click Install
4. Restart ComfyUI

### Manual Installation
1. Navigate to your ComfyUI custom nodes directory.
   ```bash
   cd ComfyUI/custom_nodes
   ```

2. Clone this repository.
   ```bash
   git clone https://github.com/cyberdeliaAI/ComfyUI-Cyberdelia-Resolutions.git
   ```

3. Restart ComfyUI


## Available Resolutions

### 1024 Resolution
- 1024x1024 (1:1)
- 1120x896 (5:4)
- 896x1120 (4:5)
- 1152x896 (9:7)
- 896x1152 (7:9)
- 1152x864 (4:3)
- 864x1152 (3:4)
- 1344x896 (3:2)
- 1248x832 (3:2)
- 896x1344 (2:3)
- 832x1248 (2:3)
- 1280x720 (16:9)
- 720x1280 (9:16)
- 1344x576 (21:9)
- 576x1344 (9:21)

### 1280 Resolution
- 1280x1280 (1:1)
- 1440x1152 (5:4)
- 1152x1440 (4:5)
- 1440x1120 (9:7)
- 1120x1440 (7:9)
- 1472x1104 (4:3)
- 1104x1472 (3:4)
- 1536x1024 (3:2)
- 1024x1536 (2:3)
- 1536x864 (16:9)
- 864x1536 (9:16)
- 1680x720 (21:9)
- 720x1680 (9:21)

### 1536 Resolution
- 1536x1536 (1:1)
- 1680x1344 (5:4)
- 1344x1680 (4:5)
- 1728x1344 (9:7)
- 1344x1728 (7:9)
- 1728x1296 (4:3)
- 1296x1728 (3:4)
- 1872x1248 (3:2)
- 1248x1872 (2:3)
- 2048x1152 (16:9)
- 1152x2048 (9:16)
- 2016x864 (21:9)
- 864x2016 (9:21)

