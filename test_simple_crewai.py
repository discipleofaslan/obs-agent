#!/usr/bin/env python3
"""
Simple CrewAI Test - Test basic functionality without complex decorators
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, os.path.dirname(__file__))

def test_basic_crewai():
    """Test basic CrewAI functionality"""
    try:
        print("Testing basic CrewAI functionality...")
        
        from crewai import Agent, Crew, Process, Task
        
        # Create a simple test agent
        test_agent = Agent(
            role="Test Agent",
            goal="Test basic CrewAI functionality",
            backstory="I am a test agent for verifying CrewAI works correctly.",
            verbose=True,
        )
        
        # Create a simple task
        test_task = Task(
            description="Test task to verify CrewAI functionality",
            expected_output="Simple test result",
            agent=test_agent,
        )
        
        # Create a simple crew
        test_crew = Crew(
            agents=[test_agent],
            tasks=[test_task],
            process=Process.sequential,
            verbose=True,
        )
        
        print("SUCCESS: Basic CrewAI components created successfully")
        print(f"- Agent: {test_agent.role}")
        print(f"- Task: {test_task.description}")
        print(f"- Crew: {len(test_crew.agents)} agents, {len(test_crew.tasks)} tasks")
        
        return True
        
    except Exception as e:
        print(f"ERROR: Basic CrewAI test failed: {e}")
        return False

def main():
    """Run simple CrewAI test"""
    print("=== Simple CrewAI Test ===\n")
    
    success = test_basic_crewai()
    
    print(f"\n=== Test Result ===")
    print(f"Overall: {'PASS' if success else 'FAIL'}")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
