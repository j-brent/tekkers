---
name: request-skill
description: >
  Record a capability gap discovered during a session — logs to WISHLIST.md
  and suggests the closest existing skill. Use when a request falls outside
  current skill coverage or cannot be performed well with existing capabilities.
  Trigger phrases include "you can't do that", "I wish you could", "is there a
  skill for", "log this gap", "add this to the wishlist".
metadata:
  author: br
  version: "1.0"
---

Record a skill the writer needs that the agent cannot currently provide well.

Use this when you (the agent) discover a gap during a session, or when the writer explicitly asks for something you cannot do.

Ask the writer to describe (if not already clear from context):
- What they were trying to do
- What the agent couldn't do or couldn't do well
- What a good version of this skill would look like

Your process:
1. Read `agent/WISHLIST.md` to check if this gap is already logged.
2. If it is already there, confirm: "This is already on the wishlist as [title]. I can note that you've also run into it, which raises its priority."
3. If it is new, add an entry to `agent/WISHLIST.md` in this format:

```
### [Short Skill Title]
- **Requested**: [today's date]
- **Context**: [what the writer was trying to do]
- **Gap**: [what the agent couldn't do]
- **Proposed**: [what a new slash command or knowledge addition would provide]
- **Priority**: [high / medium / low — ask the writer if unclear]
```

4. Confirm the skill has been logged.
5. Suggest the closest existing skill that might partially help in the meantime.
