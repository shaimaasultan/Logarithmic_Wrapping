# Finite Harmonic Products and Composite Exclusion

**Author: shaimaa said soltan. Written and reviewed by GPT (OpenAI), at the author's request.**

This companion paper gives a self-contained derivation of finite reciprocal products, forward composite generation through `f(T,n) = T(n-2)`, normalized powers of two, and prime and twin-prime count encodings. It includes the cutoff-26 example, the connection to principal complex powers, proofs, and the implementation as an appendix.

- [Paper PDF](harmonic_products_composite_exclusion.pdf)
- [Editable LaTeX source](harmonic_products_composite_exclusion.tex)
- [Exact-arithmetic implementation](harmonic_bridge.py)
- [Independent verification](verify_harmonic_bridge.py)
- [Recorded verification results](verification_results.json)

The paper includes the original GeoGebra screenshots from pages 7 and 8 of the author's *On Harmonic Series* manuscript as supporting examples. Figure 1 shows the normalized product 4096; Figure 2 shows the alternate normalization 4096/13. The screenshots were extracted unchanged from the source PDF; their captions explain the endpoint convention and their correspondence with the proved identities. The two image files are in [figures](figures/) and are required when compiling the LaTeX source.

The finite identities encode classification after composite exclusion. They do not remove the need to classify composites or prove that infinitely many twin primes exist. The source manuscript *On Harmonic Series* is credited in the paper; its original personal contact details are not reproduced.

Python 3.10 or later, standard library only:

```sh
python harmonic_bridge.py --cutoff 26 --center 12
python verify_harmonic_bridge.py
```

At cutoff 26 the implementation reports 8 odd primes, 4 distinct odd composites, and normalized product 4096. At center 12, the endpoints (11, 13) have binary ratio 4.

The supplied verification run passed **9,005 checks**, including partition comparisons through cutoff 2,000, twin centers through 2,000, and exact product identities at 100 even cutoffs.

Build with a LaTeX distribution providing the packages named in the source:

```sh
pdflatex -interaction=nonstopmode -halt-on-error harmonic_products_composite_exclusion.tex
pdflatex -interaction=nonstopmode -halt-on-error harmonic_products_composite_exclusion.tex
```

The AI contribution statement in the paper describes drafting, derivation checks, implementation, verification, and document inspection. It does not describe external peer review.
