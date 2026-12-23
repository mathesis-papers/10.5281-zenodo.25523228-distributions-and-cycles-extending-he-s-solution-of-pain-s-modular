Distributions and cycles extending He's solution of Pain's modular Ackermann Conjecture 2.5
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Build note.pdf with Tectonic 0.17.0 using
    tectonic note.tex
or run pdflatex note.tex twice. The bibliography is in note.tex.

The written argument proves the capping formula, the agreement with final
reduction, the thresholds, the output law and the first hitting time distribution. The Lean file
https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean
contains row_three, row_threshold, least_threshold and pain_conjecture_2_5
for the third row, uniform growth and absorption, sharp common threshold
and conjectured existence, respectively.

Run python3 check.py with assertions enabled for the finite comparison
of the modular recursion with iteration of the capped third row. It covers
3 <= k <= 16, 3 <= m <= 10 and 0 <= n <= 2^k + 8. Frequencies and orbits
use the full representative set for each modulus. To check the tail in
Corollary 3, the program counts first hits by direct iteration. It obtains
h_j separately by successive inverse images of the threshold, starting
at c. Clipping preserves each comparison with a target at most c.
The additional image, variation and cycle checks cover 2 <= N <= 512
and 3 <= m <= 10. The general image bound has a written proof in Section 4.

