---
layout: default
title: Code
description: The public BenixOS and SlashBuilder repositories.
---

# Code

Most BenixOS code is not published yet. These repositories are public. Status words are the Book's: no Kit is stable.

## The Book

- [benixos/book](https://github.com/benixos/book): the source of the BenixOS Book, a description of the design and of what exists today.

## Protocol

- [slash-builder/hearth](https://github.com/slash-builder/hearth): the Hearth wire specification, the contract between nodes.

## Kits

- [slash-builder/message-kit](https://github.com/slash-builder/message-kit): the Hearth envelope, the request, response and data message grammar, and the local message bus. Pre-release; published on crates.io.
- [slash-builder/fabric-kit](https://github.com/slash-builder/fabric-kit): the Hearth SDK: publish and subscribe, pairing and sealing primitives. Pre-release; published on crates.io.
- [slash-builder/inference-kit](https://github.com/slash-builder/inference-kit): local-first inference orchestration: a model registry and routing with a fail-closed privacy default. Alpha; published on crates.io.
- [slash-builder/errand-kit](https://github.com/slash-builder/errand-kit): gated, sandboxed agent runs: credentials are dropped, the verdict is computed in code, and the hand-back waits for consent. Alpha.
- [slash-builder/spec-kit](https://github.com/slash-builder/spec-kit): conformance and spec primitives; the intended home of the Hearth and node conformance suites. Alpha.
- [slash-builder/storage-kit](https://github.com/slash-builder/storage-kit): content-addressed storage with BLAKE3 addressing, chunking, Zstd packfiles and per-partition isolation. Alpha.
- [slash-builder/identity-kit](https://github.com/slash-builder/identity-kit): service principals, account and family types, and an OIDC client. Alpha.
- [slash-builder/substrate-kit](https://github.com/slash-builder/substrate-kit): the Linux and dockerd layer: container lifecycle, cgroups, mounts and principals. Alpha.
- [slash-builder/service-kit](https://github.com/slash-builder/service-kit): an `axum` and `tower` service foundation with metrics, structured errors and an audit trail. Alpha.
- [slash-builder/app-context-kit](https://github.com/slash-builder/app-context-kit): one spec that a Dart and a Rust implementation both pass, covering an app's identity, directories, settings, presence, Venue session and peers. **Legacy**: kept for history; Application Kit, which is not public yet, replaces it.

## BenixOS components

- [slash-builder/benix-claim-agent](https://github.com/slash-builder/benix-claim-agent): the box-side claim agent that binds a machine to its owner over the LAN.
- [slash-builder/benix-mdns-advertiser](https://github.com/slash-builder/benix-mdns-advertiser): advertises `_benixos._tcp` over mDNS so an unclaimed machine can be found.
- [benixos/deps-policy](https://github.com/benixos/deps-policy): the allowlists, generated cargo-deny configuration and checker for the third-party crates in the BenixOS line.

## Tools

- [slash-builder/bitchain](https://github.com/slash-builder/bitchain): a command-line tool for content-addressed storage, built on Storage Kit.
- [slash-builder/kit-book](https://github.com/slash-builder/kit-book): documentation for the Kits, a status card for every Kit, and demo apps.

## Licence

The code is licensed under Apache-2.0. The text of the Book is licensed under Creative Commons Attribution 4.0 International, and its build tooling under Apache-2.0.
