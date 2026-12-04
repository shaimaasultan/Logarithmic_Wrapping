# Finite Harmonic Products and Composite Exclusion

**Author: shaimaa said soltan. Written and reviewed by GPT (OpenAI), at the author's request.**

This companion paper gives a self-contained derivation of finite reciprocal products, forward composite generation through `f(T,n) = T(n-2)`, normalized powers of two, and prime and twin-prime count encodings. It includes the cutoff-26 example, the connection to principal complex powers, proofs, and the implementation as an appendix.

**Parity convention:** P counts odd primes; C counts only odd composites, with c > 1, c < 2M, c = 1 modulo 2, and c composite. The termwise counts use the inclusive upper bound c <= t. Even(M) = E_M handles the other parity: the prime 2 and all even composites through 2M. Every even integer greater than 2 is composite. Odd1 and Odd2 normalize the same odd denominators; they are not disjoint integer classes. The integer 1 is neither prime nor composite. Thus the termwise composite count remains zero through denominator 8 and first increases at 9.

| Denominator group | Examples | Treatment |
|---|---|---|
| Even integers | 2, 4, 6, 8, ... | Even product E_M |
| Odd primes | 3, 5, 7, 11, ... | Prime product and count P_M |
| Odd composites | 9, 15, 21, 25, ... | Composite product and count C_M |

- [Paper PDF](harmonic_products_composite_exclusion.pdf)
- [Editable LaTeX source](harmonic_products_composite_exclusion.tex)
- [Exact-arithmetic implementation](harmonic_bridge.py)
- [Independent verification](verify_harmonic_bridge.py)
- [Recorded verification results](verification_results.json)

The paper includes the original GeoGebra screenshots from pages 7 and 8 of the author's *On Harmonic Series* manuscript as supporting examples. They show the normalized product 4096 and the alternate normalization 4096/13. The screenshots were extracted unchanged from the source PDF; their captions explain the endpoint convention and their correspondence with the proved identities. An additional author-supplied image illustrates the prime/composite parameters for harmonic denominators 1 through 8. All three image files are in [figures](figures/) and are required when compiling the LaTeX source.

Sections 2.1–2.2 define inclusive termwise counts, tabulate the first nine denominators, and derive the extraction of 1/sqrt(2) = sin(45 degrees). The corrected reindexing starts at -1 with denominator j+2 and shifted count subscripts, preserving every finite harmonic partial sum. The image is retained unchanged; its caption clarifies that harmonic denominators start at 1. The extraction preserves divergence in the infinite limit.

Beside the termwise image, a boxed identity also displays H_L = (1/2) times the sum of 2^(P_N+C_N) / (2^(r_N-1) N), with r_N = floor((N-1)/2) = P_N+C_N. The separate count R_N = r_N+1 includes the integer 1, giving P_N+C_N+1 = R_N. The inner summands are exactly 2/N.

The same explanation now shows that the multiplication chain begins with (1-1/2) = 1/2. In the inclusive count convention, 1/N = (1/2) [2^(P_N+C_N+1) / (2^(R_N-1) N)]: the numerator exponent exceeds the denominator exponent by one, while the +1 in P_N+C_N+1 = R_N counts the integer 1. The original chain formula applies for N >= 2; the normalized count identity also covers N = 1.

Section 8 compares the author's multiplication chain with reciprocal prime factors in the Euler product for the Riemann zeta function. It includes two operation tables, the finite cancellation identity E_N(s) = K_N(s)/A_N(s) with K_N including both parities of composites, the relation to the paper's even and odd products, the cutoff-26 example, and the removal of prime multiples from an existing series. The Euler product converges to zeta(s) for Re(s) > 1; finite prime products at s = 1 diverge in the limit. The standard Euler-product and odd-series identities are cited to [NIST DLMF Section 25.2](https://dlmf.nist.gov/25.2).

Sections 4.1–4.3 give the general multiplication formulas for the odd-prime factors, distinct odd-composite factors, Odd1, and Odd2. They derive the source's equations (2.1.6.1)–(2.1.6.2), the count P + C + 1 = N/2, and the powers-of-two identities (2.1.7)–(2.1.8), with explicit cutoff and list indices.

The finite identities encode classification after composite exclusion. They do not remove the need to classify composites or prove that infinitely many twin primes exist. The source manuscript *On Harmonic Series* is credited in the paper; its original personal contact details are not reproduced.

Python 3.10 or later, standard library only:

```sh
python harmonic_bridge.py --cutoff 26 --center 12
python verify_harmonic_bridge.py
```

At cutoff 26 the implementation reports 8 odd primes, 4 distinct odd composites, and normalized product 4096. At center 12, the endpoints (11, 13) have binary ratio 4.

The supplied verification run passed **11,605 checks**, including partition comparisons through cutoff 2,000, twin centers through 2,000, exact product identities at 100 even cutoffs, the source's general products and equations (2.1.6)–(2.1.8), termwise counts through denominator 200, 100 reindexed finite harmonic partial sums, and finite Euler-product checks at exponents 1, 2, and 3.

Build with a LaTeX distribution providing the packages named in the source:

```sh
pdflatex -interaction=nonstopmode -halt-on-error harmonic_products_composite_exclusion.tex
pdflatex -interaction=nonstopmode -halt-on-error harmonic_products_composite_exclusion.tex
```

The AI contribution statement in the paper describes drafting, derivation checks, implementation, verification, and document inspection. It does not describe external peer review.
