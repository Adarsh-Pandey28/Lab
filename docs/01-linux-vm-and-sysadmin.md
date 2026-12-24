# 1. Linux VM Setup & Basic System Administration

## Part A: Set Up a Linux Environment

Because you are on **macOS (Apple Silicon / `arm64`)**, WSL (Windows Subsystem for Linux) is Windows-only. The cleanest way to run an Ubuntu Linux VM on macOS is **Multipass** (CLI-based, fast) or **UTM** (GUI-based).

### Option 1: Multipass (Recommended CLI VM)

```bash
# Install Homebrew if you don't have it yet: https://brew.sh
brew install --cask multipass

# Launch an Ubuntu 24.04 LTS VM named "lab-vm"
multipass launch 24.04 --name lab-vm --cpus 2 --memory 2G --disk 10G

# Open an interactive shell inside the Ubuntu VM
multipass shell lab-vm
```

Useful Multipass management commands (run from macOS):
```bash
multipass list              # List VMs and their IP addresses
multipass info lab-vm       # CPU, memory, disk, and OS details
multipass stop lab-vm       # Shut down the VM
multipass start lab-vm      # Boot the VM again
```

### Option 2: UTM (GUI VM for macOS)

1. Download **UTM** from [mac.getutm.app](https://mac.getutm.app/) or `brew install --cask utm`.
2. Download an **Ubuntu Server for ARM64** ISO from ubuntu.com.
3. Create a new **Virtualize -> Linux** VM in UTM, attach the ISO, and complete the installer.

*(On Windows, you would run `wsl --install` in PowerShell as Administrator to install Ubuntu on WSL2.)*

---

## Part B: Practise Linux Commands & Basic System Administration

Run these inside your Linux VM (`multipass shell lab-vm`).

### 1. System & Hardware Inspection
```bash
uname -a                    # Kernel name, version, and architecture
cat /etc/os-release         # Linux distribution & version
lscpu | head -n 15          # CPU architecture and cores
free -h                     # Memory (RAM + swap) usage
df -h                       # Disk space by filesystem
uptime                      # How long the system has been running & load average
```

### 2. Files, Directories & Text Processing
```bash
pwd                         # Print current working directory
mkdir -p ~/lab/logs         # Create nested directories
cd ~/lab
touch notes.txt
echo "hello linux" > notes.txt
echo "second line" >> notes.txt
cat notes.txt               # Print file contents
grep -n "linux" notes.txt   # Search for text with line numbers
find ~ -name "notes.txt"    # Locate files by name
cp notes.txt notes.bak
mv notes.bak logs/
ls -la logs/                # Long listing including hidden files
du -sh ~/lab                # Directory disk usage
```

### 3. Permissions & Ownership
```bash
ls -l notes.txt             # Inspect permissions (-rw-rw-r--)
chmod 640 notes.txt         # Owner rw-, group r--, others ---
chmod +x script.sh          # Make a script executable (if created)
id                          # Current user, UID, GID, and groups
sudo chown root:root logs/  # Change owner/group (use carefully)
```

### 4. Users, Processes & Services
```bash
whoami                      # Current username
ps aux | head -n 15         # Snapshot of running processes
top                         # Live process/CPU/memory monitor (press q to quit)

# Package management (Ubuntu/Debian)
sudo apt update && sudo apt install -y curl dnsutils net-tools

# Systemd services & logs
systemctl status ssh        # Check status of a service
journalctl -u ssh -n 20     # View last 20 log lines for a service
```

### 5. Create a Practice User (Basic Sysadmin)
```bash
sudo adduser labuser        # Interactive user creation
sudo usermod -aG sudo labuser  # Grant sudo privileges
su - labuser                # Switch to the new user
exit                        # Return to previous user
```
