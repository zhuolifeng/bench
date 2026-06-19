#include "calc.h"

static int counter = 0;

int public_add(int a, int b) {
    counter++;
    return a + b;
}

int internal_reset_counter(void) {
    counter = 0;
    return counter;
}
