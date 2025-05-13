# FastBot Setup - Raspberry Pi

## 1. Install Ubuntu Server in SD Card

We will use Ubuntu 22.04 as the operating system because ROS 2 and robotics in general is programmed in Linux.

The first step is to flash the SD Card with Ubuntu.

The easiest way to do this is to use the [Raspberry Pi Imager](). You can select an Ubuntu image when flashing your SD card.

![RPi Imager Ubuntu](images/rpi-imager-ubuntu.png)

Use the mini SD card and a USB-SD adapter to connect it to your PC.

1. If you are on Ubuntu, open the terminal and run:

```bash
sudo apt update
sudo apt install snapd
sudo snap install rpi-imager
```

If you are on Windows or Mac, follow [these](https://www.raspberrypi.com/software/) installation instructions.

2. Insert SD card in your PC.
3. Look for `Imager` in your system and open it.
4. Choose `Raspberry Pi 4` as the device.
5. Choose `Other general-purpose OS` ➡️ `Ubuntu` ➡️ `Ubuntu Server 22.04 (64-bit)` as the Operating System.
6. Choose your SD card as the storage. Make sure you select the correct device. Look for the device's capacity for help.

![RPi Imager](images/rpi-imager.png)

6. Click `Next`
7. When `Use OS customisation?`popup appears, select `Edit Settings`.

![RPi Imager Customization](images/rpi-imager-us-customisation.png)

8. Set the **username and hostname** as `fastbot`.
10. Set a password for `fastbot`.
11. Select `Configure wifi` and add your WiFi network to `SSID` and its password.
12. Select `Set locale settings` and choose your region and keyboard layout.

![RPi Imager OS Settings](images/rpi-imager-os-settings.png)

13. Under `SERVICES TAB`, ensure `Enable SSH` is selected.

![RPi Imager SSH](images/rpi-imager-services-ssh.png)

15. Click `Save`.
16. In `Use OS customisation?`popup, select `YES`.
17. Flash the SD card.

Wait for the process to complete. 

![RPi Imager Flashing](images/rpi-imager-flashing.png)

* Once it's done, **eject it and plug it back in**. Let's set a static IP for easy access.

![RPi Imager Done](images/rpi-imager-done.png)

## 2. Set static IP

When a new device joins your network, the most likely scenario is that your router's DHCP server will assign a random IP to the Pi running the SD card.

This usually leads to confusion about the IP address of the pi. You'll need the IP to be able to `ssh` into it (access from your PC). If you don't want to do that, then you must connect a keyboard and screen to the Pi, and work with it that way. We recommend `ssh`.

1. Once the SD is connected to your PC, look for `system-boot` device that appears in your PC.

![System Boot](images/system-boot.png)

2. Navigate to `/system-boot/`
3. Open the file `network-config`. You must have permissions to modify it.
4. Look for `wifis` and modify as following:

```yaml
network:
  version: 2
  renderer: networkd
  wifis:
    wlan0:
      dhcp4: no
      optional: true  # Allows booting even if Wi-Fi is not available
      addresses:
        - 192.168.1.100/24  # Static IP
      gateway4: 192.168.1.1  # Router IP
      nameservers:
        addresses:
          - 8.8.8.8
          - 1.1.1.1
      access-points:
        "SSID_WIFI_NETWORK_HERE":  # Double check it's correct!
          password: "PASSWORD_HERE"  # Double check it's correct!
```

* `dhcp4: no` is to prevent your router's DHCP to set a random IP
* `addresses: - 192.168.1.100/24` sets the desired IP address. In this case, it will be `192.168.1.100`

Now the Pi has an IP that will never change, `192.168.1.100`. You will use this to remotely access it through `ssh`.

5. Save file and eject SD card from your PC.

## 3. SSH into Raspberry Pi

With a known username and IP address, you can `ssh` into the Pi now:

1. Insert SD card into Raspberry Pi.
2. Turn the Pi on with the USB-C charger cable connected to your computer.
3. After a couple of minutes, `ssh` into the Pi.

```bash
ssh fastbot@192.168.1.100
```

* Enter your password.

✅ You should now be inside your Pi.

