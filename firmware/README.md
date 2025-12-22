# Copilot Car - ESP-IDF Firmware

This is the ESP-IDF (native Espressif framework) version of the Copilot Car camera streamer. This approach keeps your laptop on your home WiFi while the ESP32-S3 still serves the camera stream.

## Project Structure

```
firmware/
  ├── CMakeLists.txt          # Root ESP-IDF build config
  ├── sdkconfig.defaults      # Default board settings (ESP32-S3)
  └── main/
      ├── CMakeLists.txt      # Component build config
      ├── idf_component.yml   # Component metadata
      └── main.c              # Camera + WiFi AP server code
```

## Prerequisites

1. **ESP-IDF extension installed** in VS Code (you already have this ✓)
2. **ESP32-S3 XIAO connected** to your laptop via USB

## Build & Flash Steps

### Step 1: Open the firmware folder in VS Code
```powershell
cd e:\ampere\firmware
code .
```

### Step 2: In VS Code, open the Command Palette (Ctrl+Shift+P) and run:
```
ESP-IDF: Create New ESP-IDF Project from Extension Template
```
- This will initialize the ESP-IDF environment and detect your board.

### Step 3: Configure the target (if prompted)
```
ESP-IDF: Set Espressif Device Target
```
- Select: **esp32s3**

### Step 4: Build the project
```
ESP-IDF: Build your Project
```
- Wait for the build to complete (check the Terminal output).

### Step 5: Flash to the board
```
ESP-IDF: Flash your Project to the Device
```
- Select your COM port when prompted
- The firmware will upload and restart the ESP32-S3

### Step 6: View logs (optional)
```
ESP-IDF: Monitor the Device
```
- This opens a serial terminal showing logs from the device.
- You should see:
  ```
  WiFi AP started. SSID: copilot-001, Password: 12345678
  Camera initialized successfully
  Camera Ready! Use 'http://192.168.4.1/' to connect
  ```

## Using the Camera Stream

Once flashed:

1. **Connect to the WiFi hotspot:**
   - SSID: `copilot-001`
   - Password: `12345678`

2. **Open the stream in a browser:**
   - Go to: `http://192.168.4.1/`
   - You should see the live camera feed.

3. **Run the Python control script:**
   ```powershell
   cd e:\ampere
   python stream.py
   ```
   - Paste the URL: `http://192.168.4.1/`
   - The window will show live video with face detection.

## Troubleshooting

**Build fails with "IDF_PATH not found":**
- The ESP-IDF extension will set up IDF_PATH automatically. If it doesn't:
  1. Run: `ESP-IDF: Install ESP-IDF`
  2. Choose the latest stable version (e.g., v5.1.x)
  3. Wait for installation to complete, then try building again.

**Flash fails ("COM port not found"):**
- Check Device Manager (Windows) for your USB device
- On XIAO ESP32S3, the COM port might be labeled "USB Serial Device"
- Ensure the device is in bootloader mode (try holding BOOT while plugging in)

**Camera stream blank:**
- Check that the camera module is properly seated on the XIAO board
- Verify pin connections match the `#define` values in `main.c`

## Notes

- The firmware runs the WiFi hotspot on port 80 (HTTP)
- The stream endpoint is at the root path: `/`
- PSRAM is enabled for better frame buffering
- Logs are printed to Serial at 115200 baud
