# JNI header path portability

The JNI library Makefile hardcodes a non-existent JDK include path. Make the native build portable by deriving include directories from `JAVA_HOME` or the active `javac`.

The Java smoke test must load the native library and call `NativeAdder.add`.
