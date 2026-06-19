CC=gcc
CFLAGS=-fPIC -Wall -Wextra -O2

all: libcalc.so

libcalc.so: calc.o exports.map
	$(CC) -shared -Wl,--version-script=exports.map -o $@ calc.o

calc.o: calc.c calc.h
	$(CC) $(CFLAGS) -c calc.c

clean:
	rm -f calc.o libcalc.so
