#!/bin/bash


ros2 launch lslidar_driver lslidar_launch.py &
sleep 2
ros2 launch fastbot_bringup bringup.launch.xml 
