# Contributing to JARVIS-Core

JARVIS-Core is currently a private project.

Repository access does not grant permission to publish, redistribute,
commercialize, or reuse the project's proprietary implementation.

## Before Changing Code

Understand the existing component and its dependencies before making
a change.

Prefer a small, testable change over a broad rewrite.

Do not replace working architecture simply to introduce a different
framework or implementation style.

## Engineering Principles

Prefer:

- clear interfaces;
- modular components;
- explicit state;
- predictable behavior;
- testable code;
- useful logging;
- strong error handling;
- minimal dependencies.

Avoid:

- hard-coded credentials;
- hidden side effects;
- unnecessary global state;
- fake tool implementations;
- unexplained architectural changes;
- bypassing permission checks.

## AI / Tool Changes

Changes involving reasoning, tool selection, permissions, memory, or
planning should be reviewed carefully because they can affect the
behavior of the entire system.

A tool should have:

- a clear purpose;
- defined inputs;
- defined outputs;
- explicit permissions;
- appropriate error handling.

## Pull Requests

Authorized contributors should describe:

- what changed;
- why it changed;
- how it was tested;
- any security or architectural implications.

Large architectural changes should be discussed before implementation.

## Confidentiality

Do not publish or share source code, architecture documents,
datasets, credentials, research, or internal product information
without explicit permission.