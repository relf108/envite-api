test_db_setup:
	docker rm -f envite-test-db 2>/dev/null || true
	docker pull postgres:14.19-alpine3.21
	docker run -d \
		--name envite-test-db \
		-e POSTGRES_USER=postgres \
		-e POSTGRES_PASSWORD=postgres \
		-e POSTGRES_DB=envite_test \
		-p 5432:5432 \
		postgres:14.19-alpine3.21
	@echo "Waiting for PostgreSQL to be ready..."
	@for i in 1 2 3 4 5 6 7 8 9 10; do \
		docker exec envite-test-db pg_isready -U postgres > /dev/null 2>&1 && break || sleep 1; \
	done
	docker exec -i envite-test-db psql -U postgres -d envite_test < sql/init_db.sql

qa:
	ruff check .
