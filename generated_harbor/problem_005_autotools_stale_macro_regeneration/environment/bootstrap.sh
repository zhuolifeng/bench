#!/bin/sh
set -eu
libs=""
sed "s|@MATH_LIBS@|$libs|g" Makefile.in > Makefile
