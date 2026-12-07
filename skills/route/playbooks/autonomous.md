# Playbook overlay: Autonomous run

Apply on top of another playbook when the user is away or asks for a long unattended run.

1. Make the finish condition checkable (a command, eval threshold, or verifier with zero FAIL). If the user's condition isn't checkable, write one and state it at the top of `frame.md` before starting.
2. Set an iteration cap and a time/cost budget, and log both.
3. Loop: check the finish condition → make one justified change → verify → keep or discard → write a decision-log row.
4. Take no irreversible or external action (send, publish, delete, spend) unless the frame pre-approves it. Prepare the action and stop. Git commits and pushes are never pre-approved; they need the user's own request (see the Git section of `RULES.md` at the plugin root).
5. Stop when the finish condition is met, the cap is reached, or you hit a real dead end. For a dead end, explain it with evidence and options.
6. Leave a resume note in the run record: what's done, what remains, and the next action.
