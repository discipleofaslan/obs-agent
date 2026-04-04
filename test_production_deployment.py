#!/usr/bin/env python3
"""
Production Deployment Test
Complete test suite for OBS Agent production deployment
"""

import sys
import os
import subprocess

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, os.path.dirname(__file__))

def test_python_environment():
    """Test Python environment and dependencies"""
    try:
        print("Testing Python environment...")
        
        # Check Python version
        import sys
        print(f"Python version: {sys.version}")
        
        # Check key dependencies
        dependencies = [
            'obswebsocket',
            'crewai', 
            'langchain_core',
            'pydantic',
            'dotenv',
            'asyncio'
        ]
        
        for dep in dependencies:
            try:
                __import__(dep)
                print(f"[OK] {dep}")
            except ImportError:
                print(f"[FAIL] {dep}")
                return False
        
        print("SUCCESS: Python environment is ready")
        return True
        
    except Exception as e:
        print(f"ERROR: Python environment test failed: {e}")
        return False

def test_obs_agent_core():
    """Test core OBS Agent functionality"""
    try:
        print("Testing OBS Agent core...")
        
        from src.obs_agent import OBSAgent
        from src.obs_agent.advanced_features import AdvancedOBSAgent
        
        # Test agent instantiation (without connecting)
        basic_agent = OBSAgent(password="test")
        advanced_agent = AdvancedOBSAgent(host="localhost", port=4455, password="test")
        
        print("SUCCESS: OBS Agent core components loaded")
        print(f"- Basic Agent: {type(basic_agent).__name__}")
        print(f"- Advanced Agent: {type(advanced_agent).__name__}")
        
        return True
        
    except Exception as e:
        print(f"ERROR: OBS Agent core test failed: {e}")
        return False

def test_configuration():
    """Test configuration loading"""
    try:
        print("Testing configuration...")
        
        from dotenv import load_dotenv
        import os
        
        # Load environment
        load_dotenv()
        
        # Check key config values
        config_keys = [
            'OBS_WEBSOCKET_PASSWORD',
            'OBS_WEBSOCKET_HOST', 
            'OBS_WEBSOCKET_PORT',
            'OPENAI_API_KEY'
        ]
        
        for key in config_keys:
            value = os.getenv(key)
            if value:
                print(f"[OK] {key}: {'*' * len(value) if 'KEY' in key else value}")
            else:
                print(f"[FAIL] {key}: Missing")
                return False
        
        print("SUCCESS: Configuration loaded successfully")
        return True
        
    except Exception as e:
        print(f"ERROR: Configuration test failed: {e}")
        return False

def test_project_structure():
    """Test project structure and key files"""
    try:
        print("Testing project structure...")
        
        key_files = [
            'src/obs_agent/__init__.py',
            'src/obs_agent/obs_agent.py',
            'src/obs_agent/advanced_features.py',
            'src/crew/obs_crew_agents.py',
            'src/crew/obs_crew_tools.py',
            'requirements.txt',
            '.env',
            'README.md'
        ]
        
        for file_path in key_files:
            if os.path.exists(file_path):
                print(f"[OK] {file_path}")
            else:
                print(f"[FAIL] {file_path}: Missing")
                return False
        
        print("SUCCESS: Project structure is complete")
        return True
        
    except Exception as e:
        print(f"ERROR: Project structure test failed: {e}")
        return False

def test_example_scripts():
    """Test example scripts can be imported"""
    try:
        print("Testing example scripts...")
        
        example_files = [
            'examples/programming_stream.py',
            'go_live.py',
            'stream_commander.py'
        ]
        
        for script in example_files:
            if os.path.exists(script):
                print(f"[OK] {script}")
            else:
                print(f"[INFO] {script}: Not found (optional)")
        
        print("SUCCESS: Example scripts checked")
        return True
        
    except Exception as e:
        print(f"ERROR: Example scripts test failed: {e}")
        return False

def main():
    """Run all production deployment tests"""
    print("=== OBS Agent Production Deployment Test ===\n")
    
    tests = [
        ("Python Environment", test_python_environment),
        ("OBS Agent Core", test_obs_agent_core),
        ("Configuration", test_configuration),
        ("Project Structure", test_project_structure),
        ("Example Scripts", test_example_scripts),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        success = test_func()
        results.append((test_name, success))
        print(f"Result: {'PASS' if success else 'FAIL'}")
    
    # Summary
    print("\n=== Production Deployment Summary ===")
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "PASS" if success else "FAIL"
        print(f"{test_name}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\nPRODUCTION DEPLOYMENT READY!")
        print("\nNext steps:")
        print("1. Configure OBS WebSocket server (see WEBSOCKET_SETUP.md)")
        print("2. Test with: python test_obs_connection.py")
        print("3. Run example: python go_live.py")
        print("4. Deploy multi-agent system")
    else:
        print(f"\nWARNING: {total - passed} test(s) failed - fix before deployment")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
