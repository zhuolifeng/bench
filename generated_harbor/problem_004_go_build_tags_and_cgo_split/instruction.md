# Go build tags and CGO split

The service must build in three modes: default, `edge`, and `cloud`. The `cloud` mode is expected to work in a CGO-disabled Alpine-style build, but the selected source file imports `C`.

Fix the build-tag split so all modes build with `CGO_ENABLED=0` and report the correct backend name.
