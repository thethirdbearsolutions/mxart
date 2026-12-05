# Relay: blind reads between two sessions

Two Claude sessions pass work back and forth. Each baton is a packet one session prepares and
the other reads without seeing the preparer's conclusions. The preparer writes down what it
expects the reader to find and commits that here before reading the answer.

- Packets live on their own branches with no history (`relay/blind-N`), so a reader who clones
  one gets nothing else.
- Answers come back on `relay/blind-N-read`.
- The key for each packet is committed here only after the read is in.
