all:
	@$(MAKE) -C my_solutions/aoc_framework day=$(d) part=$(p)

.PHONY: test
test:
	@$(MAKE) -C my_solutions/aoc_framework test day=$(d) part=$(p)

.PHONY: new
new:
	@$(MAKE) -C my_solutions/aoc_framework new day=$(d)

.PHONY: input
input:
	@$(MAKE) -C my_solutions/aoc_framework input day=$(d)