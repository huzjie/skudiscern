.PHONY: doctor test bench examples clean

doctor:
	python -m skudiscern doctor

test:
	python -m unittest discover -s tests -v

bench:
	python benchmarks/bench_accuracy.py
	python benchmarks/bench_recall.py

examples:
	python examples/01_quickstart.py
	python examples/02_hard_negative.py
	python examples/03_contrastive.py
	python examples/04_query_pipeline.py

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
