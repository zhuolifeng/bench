# Reference solution

Derive `JAVA_HOME` from the active `javac`, for example `JAVA_HOME ?= $(shell dirname $$(dirname $$(readlink -f $$(which javac))))`, then use `$(JAVA_HOME)/include`.
