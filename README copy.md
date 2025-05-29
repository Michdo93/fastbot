# FastBot

---

## ⚙️ Initial Setup

After robot assembly, these are the steps to setup the robot's software:

1. [Install Ubuntu server 22.04](docs/install_ubuntu_server.md) LTS in Raspberry Pi's mini SD card.
2. SSH into server in Raspberry Pi.
3. Install `git`:
```
sudo apt update
sudo apt install git -y 
```

4. Clone this repo in `~/git-repo`:
```
cd && mkdir git-repo
cd git-repo/
git clone -b docker https://bitbucket.org/theconstructcore/fastbot.git
```

5. Run script `/home/fastbot/git-repo/fastbot/docker/install_docker.sh`:
🔎 Make sure to follow [`install_ubuntu_server.md`](docs/install_ubuntu_server.md) to set username as `fastbot`.
```
/home/fastbot/git-repo/fastbot/docker/install_docker.sh
```

6. Add docker to sudo group:
```
sudo groupadd docker
sudo usermod -aG docker $USER
```

7. Log out and log back in for groups to be re-evaluated.

8. Add udev rules for Arduino and LSLiDAR:
```
# Copy the udev rules files to the system directory
sudo cp ~/git-repo/fastbot/files/arduino-nano.rules /etc/udev/rules.d/
sudo cp ~/git-repo/fastbot/files/lslidar-n10.rules /etc/udev/rules.d/

# Reload udev rules
sudo udevadm control --reload-rules
sudo udevadm trigger

# Verify that the rules are working (should show the symbolic links)
ls -la /dev/arduino_nano /dev/lslidar
```

9. Configure LSX10 LiDAR parameters:
```
# Create a directory for volume mounts if it doesn't exist
mkdir -p ~/git-repo/fastbot/docker/volumes/

# Create the lsx10.yaml file with your LiDAR configuration
# Example configuration for LSX10 N10 model:
cat > ~/git-repo/fastbot/docker/volumes/lsx10.yaml << 'EOL'
/lslidar_driver_node:
  ros__parameters: 
    frame_id: fastbot_laser_link
    group_ip: 224.1.1.2
    add_multicast: false 
    device_ip: 192.168.1.200
    device_ip_difop: 192.168.1.102
    msop_port: 2368
    difop_port: 2369
    lidar_name: N10
    angle_disable_min: 0.0
    angle_disable_max: 0.0
    min_range: 0.0
    max_range: 200.0
    use_gps_ts: false
    scan_topic: /scan
    interface_selection: serial
    serial_port_: /dev/lslidar
    high_reflection: false
    compensation: false
    pubScan: true
    pubPointCloud2: false
    pointcloud_topic: /lslidar_point_cloud
EOL

# Update the docker-compose.yaml to mount the LSX10 configuration file
# Add this line to the volumes section:
# - ./volumes/lsx10.yaml:/root/ros2_ws/install/lslidar_driver/share/lslidar_driver/params/lsx10.yaml
```

10. [Configure Raspberry Pi Camera for compatibility with `v4l2_camera`.](docs/raspicam_v4l2.md)

11. [Upload `ROSArduinoBridge.ino` to Arduino with Arduino's IDE](docs/upload_microcontroller_firmware.md).

---

## 🐳 Run Docker Container

1. To start the FastBot, use our Docker compose:
```
docker compose -f ~/git-repo/fastbot/docker/docker-compose.yaml up -d
```

✅ The container will now always run at boot, which will make the FastBot immediately available.

2. Check FastBot's ROS 2 topics:
```
ros2 topic list
```


---
* Check running containers:
```
docker ps
```
* Check container logs:
```
docker logs -f fastbot-humble-container
```
* Restart with:
```
docker compose -f ~/git-repo/fastbot/docker/docker-compose.yaml restart
```
