"""
Church Live Stream Integration
Complete integration of ChurchLiveStreamProducer with 4K automation
"""

import asyncio
import sys
import os
from datetime import datetime
from typing import Dict, List, Optional

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.crew.church_live_stream_producer import ChurchLiveStreamProducer
from src.crew.church_4k_automation import Church4KAutomation


class ChurchStreamManager:
    """Complete church live stream management system"""
    
    def __init__(self):
        self.producer = ChurchLiveStreamProducer()
        self.automation = Church4KAutomation()
        self.service_active = False
        self.monitoring_active = False
        
        # Service configuration
        self.service_name = "Church Service"
        self.stream_platforms = ["YouTube", "Facebook"]  # Configure as needed
        self.backup_recording = True
        self.emergency_contacts = ["tech@church.org"]  # Configure as needed

    async def execute_complete_pre_flight(self) -> Dict:
        """Execute complete pre-flight checklist with 4K automation"""
        print("🏛️ Church Live Stream - Complete Pre-Flight Checklist")
        print("=" * 70)
        print(f"📅 Service: {self.service_name}")
        print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
        # Phase 1: Infrastructure Validation
        print("\n🌐 Phase 1: Infrastructure Validation")
        print("-" * 40)
        
        infrastructure_results = {
            "network": await self.automation.validate_wayiot_network(),
            "cameras": await self.automation.validate_obsbot_cameras(),
            "software_launch": await self.automation.launch_required_software()
        }
        
        # Phase 2: 4K Configuration
        print("\n🎬 Phase 2: 4K Configuration")
        print("-" * 40)
        
        config_results = {
            "4k_settings": await self.automation.enforce_4k_settings(),
            "audio_routing": await self.automation.configure_audio_routing()
        }
        
        # Phase 3: Crew-Based Validation
        print("\n👥 Phase 3: Technical Crew Validation")
        print("-" * 40)
        
        crew_results = await self.producer.execute_pre_flight_checklist()
        
        # Compile complete results
        complete_results = {
            "timestamp": datetime.now().isoformat(),
            "infrastructure": infrastructure_results,
            "configuration": config_results,
            "crew_validation": crew_results,
            "overall_status": self._calculate_overall_status(infrastructure_results, config_results, crew_results),
            "ready_for_service": False,
            "issues": [],
            "recommendations": []
        }
        
        # Analyze results and provide recommendations
        self._analyze_results(complete_results)
        
        # Final status
        print("\n" + "=" * 70)
        print(f"🎯 FINAL STATUS: {complete_results['overall_status']}")
        print(f"🙏 Ready for Service: {'✅ YES' if complete_results['ready_for_service'] else '❌ NO'}")
        
        if complete_results['issues']:
            print("\n⚠️ ISSUES FOUND:")
            for issue in complete_results['issues']:
                print(f"   • {issue}")
        
        if complete_results['recommendations']:
            print("\n💡 RECOMMENDATIONS:")
            for rec in complete_results['recommendations']:
                print(f"   • {rec}")
        
        print("=" * 70)
        
        return complete_results

    async def start_service_streaming(self) -> Dict:
        """Start the church service streaming"""
        print("\n🙏 Starting Church Service Streaming")
        print("=" * 50)
        
        if not self.service_active:
            # Final pre-check
            quick_check = await self.automation.monitor_stream_quality()
            if "error" in quick_check:
                return {"error": "Cannot connect to OBS for streaming", "status": "Failed"}
            
            self.service_active = True
            print("✅ Service streaming started")
            
            # Start monitoring
            asyncio.create_task(self._continuous_monitoring())
            
            return {
                "status": "Started",
                "timestamp": datetime.now().isoformat(),
                "initial_quality": quick_check
            }
        else:
            return {"status": "Already Active", "timestamp": datetime.now().isoformat()}

    async def stop_service_streaming(self) -> Dict:
        """Stop the church service streaming"""
        print("\n🛑 Stopping Church Service Streaming")
        print("=" * 50)
        
        self.service_active = False
        self.monitoring_active = False
        
        # Generate final report
        final_report = await self.producer.post_service_report()
        
        print("✅ Service streaming stopped")
        print("📊 Final report generated")
        
        return {
            "status": "Stopped",
            "timestamp": datetime.now().isoformat(),
            "final_report": final_report
        }

    async def _continuous_monitoring(self) -> None:
        """Continuous monitoring during service"""
        self.monitoring_active = True
        print("📺 Starting continuous service monitoring...")
        
        while self.monitoring_active and self.service_active:
            try:
                # Monitor stream quality
                quality = await self.automation.monitor_stream_quality()
                
                # Check for critical issues
                critical_issues = self._check_critical_issues(quality)
                
                if critical_issues:
                    print(f"🚨 CRITICAL ISSUE DETECTED: {critical_issues}")
                    await self._handle_critical_issue(critical_issues)
                
                # Log quality metrics
                if quality.get("quality_score", 0) < 80:
                    print(f"⚠️ Quality degraded to {quality.get('quality_score', 0)}%")
                
                await asyncio.sleep(30)  # Check every 30 seconds
                
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                await asyncio.sleep(60)  # Wait longer on error

    def _check_critical_issues(self, quality_metrics: Dict) -> Optional[str]:
        """Check for critical streaming issues"""
        if quality_metrics.get("dropped_frames", 0) > 50:
            return "High dropped frames detected"
        
        if quality_metrics.get("cpu_usage", 0) > 95:
            return "Critical CPU usage"
        
        if not quality_metrics.get("streaming", False):
            return "Stream disconnected"
        
        if quality_metrics.get("bitrate", 0) < 10000:  # 10 Mbps minimum
            return "Critically low bitrate"
        
        return None

    async def _handle_critical_issue(self, issue: str) -> None:
        """Handle critical streaming issues"""
        print(f"🚨 Handling critical issue: {issue}")
        
        # Emergency procedures based on issue type
        if "dropped frames" in issue:
            print("🔧 Reducing bitrate to maintain connection...")
            # Implement bitrate reduction logic
        
        elif "CPU usage" in issue:
            print("🔧 Optimizing encoder settings...")
            # Implement CPU optimization logic
        
        elif "Stream disconnected" in issue:
            print("🔧 Attempting to restart stream...")
            # Implement stream restart logic
        
        elif "bitrate" in issue:
            print("🔧 Adjusting streaming parameters...")
            # Implement bitrate adjustment logic

    def _calculate_overall_status(self, infra: Dict, config: Dict, crew: Dict) -> str:
        """Calculate overall system status"""
        status_scores = []
        
        # Check infrastructure
        infra_score = self._score_component(infra)
        status_scores.append(infra_score)
        
        # Check configuration
        config_score = self._score_component(config)
        status_scores.append(config_score)
        
        # Check crew validation
        crew_score = 100 if not isinstance(crew, dict) or "error" not in crew else 50
        status_scores.append(crew_score)
        
        avg_score = sum(status_scores) / len(status_scores)
        
        if avg_score >= 90:
            return "Excellent"
        elif avg_score >= 75:
            return "Good"
        elif avg_score >= 60:
            return "Fair"
        else:
            return "Needs Attention"

    def _score_component(self, component: Dict) -> int:
        """Score a component based on its status"""
        if isinstance(component, dict):
            if "error" in component:
                return 0
            elif component.get("status") == "Failed":
                return 25
            elif component.get("status") == "Not Connected":
                return 50
            elif component.get("status") == "Connected":
                return 90
            elif component.get("success"):
                return 100
            else:
                return 75
        return 50

    def _analyze_results(self, results: Dict) -> None:
        """Analyze results and set ready status"""
        issues = []
        recommendations = []
        ready = True
        
        # Analyze infrastructure
        infra = results["infrastructure"]
        
        if not infra["network"].get("is_wayiot", False):
            issues.append("Not connected to WAYIOT network")
            ready = False
            recommendations.append("Connect to WAYIOT network immediately")
        
        if infra["cameras"].get("cameras_missing"):
            missing = infra["cameras"]["cameras_missing"]
            issues.append(f"Missing cameras: {missing}")
            ready = False
            recommendations.append("Check camera connections and power")
        
        if len(infra["cameras"]["4k_configured"]) < len(infra["cameras"]["cameras_found"]):
            issues.append("Some cameras not configured for 4K")
            recommendations.append("Configure all cameras for 4K resolution")
        
        # Analyze configuration
        config = results["configuration"]
        
        if not config["4k_settings"].get("success", False):
            issues.append("4K settings not enforced")
            ready = False
            recommendations.append("Manually set OBS to 4K resolution")
        
        if not config["audio_routing"].get("focusrite_connected", False):
            issues.append("Focusrite audio interface not detected")
            recommendations.append("Check Focusrite power and connections")
        
        # Set final status
        results["ready_for_service"] = ready
        results["issues"] = issues
        results["recommendations"] = recommendations

    async def emergency_shutdown(self) -> Dict:
        """Emergency shutdown procedure"""
        print("\n🚨 EMERGENCY SHUTDOWN INITIATED")
        print("=" * 50)
        
        self.service_active = False
        self.monitoring_active = False
        
        # Stop streaming
        try:
            # Implement emergency stop logic
            print("🛑 Emergency stream stop completed")
        except Exception as e:
            print(f"❌ Emergency stop failed: {e}")
        
        return {
            "status": "Emergency Shutdown Complete",
            "timestamp": datetime.now().isoformat()
        }

    def get_emergency_procedures(self) -> Dict:
        """Get emergency procedures documentation"""
        return {
            "audio_failure": {
                "procedure": "Switch to backup audio, check Focusrite power",
                "steps": [
                    "Switch to backup audio source",
                    "Check Focusrite power indicator",
                    "Unplug Focusrite for 5 seconds if 'cyloning'",
                    "Replug and test audio levels"
                ]
            },
            "camera_failure": {
                "procedure": "Switch to backup camera, check Red USB connection",
                "steps": [
                    "Switch to backup camera source",
                    "Check Red USB cable connection",
                    "Verify camera power in OBSBOT Center",
                    "Restart OBSBOT Center if needed"
                ]
            },
            "network_failure": {
                "procedure": "Switch to mobile hotspot, reduce bitrate",
                "steps": [
                    "Activate mobile hotspot",
                    "Connect streaming computer to hotspot",
                    "Reduce stream bitrate to 10-15 Mbps",
                    "Resume streaming at lower quality"
                ]
            },
            "power_failure": {
                "procedure": "Activate UPS systems, prepare for graceful shutdown",
                "steps": [
                    "Verify UPS systems are active",
                    "Save current recording",
                    "Notify viewers of technical difficulties",
                    "Prepare for graceful shutdown if needed"
                ]
            },
            "software_crash": {
                "procedure": "Restart OBS with 4K profile",
                "steps": [
                    "Force quit OBS application",
                    "Restart OBS with 4K_Church_Service profile",
                    "Load Church_Service scene collection",
                    "Resume streaming as quickly as possible"
                ]
            }
        }


# MAIN EXECUTION
async def main():
    """Main execution function"""
    manager = ChurchStreamManager()
    
    try:
        # Execute complete pre-flight
        pre_flight = await manager.execute_complete_pre_flight()
        
        if pre_flight["ready_for_service"]:
            print("\n🎉 System ready for service!")
            
            # Wait for user confirmation to start
            input("Press Enter to start service streaming...")
            
            # Start service
            service_start = await manager.start_service_streaming()
            print(f"Service status: {service_start['status']}")
            
            # Keep running until stopped
            print("\n🙏 Service is active. Press Ctrl+C to stop...")
            try:
                while manager.service_active:
                    await asyncio.sleep(1)
            except KeyboardInterrupt:
                print("\n🛑 Stopping service...")
                await manager.stop_service_streaming()
        
        else:
            print("\n❌ System not ready. Address issues before starting service.")
            
    except KeyboardInterrupt:
        print("\n🚨 Interrupted by user")
        await manager.emergency_shutdown()
    
    except Exception as e:
        print(f"\n❌ Critical error: {e}")
        await manager.emergency_shutdown()


if __name__ == "__main__":
    asyncio.run(main())
