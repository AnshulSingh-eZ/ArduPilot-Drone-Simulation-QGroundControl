# Drone Project with ArduPilot

This project uses the powerful [ArduPilot](https://ardupilot.org/) open-source autopilot system  
for drone control, development, and simulation.

> ⚠️ The `ardupilot/` folder is **large and not included** in this repository.  
> Please follow the guide below to install it manually on your system.

---

## Files in this Repo

- `main.py` – main project script
- `README.md` – this file
- `ardupilot/` – (not included) → install using the steps below

---

## How to Install ArduPilot

### Recommended Setup: WSL on Windows

You can install and simulate ArduPilot using **WSL (Windows Subsystem for Linux)** and Ubuntu.

---

### 🔧 Step-by-Step Guide (WSL or Ubuntu)

#### 1. Install WSL (Windows only)

If you’re on Windows, install **WSL 2** and Ubuntu from the Microsoft Store:

[🔗 Microsoft Guide to Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install)

#### 2. Open WSL terminal (Ubuntu) and install dependencies:

```bash
sudo apt update
sudo apt install git wget python3 python3-pip python3-venv \
                 python3-dev build-essential ccache gawk \
                 cmake ninja-build libtool libxml2-dev \
                 libxslt-dev pkg-config zip unzip
```

#### 3. Now we need to install ArduPilot:
```bash
git clone https://github.com/ArduPilot/ardupilot.git
cd ardupilot
```

#### 4. Setup submodules:
```bash
./waf submodules
./waf configure --board sitl
./waf copter
```

TIP : Create a python virtual environment (optional):

```bash
python3 -m venv venv
source venv/bin/activate
```


Now, Setup is Complete and we could easily simulate a drone and fetch telemetry data from the python scripts.

Commands for simulation:
```bash
cd ardupilot/Tools/autotest
./sim_vehicle.py -v ArduCopter -N --out=udp:127.0.0.1:14550
```

The drone will be stationary to fly it, we need to install QGroundControl.

For Windows/Linux we could download it form here : https://docs.qgroundcontrol.com/master/en/qgc-user-guide/getting_started/download_and_install.html

For Raspberry Pi 4, I recommend : https://github.com/sidharthmohannair/Installing-QGroundControl-on-Ubuntu-ARM64-using-Flatpak


We need to rerun the drone with the following command: 
```bash
./sim_vehicle.py -v ArduCopter -N --out=udp:127.0.0.1:14550 --out=udp:127.0.0.1:14551
```

QGC will automatically detect your drone and you can set the flight path accordingly.


Thanks and Regards

Anshul Singh
