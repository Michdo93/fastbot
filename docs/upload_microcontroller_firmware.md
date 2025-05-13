# FastBot Setup - Microcontroller

## 1. Connect microcontroller to PC

* Upload firmware to the Arduino nano. 

In your PC, clone [`ros_arduino_bridge` repository](https://bitbucket.org/theconstructcore/ros_arduino_bridge.git):

```bash
cd
mkdir git-repo
cd git-repo
git clone https://bitbucket.org/theconstructcore/ros_arduino_bridge.git
```

## 2. Install Arduino IDE 

### Linux


```bash
sudo apt update
sudo apt install arduino
```

### Windows, Mac

Download from [here](https://www.arduino.cc/en/software).


## 3. Upload firmware to microcontroller

1. Open the Arduino IDE. It should appear in your applications. If you are using Windows or Mac, you can find the installation instructions [here](https://www.arduino.cc/en/software).
2. Click `File`->`Open` and select `ROSArduinoBridge.ino`, located in `~/git-repo/ros_arduino_bridge/ROSArduinoBridge/ROSArduinoBridge.ino`.
   
   ![Arduino IDE File Open](images/arduino-ide-file-open.png)
   ![Arduino IDE ROSArduinoBridge](images/arduino-ide-rosarduinobridge.png)

3. Select `Arduino Nano` under `Tools` ➡️ `Board`:

   ![Arduino IDE Board Selection](images/arduino-ide-board.png)

4. Select the port being used by microcontroller (usually `/dev/ttyUSB0` or similar) under `Tools` ➡️ `Port`.

   ![Arduino IDE Port Selection](images/arduino-ide-port.png)

5. Click `Upload`. You should see an output like this:

   ![Done Uploading](images/done-uploading.png)

✅ Arduino Nano firmware has been uploaded.

