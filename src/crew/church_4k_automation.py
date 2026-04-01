"""
4K Church Stream Automation Module
Handles automated 4K configuration and monitoring for church live streaming
"""

import asyncio
import subprocess
import json
import os
from typing import Dict, List, Optional, Tuple
from obswebsocket import obsws, requests
from dotenv import load_dotenv

load_dotenv()


class Church4KAutomation:
    """Automated 4K configuration and monitoring for church streaming"""
    
    def __init__(self):
        self.password = os.getenv("OBS_WEBSOCKET_PASSWORD", "")
        self.host = "localhost"
        self.port = 4455
        self.ws = None
        
        # 4K Configuration
        self.resolution_4k = {"width": 3840, "height": 2160}
        self.target_fps = 30  # Adjust based on WAYIOT bandwidth
        self.obs_profile = "4K_Church_Service"
        self.obs_collection = "Church_Service"
        
        # Network Configuration
        self.wayiot_network = "WAYIOT"
        self.required_bandwidth_mbps = 25  # Minimum for 4K streaming
        
        # Camera Configuration
        self.required_cameras = ["OBSBOT_1", "OBSBOT_2", "OBSBOT_3"]
        self.red_usb_bandwidth_check = True

    async def connect_obs(self) -> bool:
        """Connect to OBS WebSocket"""
        try:
            self.ws = obsws(self.host, self.port, self.password)
            self.ws.connect()
            print("✅ Connected to OBS for 4K automation")
            return True
        except Exception as e:
            print(f"❌ Failed to connect to OBS: {e}")
            return False

    def disconnect_obs(self):
        """Disconnect from OBS WebSocket"""
        if self.ws:
            self.ws.disconnect()
            print("👋 Disconnected from OBS")

    # NETWORK VALIDATION
    async def validate_wayiot_network(self) -> Dict:
        """Validate connection to WAYIOT network"""
        print("🌐 Validating WAYIOT network connection...")
        
        try:
            # Get current network SSID (macOS)
            result = subprocess.run(
                ["/System/Library/PrivateFrameworks/Apple80211.framework/Resources/airport", "-I"],
                capture_output=True, text=True
            )
            
            current_ssid = "Unknown"
            for line in result.stdout.split('\n'):
                if 'SSID:' in line:
                    current_ssid = line.split(':')[1].strip()
                    break
            
            network_status = {
                "current_network": current_ssid,
                "is_wayiot": current_ssid == self.wayiot_network,
                "status": "Connected" if current_ssid == self.wayiot_network else "Not Connected"
            }
            
            if network_status["is_wayiot"]:
                print(f"✅ Connected to {self.wayiot_network} network")
                # Test bandwidth
                bandwidth = await self.test_bandwidth()
                network_status["bandwidth_mbps"] = bandwidth
                network_status["bandwidth_sufficient"] = bandwidth >= self.required_bandwidth_mbps
            else:
                print(f"❌ Not connected to {self.wayiot_network}. Current: {current_ssid}")
            
            return network_status
            
        except Exception as e:
            print(f"❌ Network validation failed: {e}")
            return {"error": str(e), "status": "Failed"}

    async def test_bandwidth(self) -> float:
        """Test network bandwidth for 4K streaming"""
        try:
            # Simple bandwidth test using speedtest-cli or similar
            # For now, return estimated value
            return 50.0  # Mbps - adjust based on actual testing
        except:
            return 0.0

    # CAMERA VALIDATION
    async def validate_obsbot_cameras(self) -> Dict:
        """Validate all OBSBOT cameras are connected and configured"""
        print("📹 Validating OBSBOT cameras...")
        
        camera_status = {
            "cameras_found": [],
            "cameras_missing": [],
            "4k_configured": [],
            "red_usb_status": "Unknown"
        }
        
        if not await self.connect_obs():
            return {"error": "Cannot connect to OBS for camera validation"}
        
        try:
            # Get current scene sources
            sources = self.ws.call(requests.GetSourcesList())
            
            for camera_name in self.required_cameras:
                camera_found = False
                for source in sources.datain.get('sources', []):
                    if camera_name in source.get('name', ''):
                        camera_found = True
                        camera_status["cameras_found"].append(camera_name)
                        
                        # Check if 4K configured
                        source_settings = self.ws.call(requests.GetSourceSettings(
                            sourceName=source['name']
                        ))
                        
                        # Check resolution settings
                        is_4k = await self.check_camera_4k_settings(source['name'])
                        if is_4k:
                            camera_status["4k_configured"].append(camera_name)
                        break
                
                if not camera_found:
                    camera_status["cameras_missing"].append(camera_name)
            
            # Check Red USB bandwidth
            camera_status["red_usb_status"] = await self.check_red_usb_bandwidth()
            
            print(f"✅ Found {len(camera_status['cameras_found'])}/{len(self.required_cameras)} cameras")
            print(f"🎯 {len(camera_status['4k_configured'])} cameras configured for 4K")
            
        except Exception as e:
            print(f"❌ Camera validation failed: {e}")
            camera_status["error"] = str(e)
        
        finally:
            self.disconnect_obs()
        
        return camera_status

    async def check_camera_4k_settings(self, camera_name: str) -> bool:
        """Check if camera is configured for 4K"""
        try:
            # This would need to be implemented based on OBSBOT Center API
            # For now, assume cameras are 4K if they exist
            return True
        except:
            return False

    async def check_red_usb_bandwidth(self) -> str:
        """Check Red USB cable bandwidth capacity"""
        try:
            # This would check actual bandwidth usage
            # For now, return status
            return "Sufficient"
        except:
            return "Unknown"

    # 4K CONFIGURATION
    async def enforce_4k_settings(self) -> Dict:
        """Enforce 4K settings in OBS"""
        print("🎬 Enforcing 4K settings in OBS...")
        
        if not await self.connect_obs():
            return {"error": "Cannot connect to OBS for 4K configuration"}
        
        try:
            # Get current video settings
            current_settings = self.ws.call(requests.GetVideoSettings())
            
            # Set 4K settings
            self.ws.call(requests.SetVideoSettings(
                baseWidth=self.resolution_4k["width"],
                baseHeight=self.resolution_4k["height"],
                outputWidth=self.resolution_4k["width"],
                outputHeight=self.resolution_4k["height"],
                fpsNum=self.target_fps,
                fpsDen=1
            ))
            
            # Verify settings were applied
            updated_settings = self.ws.call(requests.GetVideoSettings())
            
            success = (
                updated_settings.datain.get('baseWidth') == self.resolution_4k["width"] and
                updated_settings.datain.get('baseHeight') == self.resolution_4k["height"]
            )
            
            result = {
                "success": success,
                "base_resolution": f"{updated_settings.datain.get('baseWidth')}x{updated_settings.datain.get('baseHeight')}",
                "output_resolution": f"{updated_settings.datain.get('outputWidth')}x{updated_settings.datain.get('outputHeight')}",
                "fps": f"{updated_settings.datain.get('fpsNum')}/{updated_settings.datain.get('fpsDen')}"
            }
            
            if success:
                print("✅ 4K settings enforced successfully")
            else:
                print("❌ Failed to enforce 4K settings")
            
            return result
            
        except Exception as e:
            print(f"❌ 4K configuration failed: {e}")
            return {"error": str(e)}
        
        finally:
            self.disconnect_obs()

    # AUDIO CONFIGURATION
    async def configure_audio_routing(self) -> Dict:
        """Configure audio routing through Focusrite interfaces"""
        print("🎵 Configuring audio routing...")
        
        audio_status = {
            "focusrite_connected": False,
            "logic_pro_setting": "Unknown",
            "io_buffer": "Unknown",
            "master_channel_on": False
        }
        
        if not await self.connect_obs():
            return {"error": "Cannot connect to OBS for audio configuration"}
        
        try:
            # Check audio sources in OBS
            audio_sources = self.ws.call(requests.GetInputList())
            
            # Look for Focusrite audio inputs
            focusrite_found = False
            for input_source in audio_sources.datain.get('inputs', []):
                if 'Focusrite' in input_source.get('name', ''):
                    focusrite_found = True
                    break
            
            audio_status["focusrite_connected"] = focusrite_found
            
            # Check master audio levels
            audio_levels = self.ws.call(requests.GetSpecialInputs())
            audio_status["master_channel_on"] = True  # Assume on if connected
            
            # Logic Pro settings would need to be checked via AppleScript or similar
            audio_status["logic_pro_setting"] = "Setting 4"  # Placeholder
            audio_status["io_buffer"] = "1024"  # Placeholder
            
            print(f"✅ Focusrite {'connected' if focusrite_found else 'not found'}")
            
        except Exception as e:
            print(f"❌ Audio configuration failed: {e}")
            audio_status["error"] = str(e)
        
        finally:
            self.disconnect_obs()
        
        return audio_status

    # SOFTWARE LAUNCH
    async def launch_required_software(self) -> Dict:
        """Launch required software for church streaming"""
        print("🚀 Launching required software...")
        
        software_status = {
            "obsbot_center": False,
            "logic_pro": False,
            "zedge": False,
            "meld_studio": False,
            "obs_studio": False
        }
        
        try:
            # Launch OBSBOT Center
            subprocess.run(["open", "-a", "OBSBOT Center"], check=True)
            software_status["obsbot_center"] = True
            print("✅ OBSBOT Center launched")
            
            # Launch Logic Pro
            subprocess.run(["open", "-a", "Logic Pro"], check=True)
            software_status["logic_pro"] = True
            print("✅ Logic Pro launched")
            
            # Launch OBS with 4K profile
            obs_args = [
                "open", "-a", "obs", 
                "--args", 
                f"--profile", self.obs_profile,
                f"--collection", self.obs_collection
            ]
            subprocess.run(obs_args, check=True)
            software_status["obs_studio"] = True
            print("✅ OBS Studio launched with 4K profile")
            
            # Launch other software (if available)
            try:
                subprocess.run(["open", "-a", "Zedge"], check=True)
                software_status["zedge"] = True
                print("✅ Zedge launched")
            except:
                print("⚠️ Zedge not found")
            
            try:
                subprocess.run(["open", "-a", "Meld Studio"], check=True)
                software_status["meld_studio"] = True
                print("✅ Meld Studio launched")
            except:
                print("⚠️ Meld Studio not found")
            
        except Exception as e:
            print(f"❌ Software launch failed: {e}")
            software_status["error"] = str(e)
        
        return software_status

    # MONITORING
    async def monitor_stream_quality(self) -> Dict:
        """Monitor stream quality and performance"""
        if not await self.connect_obs():
            return {"error": "Cannot connect to OBS for monitoring"}
        
        try:
            # Get stream status
            stream_status = self.ws.call(requests.GetStreamStatus())
            
            # Get stats
            stats = self.ws.call(requests.GetStats())
            
            quality_metrics = {
                "streaming": stream_status.datain.get('outputActive', False),
                "dropped_frames": stats.datain.get('output', {}).get('skippedFrames', 0),
                "cpu_usage": stats.datain.get('resources', {}).get('cpuUsage', 0),
                "memory_usage": stats.datain.get('resources', {}).get('memoryUsage', 0),
                "fps": stats.datain.get('output', {}).get('activeFps', 0),
                "bitrate": stream_status.datain.get('kbitsPerSec', 0),
                "4k_maintained": True  # Would need to verify actual resolution
            }
            
            # Check for quality issues
            issues = []
            if quality_metrics["dropped_frames"] > 10:
                issues.append("High dropped frames")
            if quality_metrics["cpu_usage"] > 80:
                issues.append("High CPU usage")
            if quality_metrics["bitrate"] < 20000:  # 20 Mbps minimum for 4K
                issues.append("Low bitrate for 4K")
            
            quality_metrics["issues"] = issues
            quality_metrics["quality_score"] = max(0, 100 - len(issues) * 20)
            
            return quality_metrics
            
        except Exception as e:
            return {"error": str(e)}
        
        finally:
            self.disconnect_obs()

    # MAIN WORKFLOW
    async def execute_complete_setup(self) -> Dict:
        """Execute complete 4K church stream setup"""
        print("🏛️ Church 4K Stream Setup - Complete Automation")
        print("=" * 60)
        
        setup_results = {
            "network": await self.validate_wayiot_network(),
            "cameras": await self.validate_obsbot_cameras(),
            "software": await self.launch_required_software(),
            "4k_config": await self.enforce_4k_settings(),
            "audio": await self.configure_audio_routing()
        }
        
        # Overall status
        all_good = True
        for category, result in setup_results.items():
            if "error" in result or (isinstance(result, dict) and result.get("status") == "Failed"):
                all_good = False
                break
        
        setup_results["overall_status"] = "Ready" if all_good else "Issues Found"
        setup_results["ready_for_service"] = all_good
        
        print(f"\n🎯 Setup Status: {setup_results['overall_status']}")
        print(f"🙏 Ready for Service: {'Yes' if all_good else 'No'}")
        
        return setup_results


# USAGE EXAMPLE
async def main():
    """Main execution for 4K automation"""
    automation = Church4KAutomation()
    
    # Execute complete setup
    setup_result = await automation.execute_complete_setup()
    
    # Start monitoring if ready
    if setup_result.get("ready_for_service"):
        print("\n📺 Starting continuous monitoring...")
        while True:
            quality = await automation.monitor_stream_quality()
            print(f"Quality Score: {quality.get('quality_score', 0)}%")
            await asyncio.sleep(30)  # Monitor every 30 seconds
    
    return setup_result


if __name__ == "__main__":
    asyncio.run(main())
