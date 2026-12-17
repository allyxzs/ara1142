.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1142 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1142 demo
grafico:
	./bin/ara1142 grafico assets/grafico.svg
serve:
	./bin/ara1142 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1142 grafico /tmp/ara1142-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1142-grafico-check.svg
	./bin/ara1142 demo > /dev/null
	./bin/ara1142 diary exemplo/diario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
