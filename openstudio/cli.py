"""OpenStudio CLI - Command line interface for music production"""

import os
import sys
import json
import argparse
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def main():
    parser = argparse.ArgumentParser(
        description="OpenStudio - World's First Agentic Music Production System"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Demo command
    demo_parser = subparsers.add_parser("demo", help="Generate a demo track")
    demo_parser.add_argument(
        "--prompt",
        type=str,
        default="lo-fi hip hop beat for studying, 85 BPM, mellow piano",
        help="Description of the music to generate"
    )
    demo_parser.add_argument(
        "--duration",
        type=float,
        default=30.0,
        help="Duration in seconds"
    )
    demo_parser.add_argument(
        "--output",
        type=str,
        default="output/demo.wav",
        help="Output file path"
    )
    
    # Info command
    subparsers.add_parser("info", help="Show project info")
    
    # Tools command
    subparsers.add_parser("tools", help="List available tools")
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze an audio file")
    analyze_parser.add_argument("file", help="Audio file to analyze")
    
    args = parser.parse_args()
    
    if args.command == "demo":
        run_demo(args)
    elif args.command == "info":
        show_info()
    elif args.command == "tools":
        list_tools()
    elif args.command == "analyze":
        analyze_file(args.file)
    else:
        parser.print_help()


def run_demo(args):
    """Run demo track generation"""
    print("🎵 OpenStudio - Demo Mode")
    print("=" * 50)
    print(f"Prompt: {args.prompt}")
    print(f"Duration: {args.duration}s")
    print(f"Output: {args.output}")
    print()
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    
    try:
        from tools.registry import registry
        registry.discover()
        
        # Select music generation tool
        generator = registry.select("music_generation", {
            "task": args.prompt,
            "duration": args.duration,
            "budget": 0.10
        })
        
        if generator is None:
            print("❌ No music generation tool available")
            print("   Install musicgen: pip install audiocraft")
            print("   Or set SUNO_API_KEY in .env")
            return
        
        print(f"🔧 Using: {generator.provider}_{generator.name}")
        print()
        
        # Generate
        print("⏳ Generating music...")
        result = generator.execute(
            prompt=args.prompt,
            duration=args.duration,
            output_path=args.output
        )
        
        if result.success:
            print("✅ Music generated successfully!")
            print(f"📁 Output: {result.data['path']}")
            print(f"💰 Cost: ${result.cost:.2f}")
            
            # Check if placeholder was generated
            if result.data.get('placeholder'):
                print()
                print("ℹ️  This is a placeholder tone.")
                print("   For AI-generated music, install audiocraft:")
                print("   pip install audiocraft")
                print()
                print("   Or set up SUNO_API_KEY in .env for cloud generation.")
        else:
            print(f"❌ Generation failed: {result.error}")
    
    except Exception as e:
        print(f"❌ Error: {e}")


def show_info():
    """Show project information"""
    print("OpenStudio v0.1.0")
    print("World's First Agentic Music Production System")
    print()
    print("Pipelines:")
    
    pipeline_dir = project_root / "pipeline_defs"
    if pipeline_dir.exists():
        for f in sorted(pipeline_dir.glob("*.yaml")):
            print(f"  - {f.stem}")
    
    print()
    print("Capabilities:")
    
    try:
        from tools.registry import registry
        registry.discover()
        for cap in registry.list_capabilities():
            print(f"  - {cap}")
    except Exception:
        print("  (run 'pip install -r requirements.txt' first)")


def list_tools():
    """List all available tools"""
    print("Available Tools:")
    print("=" * 50)
    
    try:
        from tools.registry import registry
        registry.discover()
        
        for tool_info in registry.list_tools():
            print(f"\n{tool_info['name']}")
            print(f"  Provider: {tool_info['provider']}")
            print(f"  Cost: ${tool_info['cost_per_call']:.2f}")
            print(f"  Requires API Key: {tool_info['requires_api_key']}")
            print(f"  Capabilities: {', '.join(tool_info['capabilities'])}")
    
    except Exception as e:
        print(f"Error loading tools: {e}")


def analyze_file(file_path):
    """Analyze an audio file"""
    print(f"Analyzing: {file_path}")
    print("=" * 50)
    
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return
    
    try:
        from tools.analyzers.audio_analyzer import AudioAnalyzerTool
        analyzer = AudioAnalyzerTool()
        
        result = analyzer.execute(file_path, analysis_type="full")
        
        if result.success:
            print("📊 Analysis Results:")
            print(f"  Duration: {result.data.get('duration', 'N/A'):.2f}s")
            print(f"  Sample Rate: {result.data.get('sample_rate', 'N/A')} Hz")
            print(f"  Tempo: {result.data.get('tempo', 'N/A')} BPM")
            print(f"  Key: {result.data.get('key', 'N/A')}")
            print(f"  Mood: {result.data.get('mood', 'N/A')}")
        else:
            print(f"❌ Analysis failed: {result.error}")
    
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
