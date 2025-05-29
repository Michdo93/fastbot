# FastBot

---

## ⚙️ Initial Setup

After robot assembly, these are the steps to setup the robot's software:

1. [Flash FastBot image](docs/install_fastbot_image.md) in Raspberry Pi's mini SD card.

### Configure LSX10 LiDAR parameters:
1. Create a parameter file for volume mounting if it doesn't exist:
```
sudo nano ~/git-repo/fastbot/docker/volumes/lsx10.yaml
```
2. Fill out the file with these contents:
```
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
```
3. Update the `docker-compose.yaml` to mount the LSX10 configuration file. Add this line to the volumes section:

```
- ./volumes/lsx10.yaml:/root/ros2_ws/install/lslidar_driver/share/lslidar_driver/params/lsx10.yaml
```

4. Restart the docker container for changes to take effect:

```
docker compose -f ~/git-repo/fastbot/docker/docker-compose.yaml restart
```
5. If it's not running, bring it up:
```
docker compose -f ~/git-repo/fastbot/docker/docker-compose.yaml up
```
---

## 🐳 Docker Container

✅ The container will always run at boot, which will make the FastBot immediately available.

* Check FastBot's ROS 2 topics:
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
