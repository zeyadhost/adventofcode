export PYTHONIOENCODING := utf-8

day_number = $(patsubst 0%,%,$(d))

all:
	@$(MAKE) -C my_solutions/aoc_framework day=$(day_number) part=$(p)

.PHONY: test
test:
	@$(MAKE) -C my_solutions/aoc_framework test day=$(day_number) part=$(p)

.PHONY: new
new:
	@$(MAKE) -C my_solutions/aoc_framework new day=$(day_number)

.PHONY: input
input:
	@$(MAKE) -C my_solutions/aoc_framework input day=$(day_number)