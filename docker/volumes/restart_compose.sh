#!/bin/bash
sleep 10
# modifications required by Ruben to use his docker+zenoh
# if something goes wrong, blame Ruben
docker compose -f /home/fastbot/git-repo/fastbot/docker/docker-compose.yaml down || true
docker compose -f /home/fastbot/git-repo/fastbot/docker/docker-compose.yaml up -d

