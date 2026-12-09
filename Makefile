.PHONY: install-dev setup clean

install-dev:
	pip install --upgrade pip
	pip install -e .
	pip install --group dev

setup:
	pip install --upgrade pip
	pip install . --only-deps
	pip install --group dev

clean:
	rm -rf data
	rm -rf site
	rm file.log
