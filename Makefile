.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1238 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1238 demo
grafico:
	./bin/ara1238 grafico assets/grafico.svg
serve:
	./bin/ara1238 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1238 grafico /tmp/ara1238-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1238-grafico-check.svg
	./bin/ara1238 demo > /dev/null
	./bin/ara1238 plan exemplo/tasks.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
