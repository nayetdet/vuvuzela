.PHONY: api

api:
	uv run uvicorn packages.api.src.api.main:app --reload
