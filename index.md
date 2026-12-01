---
layout: default
---

<h1 class="vh">BenixOS</h1>

Pre-release. Not ready to install.
{: .status}

BenixOS is a distributed operating system: one namespace, identity and placement across the machines a person or household owns. It is built from small Rust libraries called Kits, and its nodes talk over the open Hearth protocol. Its ideas come from Plan 9 (namespaces) and BeOS (the Kit model).

Today it runs as a node agent on ordinary Linux under Docker, on a few machines in its maintainer's house. It is not released and not yet ready for anyone else to install.

BenixOS is free and open source, a SlashBuilder project.

## How it fits together

**Kits.** A Kit is a library that owns one job and exposes an API other things build on. BenixOS is composed of Kits; no Kit has a stable API yet. [Kits](https://book.benixos.com/04-kits.html)

**Hearth.** Hearth is the wire contract between nodes: a small fixed set of message types, one response per request, matched by a tag. BenixOS depends on Hearth; Hearth never depends on BenixOS. [Hearth](https://book.benixos.com/03-hearth.html)

**Nodes.** A node is a machine that runs the BenixOS node agent and has been claimed by an owner, whose key is pinned at claim. The node agent decides whether work runs on that machine. [Nodes](https://book.benixos.com/05-nodes.html)

**Venue.** Venue is the registry and planner for every place work can run. It decides where; the node agent decides whether. A placement is not an authorization. [Venue](https://book.benixos.com/06-venue.html)

The layers, the three planes and who trusts whom are in [Architecture](https://book.benixos.com/02-architecture.html).

## Where it stands

From the Book's [status page](https://book.benixos.com/14-status.html), a snapshot dated 15 November 2026.

Built or running:
- The Hearth wire spec is public, and its v0 subset is implemented.
- Message Kit and Fabric Kit are pre-release. The other Kits are alpha.
- Venue and its registry, `venued`, are alpha and runnable.
- The executor, the first form of the node agent, is built for a single node.
- The work for several nodes is built and reviewed against a simulated cluster.
- The claim agent and the mDNS advertiser are built.
- DeviceNix, the native host, boots headless. Rollback has not been shown.

Not built yet:
- Owner-signed grants and signed placements
- Sealing of node messages
- The Hearth and node conformance suites
- A local hub, so a household works without the internet
- Workload storage and egress control
- A stable API on any Kit

Most BenixOS code is not published yet. The Book, the Hearth spec, six Kits and two node components are public; see [Code](/code/). Progress since the snapshot is in the build log; see [Writing](/writing/).

## Lineage

BenixOS borrows two ideas and no code.

From Plan 9, through Hearth: the discipline of 9P, a small fixed set of messages with one tagged response per request, and household resources addressed like a namespace.

From BeOS, through Kits: an API organised as Kits over servers over a kernel, without any BeOS code or ABI.

## More

- [Writing](/writing/): the build log, on dlockamy.com
- [Changes](/changes/): recent commits to the public repositories
- [Code](/code/): the public repositories
- [The BenixOS Book](https://book.benixos.com/): the design and what exists today
- [Contact](https://github.com/slash-builder/benixos.github.io/issues): open an issue on this site's repository
