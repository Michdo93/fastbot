#!/bin/bash

# Use the ROBOT_NAME environment variable, or default to fastbot_1 if unset
robot_name=${ROBOT_NAME:-fastbot_1}

# Process the lsx10.yaml file to substitute environment variables
envsubst < /root/ros2_ws/install/lslidar_driver/share/lslidar_driver/params/lsx10.yaml > /tmp/lsx10_processed.yaml

# Copy the processed file back
cp /tmp/lsx10_processed.yaml /root/ros2_ws/install/lslidar_driver/share/lslidar_driver/params/lsx10.yaml

ros2 launch lslidar_driver lslidar_launch.py namespace:=$robot_name &
sleep 2
ros2 launch fastbot_bringup bringup.launch.xml robot_name:=$robot_name
