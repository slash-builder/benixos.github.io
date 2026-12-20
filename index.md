---
layout: default
---

<h1 class="vh">BenixOS</h1>

Pre-release. Not ready to install.
{: .status}

BenixOS is a distributed operating system: one namespace, identity and placement across the machines a person or household owns. It is built from small Rust libraries called Kits, and its nodes talk over the open Hearth protocol. Its ideas come from Plan 9 (namespaces) and BeOS (the Kit model).

Today it is operated through one command-line tool, `benix`, on a few Linux machines in its maintainer's house, with two Macs in the same cluster as clients. It is not released and not yet ready for anyone else to install.

BenixOS is free and open source, a SlashBuilder project.

## How it fits together

**Kits.** A Kit is a library that owns one job and exposes an API other things build on. BenixOS is composed of Kits; no Kit has a stable API yet. [Kits](https://book.benixos.com/04-kits.html)

**Hearth.** Hearth is the wire contract between nodes: a small fixed set of message types, one response per request, matched by a tag. BenixOS depends on Hearth; Hearth never depends on BenixOS. [Hearth](https://book.benixos.com/03-hearth.html)

**Nodes.** A node is a machine that runs the BenixOS node agent and has been claimed by an owner, whose key is pinned at claim. The node agent decides whether work runs on that machine. [Nodes](https://book.benixos.com/05-nodes.html)

**Venue.** Venue is the registry and planner for every place work can run. It decides where; the node agent decides whether. A placement is not an authorization. [Venue](https://book.benixos.com/06-venue.html)

The layers, the three planes and who trusts whom are in [Architecture](https://book.benixos.com/02-architecture.html).

## Where it stands

From the Book's [status page](https://book.benixos.com/14-status.html), a snapshot dated 19 December 2026.

Built or running:
- The Hearth wire spec is public, and its v0 subset is implemented.
- The `benix` command (release line 0.2) is installed on a live cluster of four Linux nodes; six nodes, including two Macs, report ready. The kernel, `benix serve`, is built and tested but not yet shown running as a service on that cluster.
- The exit test for line 0.1 passed on that cluster: 11 of 11 required checks. Seven are measured. Four are a person's written sign-off, and the tool labels them as such.
- Apps are installed from owner-signed orders; twelve signed apps run on one node.
- A local AI job can propose a change, wait for a person's approval, then land a commit. It has run end to end on a scratch repository.
- Message Kit and Fabric Kit are pre-release and published on crates.io. The other Kits are alpha.
- Venue and its registry, `venued`, are alpha and runnable.
- The claim agent and the mDNS advertiser are built.
- DeviceNix, the native host, boots headless. Rollback has not been shown.

Not built yet:
- Owner-signed write grants and signed placements
- Sealing of node messages
- The Hearth and node conformance suites
- A local hub, so a household works without the internet
- Workload storage and egress control
- A desktop session
- A stable API on any Kit

Most BenixOS code is not published yet. The Book, the Hearth spec, nine Kits, two node components and the dependency policy are public; see [Code](/code/). Progress since the snapshot is in the build log; see [Writing](/writing/).

## Where it is going

The plan, in order and with **no dates**. Each line ends with an exit test, `benix verify <line>`, and is done only when that passes on a real cluster.

- **0.1 and 0.2:** done. The existing cluster operated through one tool, then one CLI and one runtime.
- **0.3, foundations:** per-device keys for shared encrypted storage, a blocking third-party crate policy, approving an AI-proposed change from a phone, cluster settings and a secret store, and the Hearth conformance suite.
- **0.4, desktop:** a BenixOS desktop session, an app store that shows where an app came from, a signed macOS package, and signed updates with rollback.
- **0.5, the household is one computer:** audio and screens that follow a person, voice, and settings that follow the person.
- **0.6, beyond the house:** scoped peering between households or offices.
- **0.7, Kit by Kit:** a person reviews every Kit and records a decision on each.
- **0.8, lock-down:** an end-to-end review of the code and the interfaces, deciding what to freeze before 1.0.
- **1.0, public:** frozen contracts and a stranger test: someone who did not build it starts from a fresh machine and follows only the Book.

The detail is in the Book's [Roadmap](https://book.benixos.com/15-roadmap.html). A very early sketch of a Game Kit is in [the Book](https://book.benixos.com/41-game-kit.html). Nothing in `0.4` or later is a commitment.

## Lineage

BenixOS borrows two ideas and no code.

From Plan 9, through Hearth: the discipline of 9P, a small fixed set of messages with one tagged response per request, and household resources addressed like a namespace.

From BeOS, through Kits: an API organised as Kits over servers over a kernel, without any BeOS code or ABI.

## More

- [Writing](/writing/): the build log, on dlockamy.com
- [Changes](/changes/): recent commits to the public repositories
- [Code](/code/): the public repositories
- [The BenixOS Book](https://book.benixos.com/): the design and what exists today
- [Roadmap](https://book.benixos.com/15-roadmap.html): where it is going, with no dates
- [Contact](https://github.com/slash-builder/benixos.github.io/issues): open an issue on this site's repository
