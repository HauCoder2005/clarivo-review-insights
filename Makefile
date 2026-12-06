# Lệnh tắt cho dự án. Windows không có make: xem mục "Without make" trong README.md.
PYTHON ?= python
CRAWL_ARGS ?= tiki

.PHONY: install crawl lint test

install:
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m pip install -e .

crawl:  ## make crawl CRAWL_ARGS="tiki -c 1789 --max-pages 2"
	$(PYTHON) -m clarivo_crawler $(CRAWL_ARGS)

lint:
	$(PYTHON) -m ruff check shared data-engineering scripts tests

test:
	$(PYTHON) -m pytest
