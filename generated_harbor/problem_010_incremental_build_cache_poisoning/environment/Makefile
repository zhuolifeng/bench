CC=gcc
CFLAGS=-Wall -Wextra -O2

all: app

generated.h: tools/gen_header.py
	python3 tools/gen_header.py schema.txt generated.h

app.o: app.c generated.h
	$(CC) $(CFLAGS) -c app.c

app: app.o
	$(CC) $(CFLAGS) -o app app.o

clean:
	rm -f app app.o generated.h
