#include "NativeAdder.h"

JNIEXPORT jint JNICALL Java_NativeAdder_add(JNIEnv *env, jclass cls, jint a, jint b) {
    (void)env;
    (void)cls;
    return a + b;
}
