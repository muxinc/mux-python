# Changelog

## [6.0.0](https://github.com/muxinc/mux-python/compare/5.3.0...v6.0.0) (2026-12-24)


### ⚠ BREAKING CHANGES

* imports, client construction, method names, parameters and response shapes all changed; Python 3.10 or newer is required; the licence is now Apache-2.0 (5.x was MIT). See MIGRATION.md.

### Features

* auto-paginating list methods ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* automatic retries, configurable timeouts, and a typed error hierarchy ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* JWT signing for playback, DRM licences and viewer counts with `client.jwt` ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* Mux Robots API ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* mux-python 6.0.0, a new SDK for the Mux API ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* one `Mux` client, and an `AsyncMux` client, with resources as attributes (`client.video.assets.create(...)`) ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* raw and streaming response access, and an optional aiohttp backend ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* typed request parameters and pydantic response models ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
* webhook signature verification and typed events with `client.webhooks.unwrap` ([aad4df9](https://github.com/muxinc/mux-python/commit/aad4df9fb3f9afc7f057a51d71ca0be0798f6322))
