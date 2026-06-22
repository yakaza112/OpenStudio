.PHONY: setup install test clean lint format run demo

# Default target
all: setup

# Setup the project
setup:
	pip install -r requirements.txt
	mkdir -p output
	mkdir -p checkpoints
	@echo "✅ OpenStudio setup complete!"
	@echo "📝 Copy .env.example to .env and add your API keys"
	@echo "🎵 Run 'make demo' to generate a test track"

# Install optional GPU tools (requires CUDA)
install-gpu:
	pip install audiocraft
	pip install demucs
	@echo "✅ GPU tools installed!"
	@echo "⚠️  Requires NVIDIA GPU with CUDA support"

# Install CPU-only fallback (lighter, no GPU needed)
install-cpu:
	pip install numpy scipy librosa soundfile
	@echo "✅ CPU tools installed!"
	@echo "ℹ️  MusicGen will use placeholder tones."
	@echo "   For AI generation, use: make install-gpu"

# Install all optional tools
install-all:
	pip install audiocraft
	pip install demucs
	pip install piper-tts
	@echo "✅ All tools installed!"

# Run tests
test:
	pytest tests/ -v

# Run linting
lint:
	flake8 lib/ tools/ --max-line-length=100

# Format code
format:
	black lib/ tools/ --line-length=100

# Generate a demo track
demo:
	python -m openstudio.cli demo --prompt "lo-fi hip hop beat for studying, 85 BPM, mellow piano"

# Start interactive session
run:
	python -m openstudio.cli

# Clean output files
clean:
	rm -rf output/*
	rm -rf checkpoints/*
	@echo "✅ Cleaned output and checkpoints"

# Show project info
info:
	@echo "OpenStudio v0.1.0"
	@echo "World's First Agentic Music Production System"
	@echo ""
	@echo "Pipelines:"
	@ls pipeline_defs/*.yaml | xargs -I {} basename {} .yaml
	@echo ""
	@echo "Tools:"
	@python -c "from tools.registry import registry; registry.discover(); print('\n'.join(registry.list_capabilities()))"

# Check dependencies
check:
	python -c "import librosa; print('✅ librosa')"
	python -c "import numpy; print('✅ numpy')"
	python -c "import yaml; print('✅ pyyaml')"
	ffprobe -version > /dev/null 2>&1 && echo "✅ ffmpeg" || echo "❌ ffmpeg not found"
