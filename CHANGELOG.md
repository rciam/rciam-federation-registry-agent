# Changelog

All notable changes of **RCIAM Federation Registry Agent** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),  
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

RCIAM Federation Registry Agent synchronizes data between RCIAM Federation Registry and IAM solutions such as Keycloak, SATOSA, SimpleSAMLphp and MITREid Connect.

The main standalone deployment scripts are located under `bin/`:

- `deployer_keycloak`
- `deployer_mitreid`
- `deployer_ssp`

---

## [4.1.3] - 2026-12-17

### Fixed

- Sanitize Keycloak service-account first names derived from service names for OIDC clients using the Client Credentials grant.

## [4.1.2] - 2026-10-14

### Fixed

- Allow Keycloak OIDC client updates when optional client scopes are omitted.

## [4.1.1] - 2026-10-08

### Fixed

- Allow Keycloak OIDC client creation when optional client scopes are omitted.

## [4.1.0] - 2026-06-12


### Changed

- Removed hardcoded filtering of Technical and Support contacts from deployment processing.
- Process all contacts received in deployment messages and rely on the Federation Registry for contact selection

## [4.0.4] - 2026-03-20

### Fixed

- Fix attribute key for OpenID provider metadata.

## [4.0.3] - 2026-03-19

### Fixed

- Set include.in.openid.provider.metadata to false for new client scopes.

## [4.0.2] - 2026-02-24

### Fixed

- Removed deprecated update_client_authz_permission calls in edit requests

## [4.0.1] - 2026-02-19

### Fixed

- Removed deprecated update_client_authz_permission call for token exhange configuration.

## [4.0.0] - 2026-02-13

### Added

- Support for **Keycloak v26+ token exchange configuration** using the new client attribute:
  - `standard.token.exchange.enabled=true`
