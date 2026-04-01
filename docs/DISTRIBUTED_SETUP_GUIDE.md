# Distributed Church Stream Setup Guide
## OBSBOT Center + OBS Studio on Separate Computers

## 🏗️ Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   OBSBOT        │    │   Network       │    │   OBS Studio    │
│   Center        │◄──►│   Switch        │◄──►│   (Streaming)   │
│   Computer      │    │   (1 Gbps)      │    │   Computer      │
│                 │    │                 │    │                 │
│ • OBSBOT Center │    │ • NDI Streams   │    │ • OBS Studio    │
│ • Camera Control│    │ • SSH Control   │    │ • WebSocket     │
│ • NDI Output    │    │ • IP Cameras    │    │ • 4K Encoding   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📋 Prerequisites

### Hardware Requirements
- **Two computers** (Mac/Windows/Linux)
- **Gigabit network switch** (minimum 1 Gbps ports)
- **OBSBOT cameras** with NDI capability
- **Focusrite audio interface** (connected to streaming computer)
- **Red USB cables** for camera primary streams

### Software Requirements
- **OBSBOT Center** (camera control computer)
- **OBS Studio** (streaming computer)
- **NDI Tools** (both computers)
- **SSH Server** (OBSBOT computer)
- **Python 3.8+** with required packages

### Network Requirements
- **Gigabit Ethernet** between computers
- **WAYIOT network** connectivity
- **1 Gbps bandwidth** for 4K NDI streams
- **< 1% packet loss** for stable streaming

## 🔧 Setup Instructions

### Step 1: Network Configuration

1. **Connect both computers** to gigabit switch
2. **Assign static IPs** or use DHCP reservations:
   - OBSBOT Computer: `192.168.1.100`
   - OBS Computer: `192.168.1.101`
3. **Test connectivity** between machines:
   ```bash
   ping 192.168.1.100  # From OBS computer
   ping 192.168.1.101  # From OBSBOT computer
   ```

### Step 2: OBSBOT Computer Setup

1. **Install OBSBOT Center**
2. **Install NDI Tools**
3. **Enable SSH Server**:
   - **macOS**: System Preferences → Sharing → Remote Login
   - **Windows**: Install OpenSSH Server
4. **Configure NDI Output** in OBSBOT Center:
   - Enable NDI streaming for each camera
   - Set resolution to 3840x2160 (4K)
   - Verify NDI source names

### Step 3: OBS Studio Computer Setup

1. **Install OBS Studio**
2. **Install NDI Tools**
3. **Configure OBS WebSocket**:
   - Tools → WebSocket Server Settings
   - Enable WebSocket server
   - Set password
   - Note port (default: 4455)

### Step 4: Environment Configuration

1. **Copy distributed configuration**:
   ```bash
   cp .env.distributed .env
   ```

2. **Edit configuration** with your actual values:
   ```bash
   # Network IPs
   OBSBOT_COMPUTER_IP=192.168.1.100
   OBS_COMPUTER_IP=192.168.1.101
   
   # SSH credentials
   OBSBOT_COMPUTER_USER=your_username
   OBSBOT_COMPUTER_PASS=your_ssh_password
   
   # OBS WebSocket
   OBS_WEBSOCKET_PASSWORD=your_obs_password
   ```

### Step 5: Test Distributed Setup

1. **Run connectivity test**:
   ```bash
   python src/crew/distributed_church_stream.py
   ```

2. **Verify all components**:
   - ✅ Network connectivity between machines
   - ✅ OBSBOT Center running on remote computer
   - ✅ OBS WebSocket connected
   - ✅ NDI cameras detected
   - ✅ 4K settings applied

## 🔌 Connection Methods

### Method 1: NDI Streaming (Recommended)
- **Best quality**: Full 4K with low latency
- **Requirements**: Gigabit network, NDI license
- **Setup**: OBSBOT → NDI → OBS Studio

### Method 2: IP Streaming
- **Alternative**: RTSP/HTTP streams
- **Requirements**: Camera IP streaming capability
- **Setup**: OBSBOT → IP Stream → OBS Studio

### Method 3: Direct Capture
- **Fallback**: HDMI/SDI capture cards
- **Requirements**: Capture hardware
- **Setup**: OBSBOT → HDMI → Capture Card → OBS Studio

## 🚨 Troubleshooting

### Common Issues

#### "Cannot connect to OBSBOT computer"
- **Check**: SSH server is running
- **Check**: Firewall settings (port 22)
- **Check**: IP addresses and credentials
- **Command**: `ssh user@192.168.1.100`

#### "NDI sources not appearing"
- **Check**: NDI Tools installed on both computers
- **Check**: OBSBOT NDI output enabled
- **Check**: Network discovery (same subnet)
- **Command**: Restart NDI Tools on both machines

#### "4K settings not applying"
- **Check**: OBS WebSocket connection
- **Check**: OBS Studio version (supports 4K)
- **Check**: Encoder capability
- **Command**: Manual OBS Settings → Video

#### "High latency between cameras"
- **Check**: Gigabit switch connection
- **Check**: Network cable quality
- **Check**: QoS settings
- **Command**: `iperf3 between machines`

### Network Optimization

1. **Enable QoS** on network switch
2. **Use dedicated VLAN** for streaming
3. **Disable Wi-Fi** for streaming computers
4. **Configure jumbo frames** if supported

## 📊 Performance Monitoring

### Key Metrics
- **Network bandwidth**: > 800 Mbps for 4K NDI
- **Latency**: < 10ms between computers
- **Dropped frames**: < 1%
- **CPU usage**: < 80% on streaming computer

### Monitoring Commands
```bash
# Network bandwidth
iperf3 -c 192.168.1.100

# Latency
ping -c 10 192.168.1.100

# Network utilization
nethogs
```

## 🔒 Security Considerations

### Network Security
1. **Use dedicated VLAN** for streaming equipment
2. **Disable internet access** for streaming computers
3. **Use strong SSH passwords**
4. **Regularly update** all software

### Access Control
1. **Limit SSH access** to streaming computer only
2. **Use key-based authentication** instead of passwords
3. **Monitor network** for unauthorized connections
4. **Backup configurations** regularly

## 📱 Emergency Procedures

### OBSBOT Computer Failure
1. **Switch to backup camera** (if available)
2. **Use direct capture** method
3. **Notify viewers** of technical difficulties

### Network Failure
1. **Switch to mobile hotspot** (reduced quality)
2. **Use local recording** only
3. **Resume streaming** when network restored

### OBS Studio Computer Failure
1. **Restart OBS** with 4K profile
2. **Load backup scene collection**
3. **Test all camera sources**

## 🎯 Best Practices

### Before Service
1. **Test all connections** 30 minutes before
2. **Verify camera feeds** in OBS Studio
3. **Check audio levels** and routing
4. **Confirm 4K settings** applied

### During Service
1. **Monitor network bandwidth**
2. **Watch for dropped frames**
3. **Keep backup recording** running
4. **Document any issues**

### After Service
1. **Save recordings** to multiple locations
2. **Review performance metrics**
3. **Update configurations** if needed
4. **Prepare for next service**

## 📞 Support Contacts

- **Technical Support**: tech@church.org
- **Network Admin**: network@church.org
- **Streaming Team**: streaming@church.org

---

*This setup provides professional-grade 4K church streaming with redundant systems and comprehensive monitoring.*
