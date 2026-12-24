# 2. Networking Lab (`ping`, `curl`, `ip`, `nslookup`)

Run these commands inside your Linux VM (`multipass shell lab-vm`) to observe standard Linux networking tools. *(Note: macOS uses `ifconfig` instead of `ip` by default, so running these in your Ubuntu VM gives you the real Linux `ip` command.)*

---

## 1. `ip` — Interfaces, IP Addresses, and Routing

```bash
# Show all network interfaces and their IPv4/IPv6 addresses
ip addr show
# Short form:
ip a

# Show link-layer (MAC address, UP/DOWN state, MTU)
ip link show

# Show the kernel routing table (find your default gateway)
ip route show
```

**What to look for:**
- `lo` (`127.0.0.1/8`): Loopback interface used for local communication inside the machine.
- `eth0` / `enp0s1`: Primary virtual network interface with your VM's private IP.
- `default via <gateway-ip>`: The router IP your VM sends external traffic to.

---

## 2. `ping` — ICMP Reachability & Latency

```bash
# Test loopback (local TCP/IP stack)
ping -c 4 127.0.0.1

# Test DNS + external internet connectivity (4 packets)
ping -c 4 1.1.1.1
ping -c 4 github.com
```

**What to look for:**
- `ttl=` (Time To Live): Decrements by 1 at each router hop.
- `time=X ms`: Round-trip time (RTT).
- `0% packet loss`: Confirms healthy reachability.

---

## 3. `nslookup` — DNS Resolution

```bash
# Basic A/AAAA lookup using the system's configured DNS resolver
nslookup github.com

# Query a specific DNS server (e.g., Cloudflare 1.1.1.1 or Google 8.8.8.8)
nslookup github.com 1.1.1.1

# Query specific record types
nslookup -type=MX gmail.com
nslookup -type=TXT github.com
nslookup -type=NS cloudflare.com

# Reverse DNS lookup (IP -> hostname)
nslookup 1.1.1.1
```

**What to look for:**
- `Server:` and `Address:` at the top show which DNS resolver answered.
- `Non-authoritative answer:` means the result came from a recursive resolver's cache.

---

## 4. `curl` — HTTP Requests, Headers & Troubleshooting

```bash
# Fetch only HTTP response headers (HEAD request)
curl -I https://example.com

# Fetch body and follow redirects (-L)
curl -L https://httpbin.org/get

# Verbose mode (-v): inspect DNS, TLS handshake, request headers, and response headers
curl -v https://example.com

# Silent mode (-s) + show HTTP status code only
curl -s -o /dev/null -w "%{http_code}\n" https://example.com

# Test your local lab app once it is running
curl -s http://localhost:8080/health
curl -s http://localhost:8080/info
```

---

## 5. Listening Ports & Sockets (`ss`)

```bash
# Show all listening TCP and UDP ports with process names
sudo ss -tulnp
```

Flags: `-t` (TCP), `-u` (UDP), `-l` (listening), `-n` (numeric ports), `-p` (process).
