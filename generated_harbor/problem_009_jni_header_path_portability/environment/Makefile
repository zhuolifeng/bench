CC=gcc
JDK_INCLUDE=/opt/jdk/include
CFLAGS=-fPIC -I$(JDK_INCLUDE) -I$(JDK_INCLUDE)/linux

all: libnativeadder.so NativeAdder.class

libnativeadder.so: nativeadder.c NativeAdder.h
	$(CC) $(CFLAGS) -shared -o $@ nativeadder.c

NativeAdder.h: NativeAdder.java
	javac -h . NativeAdder.java

NativeAdder.class: NativeAdder.java
	javac NativeAdder.java

check: all
	java -Djava.library.path=. NativeAdder

clean:
	rm -f *.class *.h *.so
