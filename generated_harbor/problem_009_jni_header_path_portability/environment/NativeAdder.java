public class NativeAdder {
    static {
        System.loadLibrary("nativeadder");
    }

    public static native int add(int a, int b);

    public static void main(String[] args) {
        int value = add(19, 23);
        if (value != 42) {
            throw new RuntimeException("expected 42, got " + value);
        }
        System.out.println("jni-ok");
    }
}
