# Lab Execution Results (Recorded on Ubuntu VM)

Recorded on **UTM Ubuntu VM** (`adarshbytes@akp`, `Ubuntu 26.04.1 LTS (Resolute Raccoon)`, `Linux 7.0.0-56-generic aarch64`).

---

## 1. Linux VM & System Administration

```text
$ uname -a
Linux akp 7.0.0-56-generic #56-Ubuntu SMP PREEMPT_DYNAMIC Mon Dec  7 15:41:59 UTC 2026 aarch64 GNU/Linux

$ free -h
Mem:           2.6Gi       332Mi       1.7Gi       5.2Mi       619Mi       2.2Gi
Swap:          1.5Gi          0B       1.5Gi

$ df -h /
Filesystem                         Size  Used Avail Use% Mounted on
/dev/mapper/ubuntu--vg-ubuntu--lv  9.8G  5.8G  3.5G  63% /

$ id
uid=1000(adarshbytes) gid=1000(adarshbytes) groups=1000(adarshbytes),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),101(lxd)

$ ls -la ~/lab-practice/notes.txt
-rw-r----- 1 adarshbytes adarshbytes 15 Dec 24 13:30 /home/adarshbytes/lab-practice/notes.txt
```

---

## 2. Networking (`ip`, `ping`, `nslookup`, `curl`, `ss`)

```text
$ ip -brief addr show
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s1           UP             192.168.64.2/24 metric 100 ...

$ ip route show
default via 192.168.64.1 dev enp0s1 proto dhcp src 192.168.64.2 metric 100

$ ping -c 2 1.1.1.1
2 packets transmitted, 2 received, 0% packet loss, rtt min/avg/max/mdev = 8.755/11.271/13.788/2.516 ms

$ ping -c 2 github.com
2 packets transmitted, 2 received, 0% packet loss, rtt min/avg/max/mdev = 10.489/10.544/10.599/0.055 ms

$ nslookup github.com
Server:		127.0.0.53
Address:	127.0.0.53#53
Non-authoritative answer:
Name:	github.com
Address: 4.186.157.192

$ curl -I -s https://example.com | head -n 6
HTTP/2 200
date: Thu, 24 Dec 2026 13:31:41 GMT
content-type: text/html; charset=utf-8
server: cloudflare
```

---

## 3. Docker Build, Ports, Logs & Container Networking

- **Docker Engine:** `29.10.2` (Client & Server)
- **Image Built:** `lab-web-app:v1` (`ab06d784a63b`, `203MB` disk usage / `43.6MB` content size)
- **Container:** `lab-app` (`8922eca0165d`) on custom bridge network `lab-net` (`172.18.0.2/16`)
- **Port Mapping:** `8080/tcp -> 0.0.0.0:8080`

```text
$ curl -s http://localhost:8080/health
{
  "status": "ok"
}

$ docker logs lab-app
Listening on http://0.0.0.0:8080
172.18.0.1 - - [24/Dec/2026 13:33:09] "GET /health HTTP/1.1" 200 -
172.18.0.1 - - [24/Dec/2026 13:33:09] "GET /info HTTP/1.1" 200 -

$ docker run --rm --network lab-net curlimages/curl -s http://lab-app:8080/info
{
  "service": "lab-web-app",
  "hostname": "8922eca0165d",
  "platform": "Linux-7.0.0-56-generic-aarch64-with-glibc2.41",
  "architecture": "aarch64",
  "python_version": "3.12.16",
  "port": 8080,
  "client_ip": "172.18.0.3",
  "timestamp_utc": "2026-12-24T13:33:12.334783+00:00"
}
```
