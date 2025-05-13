# FastBot Setup - Raspicam

   1. Edit `/boot/firmware/config.txt`:
   ```bash
   sudo nano /boot/firmware/config.txt
   ```

   2. Make the following changes:
      - Find and set `camera_auto_detect=0` to prevent hardware overlays that use the unicam driver
      - At the end of the file, add `start_x=1` to enable the camera using the legacy driver

   The relevant parts of your config.txt file should look similar to this:
   ```
   # Autoload overlays for any recognized cameras or displays that are attached
   # to the CSI/DSI ports. Please note this is for libcamera support, *not* for
   # the legacy camera stack
   camera_auto_detect=0
   display_auto_detect=1

   [all]
   start_x=1
   ```

   3. Reboot the Raspberry Pi:
   ```bash
   sudo reboot
   ```

   4. After rebooting, verify the camera driver has been correctly set to use the legacy driver:
   ```bash
   v4l2-ctl -D
   ```

   ✅You should see output that includes `Driver name: bm2835 mmal`. This indicates the camera is now using the legacy driver which is compatible with ROS 2 `v4l2_camera`.
