# MedixCare

Demonstrate how appointments could be organized by their current state.

## Overview and existing setup

Local appointment planning demo with status tracking. Do not enter real patient or medical information.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. 

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and localStorage.

## System architecture

```mermaid
flowchart TD
    N0["Demo appointment form"] --> N1
    N1["Appointment state"] --> N2
    N2["Scheduled / Completed / Cancelled"] --> N3
    N3["Browser storage"] --> N4
    N4["Search and export"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Create fictional appointment"] --> N1
    N1["View scheduled entry"] --> N2
    N2["Mark completed or cancelled"] --> N3
    N3["Review appointment list"] --> N4
    N4["Export fictional records"]
```

## How to use

1. Create fictional appointment.
2. View scheduled entry.
3. Mark completed or cancelled.
4. Review appointment list.
5. Export fictional records.

## Project structure

```text
medixcare/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Use fictional names and appointment details.
- [ ] Test scheduled, completed and cancelled states.
- [ ] Refresh to check local storage.
- [ ] Do not enter real patient data.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/medixcare) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
