"""
Church Live Stream Producer Agent
Handles complete church service live streaming workflow with camera verification and 4K automation
"""

import asyncio
import subprocess
import time
from typing import Dict, List, Optional
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
from obs_crew_tools import (
    OBSAudioTool,
    OBSFilterTool,
    OBSRecordingTool,
    OBSSceneTool,
    OBSSnapshotTool,
    OBSStatsTool,
    OBSStreamingTool,
)

load_dotenv()


class ChurchLiveStreamProducer(CrewBase):
    """Church Live Stream Producer - Complete service streaming automation"""

    def __init__(self):
        super().__init__()
        self.wayiot_network = "WAYIOT"
        self.required_cameras = ["OBSBOT_1", "OBSBOT_2", "OBSBOT_3"]  # Adjust based on actual camera names
        self.resolution_4k = {"width": 3840, "height": 2160}
        self.obs_profile = "4K_Church_Service"
        self.obs_collection = "Church_Service"
        
        # Initialize all tools
        self.audio_tool = OBSAudioTool()
        self.filter_tool = OBSFilterTool()
        self.recording_tool = OBSRecordingTool()
        self.scene_tool = OBSSceneTool()
        self.snapshot_tool = OBSSnapshotTool()
        self.stats_tool = OBSStatsTool()
        self.streaming_tool = OBSStreamingTool()

    # AGENTS
    @agent
    def network_validator(self) -> Agent:
        return Agent(
            role="Network Infrastructure Validator",
            goal="Verify all network connections and hardware are properly configured",
            backstory="""You are a technical specialist responsible for ensuring the church's
            streaming infrastructure is properly connected. You validate network connectivity,
            camera links, and hardware status before any service begins.""",
            tools=[self.stats_tool],
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def camera_technician(self) -> Agent:
        return Agent(
            role="Camera Systems Technician",
            goal="Manage and verify all OBSBOT cameras are connected and configured for 4K streaming",
            backstory="""You are an expert camera technician who specializes in OBSBOT systems.
            You ensure all cameras are properly linked, powered, and configured for optimal 4K
            streaming quality. You understand the importance of the Red USB cable as the primary
            cam stream line.""",
            tools=[self.scene_tool, self.stats_tool, self.snapshot_tool],
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def audio_engineer(self) -> Agent:
        return Agent(
            role="Audio Systems Engineer",
            goal="Configure and monitor audio routing through Focusrite interfaces and Logic Pro",
            backstory="""You are a professional audio engineer who manages complex church audio
            setups. You ensure proper audio routing through Focusrite interfaces, manage Logic Pro
            settings, and monitor audio levels throughout the service. You know how to handle
            Focusrite interfaces when they 'cylon' (glitch/overheat).""",
            tools=[self.audio_tool, self.stats_tool],
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def video_director(self) -> Agent:
        return Agent(
            role="Video Director & Technical Director",
            goal="Manage 4K video configuration, scene switching, and stream quality monitoring",
            backstory="""You are an experienced video director who specializes in live streaming
            church services. You ensure proper 4K configuration, manage scene transitions,
            monitor stream quality, and handle any technical issues that arise during the service.""",
            tools=[self.scene_tool, self.streaming_tool, self.filter_tool, self.stats_tool],
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def stream_producer(self) -> Agent:
        return Agent(
            role="Live Stream Producer",
            goal="Oversee entire church service streaming operation and make executive decisions",
            backstory="""You are the executive producer responsible for the entire church service
            live stream. You coordinate all technical aspects, make critical decisions during
            the service, and ensure a professional broadcast quality experience for online viewers.""",
            tools=[self.streaming_tool, self.recording_tool, self.stats_tool],
            verbose=True,
            allow_delegation=True,
        )

    # TASKS
    @task
    def network_validation_checklist(self) -> Task:
        return Task(
            description="""Execute complete network and hardware validation checklist:
            
            1. Network Verification:
            - Verify Mac is connected to WAYIOT network
            - Check all OBSBOT cameras are accessible on network
            - Test network stability for 4K streaming
            
            2. Hardware Verification:
            - Verify Focusrite interfaces are powered and stable
            - Check for 'cylon' (glitch/overheat) indicators
            - Ensure Red USB cables are properly connected
            - Validate all camera physical connections
            
            3. Software Launch:
            - Launch OBSBOT Center for camera management
            - Prepare Logic Pro with Setting 4 configuration
            - Set IO buffer to 1024 for dense channel processing
            - Launch Zedge (video mixing) and Meld Studio
            
            Provide detailed status report for each item and flag any issues that need attention.""",
            agent=self.network_validator,
            expected_output="Comprehensive network and hardware validation report with pass/fail status for each checklist item",
        )

    @task
    def camera_systems_setup(self) -> Task:
        return Task(
            description="""Configure and verify all OBSBOT camera systems for 4K streaming:
            
            1. Camera Configuration:
            - Connect to each OBSBOT camera via OBSBOT Center
            - Set each camera output to 3840x2160 (4K) resolution
            - Verify PTZ controls are functional
            - Test camera feeds for quality and stability
            
            2. Camera Integration:
            - Add each camera as source in OBS/Meld Studio
            - Verify proper camera naming and organization
            - Test camera switching and transitions
            - Check for any latency or sync issues
            
            3. Red USB Line Verification:
            - Confirm Red USB cable is primary cam stream line
            - Test bandwidth capacity for 4K streams
            - Monitor for any packet loss or degradation
            
            Provide camera readiness report with specific settings and configurations.""",
            agent=self.camera_technician,
            expected_output="Complete camera systems setup report with 4K configuration details and operational status",
        )

    @task
    def audio_systems_configuration(self) -> Task:
        return Task(
            description="""Configure and test all audio systems for church service:
            
            1. Audio Interface Setup:
            - Verify Focusrite interfaces are powered and recognized
            - Check for any 'cylon' behavior and reset if necessary
            - Test all audio inputs and outputs
            - Verify proper driver installation
            
            2. Logic Pro Configuration:
            - Open Logic Pro and ensure Setting 4 is active
            - Set IO buffer to 1024 in Settings > Devices
            - Verify audio routing and channel assignments
            - Test audio processing and effects
            
            3. Audio Quality Testing:
            - Monitor audio levels across all channels
            - Test for any distortion or clipping
            - Verify audio sync with video sources
            - Check Master Channel Level Meter is ON
            
            Provide audio systems readiness report with levels and routing details.""",
            agent=self.audio_engineer,
            expected_output="Audio systems configuration report with channel levels, routing, and quality metrics",
        )

    @task
    def video_4k_configuration(self) -> Task:
        return Task(
            description="""Configure complete 4K video pipeline and monitoring:
            
            1. OBS Studio 4K Setup:
            - Navigate to Settings > Video in OBS/Meld Studio
            - Set Base (Canvas) Resolution to 3840x2160
            - Set Output (Scaled) Resolution to 3840x2160
            - Manually edit basic.ini if 4K not available in dropdown
            - Verify encoder settings for 4K streaming
            
            2. Scene Configuration:
            - Create church service scenes (Wide, Medium, Close-up, etc.)
            - Configure proper scene transitions
            - Set up picture-in-picture layouts
            - Test lower thirds and overlays
            
            3. Quality Monitoring:
            - Monitor CPU usage for 4K encoding
            - Check for dropped frames
            - Verify bitrate stability on WAYIOT network
            - Set up alerts for quality degradation
            
            Provide 4K configuration report with encoder settings and quality metrics.""",
            agent=self.video_director,
            expected_output="Complete 4K video configuration report with encoder settings and quality monitoring setup",
        )

    @task
    def pre_flight_service_checklist(self) -> Task:
        return Task(
            description="""Execute final pre-flight checklist before service:
            
            1. Final Systems Check:
            - Verify all cameras are operational and positioned
            - Confirm audio levels are properly set
            - Check lighting levels (avoid guitar 'unnatural/comical' appearance)
            - Verify all software is running and stable
            
            2. Stream Preparation:
            - Configure stream settings for platform (YouTube, Facebook, etc.)
            - Test stream connection and bitrate
            - Set up stream recording for archive
            - Verify captions and accessibility features
            
            3. Backup Systems:
            - Test backup recording systems
            - Verify emergency procedures
            - Check power backup systems
            - Confirm communication systems
            
            Provide final pre-flight report with green light for service start.""",
            agent=self.stream_producer,
            expected_output="Final pre-flight checklist report with service readiness confirmation",
        )

    @task
    def live_service_monitoring(self) -> Task:
        return Task(
            description="""Monitor and manage live stream during church service:
            
            1. Real-time Monitoring:
            - Monitor stream quality and stability
            - Track audio levels and video quality
            - Watch for dropped frames or bitrate issues
            - Monitor WAYIOT network stability
            
            2. Dynamic Management:
            - Handle camera switching and transitions
            - Adjust audio levels as needed
            - Manage scene changes for service flow
            - Respond to any technical issues immediately
            
            3. Quality Assurance:
            - Maintain 4K quality throughout service
            - Monitor for any sync issues
            - Track viewer engagement and feedback
            - Log any issues and resolutions
            
            Provide continuous monitoring updates and maintain service quality.""",
            agent=self.stream_producer,
            expected_output="Continuous service monitoring with quality updates and issue resolution",
        )

    # CREW
    @crew
    def church_stream_crew(self) -> Crew:
        """Church Live Stream Production Crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            manager_agent=self.stream_producer,
            verbose=True,
            memory=True,
            cache=True,
        )

    # MAIN WORKFLOW METHODS
    async def execute_pre_flight_checklist(self) -> Dict:
        """Execute complete pre-flight checklist for church service"""
        print("🏛️ Church Live Stream Producer - Pre-Flight Checklist")
        print("=" * 60)
        
        crew = self.church_stream_crew()
        result = await crew.kickoff()
        
        return result

    async def monitor_service(self) -> Dict:
        """Monitor live church service stream"""
        print("🙏 Starting Church Service Stream Monitoring")
        print("=" * 60)
        
        # Execute live monitoring task
        monitoring_task = self.live_service_monitoring()
        crew = Crew(
            agents=[self.stream_producer],
            tasks=[monitoring_task],
            verbose=True,
        )
        
        result = await crew.kickoff()
        return result

    def emergency_procedures(self) -> Dict:
        """Handle emergency situations during service"""
        return {
            "audio_failure": "Switch to backup audio, check Focusrite power",
            "camera_failure": "Switch to backup camera source, check Red USB connection",
            "network_failure": "Switch to mobile hotspot, lower bitrate to maintain connection",
            "power_failure": "Activate UPS systems, prepare for graceful shutdown",
            "software_crash": "Restart OBS with 4K profile, restore scene collection"
        }

    async def post_service_report(self) -> Dict:
        """Generate post-service technical report"""
        print("📊 Generating Post-Service Report")
        print("=" * 60)
        
        # Collect statistics and generate report
        stats = {
            "service_duration": "TBD",
            "stream_quality": "TBD",
            "technical_issues": [],
            "viewer_metrics": "TBD",
            "audio_quality": "TBD",
            "camera_performance": "TBD"
        }
        
        return stats


# USAGE EXAMPLES
async def main():
    """Main execution function"""
    producer = ChurchLiveStreamProducer()
    
    # Execute pre-flight checklist
    pre_flight_result = await producer.execute_pre_flight_checklist()
    
    # Start service monitoring
    service_result = await producer.monitor_service()
    
    # Generate post-service report
    post_service_report = await producer.post_service_report()
    
    return {
        "pre_flight": pre_flight_result,
        "service": service_result,
        "post_service": post_service_report
    }


if __name__ == "__main__":
    asyncio.run(main())
