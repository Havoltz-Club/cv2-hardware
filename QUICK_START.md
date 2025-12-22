# Quick Start: Copilot Car Camera Stream

## Problem
Your Arduino sketch uploads to the ESP32-S3, but when you connect to the `copilot-001` WiFi, you lose internet, so you can't troubleshoot or run Python scripts.

## Solution: Use Arduino IDE (Simplest)

### Step 1: Open Arduino IDE
- Launch Arduino IDE
- File → Open → Select `CopilotCar.ino` (or `CopilotCar-Updated.ino`)

### Step 2: Configure for ESP32-S3 XIAO
In Arduino IDE:
1. Tools → Board → Search "ESP32S3"
2. Select: **ESP32S3 Dev Module**  
3. Tools → Port → Select your COM port
4. Tools → Upload Speed → **921600**

### Step 3: Connect Camera Module
Ensure the OV2640/OV5640 camera module is plugged into the XIAO's flex connector.

### Step 4: Upload
- Click the **Upload button** (→ icon)
- Wait for: `Uploading... Done!`
- Serial Monitor should show:
  ```
  Camera Ready! Use 'http://192.168.4.1' to connect
  ```

### Step 5: Test in Browser
1. Connect your laptop to WiFi: `copilot-001` (password: `12345678`)
2. Open any browser
3. Go to: `http://192.168.4.1`
4. You should see live video

### Step 6: Run Python Script
With laptop still connected to copilot-001:
```powershell
cd e:\ampere
python stream.py
```
- When prompted for URL, press Enter (uses `http://192.168.4.1/`)
- Live video with face detection should appear

## Keyboard Controls
- **ESC**: Exit
- **R**: Change resolution
- **Q**: Change quality
- **A**: Toggle white balance

## Why This Works Better Than ESP-IDF
- Arduino IDE is pre-configured for ESP32
- Simpler build system
- Your code is already in Arduino format
- Fewer dependencies to install

## Troubleshooting

**"COM port not found"**
- Check Device Manager (Windows key + X → Device Manager)
- Look for "USB Serial Device" or similar
- Update Arduino IDE's ESP32 core: Tools → Board Manager → Search "esp32" → Click update

**"Camera Ready" message not appearing in Serial Monitor**
- Try different USB cable (some are charge-only)
- Check Tools → Serial Monitor baud rate is set to **115200**
- Reinstall USB drivers for your board

**Video stream shows black screen**
- Ensure camera module is seated correctly
- Check pin definitions match your board's pinout
- Try reducing resolution in stream.py (press 'R')

## Next Steps
1. Verify camera stream works in browser
2. Run `stream.py` for Python control interface
3. Expand with motor controls, recording, etc.
