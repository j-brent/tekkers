---
name: summarize-knowledge
description: >
  Provide a summary of this agent's knowledge sources, current capabilities,
  and known gaps. Use when asked what the agent knows, what it can do, what
  skills are available, or what the knowledge base covers. Trigger phrases
  include "what do you know", "what can you do", "what's in your knowledge
  base", "what are your capabilities", "summarize your skills".
metadata:
  author: br
  version: "1.0"
---

Provide a summary of what the writing agent knows and can do.

Use this when the writer wants to understand the agent's knowledge base, capabilities, or gaps.

Your process:
1. Read `../writing-knowledge/INDEX.md` for the topic coverage map.
2. Read `../writing-assistant/agent/SKILLS.md` for the current skill list.
3. Read `../writing-assistant/agent/WISHLIST.md` for known gaps.
4. Present:

**Knowledge Sources**
- List each book in the knowledge store
- For each book, note which parts were analyzed in depth vs. skimmed, using this format:
  - "Full analysis: [parts/chapters covered in depth]"
  - "Structural overview only: [parts/chapters with summary-level coverage]"
- Name the topics where the agent can speak with authority

**Current Capabilities**
- List each skill and one-sentence description of what it does

**Known Gaps**
- List entries from WISHLIST.md

5. Invite the writer to ask about any topic: "Is there something specific you'd like to explore?"
