//go:build !cloud && !edge

package main

func storageBackend() string {
    return "default"
}
