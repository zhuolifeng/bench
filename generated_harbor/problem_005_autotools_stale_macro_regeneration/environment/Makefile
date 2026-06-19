CC=gcc
CFLAGS=-Wall -Wextra -O2
MATH_LIBS=

all: calc

calc: src/calc.o
	$(CC) $(CFLAGS) -o $@ src/calc.o $(MATH_LIBS)

src/calc.o: src/calc.c
	$(CC) $(CFLAGS) -c -o $@ $<

check: calc
	./calc > result.txt
	test "$$(cat result.txt)" = "hypot=5.00"

clean:
	rm -f calc src/*.o result.txt
