# Reference solution

Remove the `import "C"` implementation from the `cloud` build-tag file and implement `storageBackend` in pure Go so `CGO_ENABLED=0 go build -tags cloud` works.
