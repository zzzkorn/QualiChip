dev:
	@echo "🚀 Starting development server..."
	fastapi run --host 0.0.0.0 --port 8000 --reload

prod:
	@echo "🏭 Starting production server..."
	fastapi run --host 0.0.0.0 --port 8000 --workers 4

test:
	@pytest -v

install:
	@uv sync

clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete