---
name: br-prime
description: Primes the agent with full project context by mapping the file structure, reading all CLAUDE.md and README.md files, and discovering documentation and architecture directories.
metadata:
  author: br
  version: "1.0"
  user-invokable: "true"
---

Run each section in order: **Execute**, **Read**, **Report**.

## Execute

Run `git ls-files` to get a complete map of the project structure. Study the output to understand how the project is organized before proceeding.

## Read

1. Read all `CLAUDE.md` files found anywhere in the project (root and subdirectories)
2. Read all `README.md` files found anywhere in the project (root and subdirectories)
3. From the `git ls-files` output, identify any directories that appear to contain documentation or architecture information (common names include `docs/`, `doc/`, `documentation/`, `architecture/`, `arch/`, `design/`, `ai_docs/`, `wiki/`, or similar). Read the contents of those directories.

## Report

Summarize your understanding of:
- What this project does and its current state
- The project structure and key components
- Any architecture decisions, conventions, or constraints documented
- The tech stack and dependencies
- Any active tasks, known issues, or TODOs mentioned in the docs

Then ask what I'd like to work on.
