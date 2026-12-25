# Changelog

## 0.2.0

### Compatibility

Building components requires Tarantool Wasm 0.2.0. The templates use its
guest SDKs and `tarantool:tarantool@0.3.0`.

Python templates now use the `wit` bindings from componentize-py 0.26.0
with CPython 3.15.2. The Rust template uses wit-bindgen 0.64.0.

### New features

`tt wasm prepare --sdk-from` accepts a local SDK archive and pins its
SHA-256 checksum. `tt wasm tool` runs development tools in the component's
Docker image.

JavaScript components can use `node:net` for TCP connections when the
runtime allows network access.
