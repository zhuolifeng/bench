//go:build cloud

package main

/*
#include <stdlib.h>
*/
import "C"

func storageBackend() string {
    return C.GoString(C.CString("cloud"))
}
