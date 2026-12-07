# Playbook: Fix

Output: a corrected artifact, with proof that the cause, not only the symptom, is gone.

1. /weiver:frame: the symptom exactly as observed, the expected behavior, and who is affected.
2. Reproduce the failure yourself and save the steps, input, and output to evidence. If you can't reproduce it, stop and report what's needed.
3. List at least 2 competing causes. Rule each in or out with evidence, not reasoning alone.
4. Fix the root cause with the smallest complete change. No workaround that only hides the symptom.
5. Re-run the exact reproduction from step 2. It must now pass.
6. /weiver:prove on the surrounding behavior (regression check) using the output map.
7. Add the case to the verifier checks or eval set so it stays fixed.
8. Report: the cause, the fix, and before/after evidence.
