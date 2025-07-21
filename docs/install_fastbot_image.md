# FastBot Setup - Raspberry Pi

## 1. Install FastBot image in SD Card

The first step is to flash the custom FastBot image in the Raspberry Pi's SD card. It is an Ubuntu 22.04 server with everything ready to start using the FastBot.

The easiest way to do this is to use the [Raspberry Pi Imager](https://www.raspberrypi.com/software/). 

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
3. Download the FastBot image [here](https://drive.google.com/drive/folders/1fViCr7HKWYbVm4Ek3prRAmf80c4OZNlg?usp=sharing). If you can't download it, contact info@theconstructsim.com.
3. Look for `Imager` in your system and open it.
4. Choose `Raspberry Pi 4` as the device.
5. Click on `CHOOSE OS` and select `Use custom - Select a custom .img from your computer`.
6. Select the file `fastbot.img.gz` that was downloaded in your PC.
6. Choose your SD card as the storage. Make sure you select the correct device. Look for the device's capacity for help.

![RPi Imager](images/rpi-imager.png)

6. Click `Next`
7. When `Use OS customisation?`popup appears, select `NO`.

![RPi Imager Customization](images/rpi-imager-us-customisation.png)

17. Flash the SD card.

Wait for the process to complete. 

![RPi Imager Flashing](images/rpi-imager-flashing.png)

* Once it's done, **eject it and plug it back in**. Let's add your WiFi network and password.

![RPi Imager Done](images/rpi-imager-done.png)

## 2. Connect to internet

To connect to the internet, you will need to edit a file of the burned SD card.

1. Once the SD is connected to your PC, look for `writable` device that appears in your PC.

![System Boot](images/system-boot.png)

2. Navigate to `/writable/etc/netplan`
3. Open the file `60-cloud-init-dhcp.yaml`. You must have permissions to modify it.
4. Look for `wifis` and replace the `REPLACE_WITH_YOUR...` with your WiFi network (SSID) and password:

```yaml
# /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg with the following:
# network: {config: disabled}
network:
    renderer: networkd
    version: 2
    wifis:
        wlan0:
            access-points:
                "REPLACE_WITH_YOUR_SSID":
                    password: "REPLACE_WITH_YOUR_PASSWORD"
            dhcp4: true
            nameservers:
                addresses:
                - 8.8.8.8
                - 1.1.1.1
                - 180.76.76.76 # Baidu
            optional: true 
```


5. Save file and eject SD card from your PC.

### Get FastBot IP address

Now that the FastBot connected to your WiFi, you need to know its IP so you can access it.

1. For this, download the app Network Scanner on your phone, available in [Android](https://play.google.com/store/apps/details?id=com.myprog.netscan&hl=en) and iOS.
2. Turn on the Raspberry Pi and wait around 2 to 3 minutes for it to boot.
3. In the app, scan your WiFi network and look for a hostname with the name `fastbot`.
4. Write down the IP below it.

## 3. Log in to Raspberry Pi

Now that is connected to the internet, access the RPi through `ssh` with the IP you wrote down:

```
ssh fastbot@[REPLACE_WITH_FASTBOT_IP]

```
* Once it boots, enter the fastbot login and password:
  
  * Username: `fastbot`
  * Password: `theconstruct`
  

✅ You should now be inside your Pi.

Lastly, inside the RPi, extract the newly assigned `off_the_shelf_id` in order to register the FastBot in The Construct:
```
sudo cat /var/lib/theconstruct.rrl/off_the_shelf_id
```
* Copy the displayed code and enter it in The Construct under `Manufacturer Registration`.

