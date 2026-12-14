# Docker Troubleshooting (Real Problems)

Small real-world issues I see often. Commands are safe/read-only unless noted.

## 1) Container exits immediately
```bash
docker ps -a
docker logs <container>
docker inspect <container> --format '{{.State.ExitCode}} {{.State.Error}}'
```
Common causes: wrong command, missing env var, app crash, port already in use.

## 2) "Port is already allocated"
```bash
# Linux
ss -tulpn | grep :8080
# Docker view
docker ps --format 'table {{.Names}}\t{{.Ports}}'
```
Fix: stop conflicting process/container or map a different host port (`-p 8081:8080`).

## 3) Container can't reach another container
```bash
docker network ls
docker network inspect <network>
docker exec -it <container> sh -c "getent hosts db || ping -c1 db"
```
Common causes: different networks, wrong service name, app listening on 127.0.0.1 only.

## 4) Disk fills up
```bash
docker system df
docker image ls
docker volume ls
```
Cleanup (careful): `docker system prune` removes unused objects (do not run blindly on prod).

## 5) "Permission denied" on mounted volume
```bash
ls -ld ./data
docker exec -it <container> id
```
Common causes: UID/GID mismatch, SELinux label issue (`:z`/`:Z` on SELinux systems), read-only mount.

## Quick evidence checklist
- container name/id, image tag
- exit code + last 50 log lines
- port mapping / network / volume mounts
- host OS and Docker version (`docker version`)
