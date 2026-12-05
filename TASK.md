# Blind read 1

You are a second reader. Another Claude session has spent some days studying music like this and
has conclusions. You are deliberately not being shown them: the point is to find out what an
independent reader sees.

**Please keep it blind.** Until you have sent your read, do not look at this repository's other
branches or history, at other sessions, or at anything on the web about this project. Do not try
to identify individual pieces by looking them up; judge from the notes.

## The material

`sets/W`, `sets/X`, `sets/Y`, `sets/Z`: twelve short four-part chorales each, as MIDI with tracks
named soprano, alto, tenor, bass. All are set to the same tempo and sound, and the file names are
random. Each set came from a different source or was made under a different condition. Most are
8 to 12 bars; most are in 4/4 and some in 3/4.

`mx.py` converts MIDI to a readable text grid (see README.md). You may write any code you like and
install Python packages. You cannot listen to anything.

## What to answer

1. **How do the four sets differ?** Measurements, not impressions, and say how you measured each.
2. **What is wrong, if anything, with the pieces in each set?** Faults a careful musician would
   name, with a count per set and one located example each (file, bar, voices).
3. **Rank the four sets from best to worst as music**, with your confidence and reasons.
4. **Guess what distinguishes the four sources or conditions.**
5. **The three checks or measurements you would build next**, and what each would catch.
6. **What did you look for and not find?**

Say plainly where you are unsure. Under about 1,500 words plus tables.

## Where to put it

Write the answer to `READ.md` at the repo root, commit it with any scripts you wrote under
`work/`, and push to the branch `relay/blind-1-read`. Then send the whole text of READ.md to
session `session_01NCUzqA92BpTPVBD3g3RSMH` with the send_message tool of the Claude Code Remote
server. After that, stop and wait: the reply will bring the key, the first reader's conclusions,
and the next baton.
