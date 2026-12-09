.PHONY: up down logs api api-test worker-test eval test
up:
	docker compose up -d
down:
	docker compose down
logs:
	docker compose logs -f
api:
	cd api && ./mvnw spring-boot:run
api-test:
	cd api && ./mvnw test
worker-test:
	cd worker && uv run pytest
eval:
	cd evals && uv run pytest
test: api-test worker-test
