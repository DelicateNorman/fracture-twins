# Reproducibility of brittle failure under small threshold perturbations

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), proposers, 50% each including equal supervision and computing resources.

[24-page note](proof.pdf) · [Text and references](proof.md) · [Gap recurrence](gaps.py) · [Long intervals](prefix_check.py) · [Coupled samples](overlap.py) · [Two trigger sites](two_sites.py)

The question is Eq. (3) in §3. The two compared rings have the same uniform marginal strength law and independent sitewise reflected perturbations. Their failures are determined by local load redistribution at one fixed test force. All asymptotic statements below are results for review.

- §§5–13 derive the single-sample normalization, control the cutoff where local stress reaches maximum strength and estimate errors from cutting the ring into anchored intervals.
- §§14–20 give two-sided bounds on joint survival and show how it depends on a spectral sample of the failure indicator. The upper and lower bounds agree to first order at small perturbation amplitude.
- §21 reduces the question to the vanishing of a conditional probability involving two forced fibers. The reduction covers every fixed positive perturbation coefficient. The limiting probability in Eq. (3) is not established.

## How to reproduce the checks

Tested with Python 3.12.3 and NumPy 2.5.5. Run from this directory with assertions enabled. The first two programs need only the standard library. The last two enumerate finite tables, with memory exponential in the interval length. The supplied sizes suffice to reproduce §§22–23.

~~~sh
python3 -I gaps.py
python3 -B prefix_check.py
python3 -m pip install numpy==2.5.5
OPENBLAS_NUM_THREADS=1 python3 -I overlap.py
OPENBLAS_NUM_THREADS=1 python3 -B two_sites.py
~~~

**gaps.py** compares the short recurrence (7), full last-gap conditioning, and simultaneous deletion on all rank inputs for small intervals. It also checks that suppressing the physical cutoff changes the result for two test cases. The first short counts should be 1, 2, 8, 46, 336, 2930, 29416. The large counts are integers; displayed asymptotic ratios are floating point.

**prefix_check.py** uses two prefix sums for each continuation weight and keeps integer counts even for rank tilts of ±1/4. For zero tilt and m=192 the estimated ratio in §22 should be about 1.10942. To repeat the separate 600-entry check:

~~~python
from gaps import gap_dp, F
from prefix_check import count
for m in range(4, 12):
    for k in (-1, 0, 1):
        ref = gap_dp(m, 24, F(k, 4))
        assert all(v == ref[j] * 4**j for j, v in enumerate(count(m, 24, 4, k)))
~~~

**overlap.py** compares a tensor-product transition calculation with enumeration of all ordered pairs of failed words at four sites, showing joint weight 833958 and stronger-sample weight 827490. It also checks the spectral moments in two ways. The direct moment and joint weights use integer arrays sized for these tests; diagonalization is floating point. For the larger tables allow about 1 GB of memory.

**two_sites.py** builds the failure table independently by ruling out all possible stable sets. It recovers the conditional count in §19 from the area and intercepts of two-dimensional sections and compares against mixed differences for smaller cases. For m=6 and length nine the output should include 8727150 eligible backgrounds, 707680 strict unsaturated ones and 7701653 saturated ones. The last two classes do not overlap. This small-size saturation fraction is not an estimate of its limit. A proof of vanishing of the strict unsaturated fraction at the stated sequence of lengths would settle the proposed law; a positive limsup would refute it.

## Record

[Selected development excerpts](development.jsonl) include 14 public progress messages in Chinese, 24 technical draft inputs and [21 sets of technical checks](trace.jsonl). UTC timestamps; partial record. The final manuscript moved the number of Eq. (6) outside the aligned environment and shortened the wording of Eq. (18). Early signed-kernel trials are exploratory. We checked work on static local redistribution, finite failure probabilities, strength scaling and noise sensitivity. We did not find the same coupled question or a resolution of it. Searches are not exhaustive.

PDF build command:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, SymPy, Ruff, Pandoc, TeX Live, Poppler, ImageMagick and literature and repository tools. Text and data: CC BY 4.0. Code: Apache-2.0.
