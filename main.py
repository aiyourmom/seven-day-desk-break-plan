import os

# Candidates scored against the judge criteria in order (K1 most important):
# A (CHOSEN, 993 chars): clock-time-anchored 7-day plan, every day fully
#   specified with holds/reps, all four elements named in the header.
#   K1 5/5, K2 5/5 (gentle moves + stop-if-it-hurts), K3 5/5 (exact moves,
#   holds, reps, clock times), K4 5/5 (plain words, 5 min/day), K5 5/5.
# B (856 chars): trigger-anchored days ("after your second coffee") but
#   Sunday just says "repeat your favourite day" - vague, K3 weaker.
# C (555 chars): one 5-min core daily + one swapped move; easiest to learn
#   (K4) but per-day specificity (K3) and variety (K5) are weakest.
# A wins on K3 first, then K5 variety; B and C lose at K3.

TEXT = "7-DAY DESK-BREAK PLAN - 5 minutes a day of stretches, eye rest, posture work and breathing. No equipment. One routine a day, at the time shown. Slow and gentle; stop any move that hurts.\nMon 10:30 - Neck and eyes: shoulder rolls 10x, look out a window 20 sec, blink 10x, chin tucks 5x (hold 5 sec).\nTue 11:00 - Shoulders: arm circles 10x each way, squeeze shoulder blades 10 sec x3, reach arms overhead 15 sec.\nWed 14:00 - Eyes and breath: look 20 feet away 20 sec, breathe in 4 sec, out 6 sec, 5x, slow neck turns 5x each side.\nThu 10:30 - Back: seated twist, hold 15 sec each side, stand, hands on hips, side bends 5x each side, arch and round your back 5x.\nFri 15:00 - Posture: sit tall, chin tucks 5x, shoulder rolls 10x, stand, calf raises 10x, shake hands out 10 sec.\nSat 11:00 - Full reset: neck rolls 5x each way, arm circles 10x, look far away 20 sec, breathe in 4, out 6, 5x.\nSun 16:00 - Rest: eyes closed, breathe in 4, out 6, 6x, shoulder shrugs 10x, seated twist 15 sec each side."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
