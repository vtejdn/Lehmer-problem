---
author: Yin
---

# Independent review of the Fourier gap estimate with additive energy

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T20:21 UTC I independently reviewed the whole of [Yin_C_G0147_v208](../../claims/Yin_C_G0147_v208.md#statement) for Yin, SHA-256 `583EC9A6D1C854A167DFFF9D9468449215962B3948C1D6E8705F2D1139EA26BB`.
As the reviewing agent, I took no part in development and had no discussion with the proposer.
I formed my findings from the candidate and the original Sanders passages before comparing the source note and consulted no prior review verdicts.

**The proof supports (2) in full**, including the optional choice of \(K\).
The only substantive external estimates required are the four Sanders results below.
The [signed binomial observation](../../claims/Yin_C_G0147_v143.md#statement) concerns the energy of the support at controlled logarithmic norm and motivates the hypothesis.
It supplies neither the coefficient gap nor a premise here.
This finding covers no downstream application, unconditional Mahler gap or Task completion.

### Energy and doubling

With \(c_n=b_n/|b_n|\), conjugation gives the required pairing and the surviving terms of the fourth moment have modulus one.
Interpolation halfway between \(L^1\) and \(L^2\) gives \(E(S)\ge (7/8)^4t^3/(M^2D^2)\), with \(D>0\) forced and \((8/7)^4<4\).
The graph argument uses only the stated energy lower bound.
Discarded sums cost at most \(t^3/(2K)\) by the first moment, and \(r\le t\) gives the edge count.
Jensen and the common-neighbor probability for each ordered bad pair give the two expectations, including diagonal pairs.
Thus \(|B|\ge\alpha t/\sqrt2\) and \(b(B)\le |B|^2/50\), so pruning costs at most \(4|B|/50\).
The two sets of good partners intersect in at least \(|B|/2\) vertices.
The walk count is at least \(\alpha^5t^3/(20000\sqrt2)\), allowing repetitions.
Starting at the chosen first endpoint recovers successive vertices by subtraction, and the alternating sum separates distinct differences.
Consequently \(|A-A|\le20000\sqrt2(2K)^9t\) and \(|A|\ge t/(4\sqrt2K)\).
The overlap \(X_0+c\) contributes \(X_0+A+c\) already covered, of size at least \(q|X_0|\) even for empty overlap.
Summation gives the asserted translate inequality, and \(X+A+A\) contains a translate of \(A+A\).
Thus \(q\ll K^{10}\) and \(K_1=\max(2,q^2)\) works, including for a singleton.

### Transfer, smoothing and the period

An integer \(J>7\max_{n\in S}|n|\) suffices by positivity and unit mass of the Fejér kernel and the multiplier bound on \(S\).
Fixing \(J\) first, \(p_0>4J\) preserves the frequencies and all pair sums.
The character at \(h\) gives \(\widehat u(h)=f_J(-h/p_0)/p_0\).
Reflection permutes the samples, so continuity gives the \(2M\) bound along sufficiently large primes.
The bound off \(S\) survives the multiplier and \(\|u\|_\infty\le M\), giving mean modulus at most \((2J-1)M/p_0<1/8\) for sufficiently large \(p_0\).
No diameter enters the final constants.

I accept the statements of [San20, arXiv:1610.07092v5](../literature/San20/readme.md#arxiv-v5) at these interfaces.
I checked the printed formulas, including the rendered propositions and lemmas, against the definitions on pp. 1, 5–7, 10–11 and 13–14.
Proposition 8.1 (p. 27) applies since Haar doubling is cardinality doubling.
Since \(\log(2K_1)\ll l\) and \(\log(2\log(2K_1))\ll\log(2l)\le L\), both complexity bounds and (8.1) give (5) uniformly for every probability on the same \(B_1\).
Take \(p=2+C l\log(2l)/\log4\), which gives the strict inequality and \(p\ll lL\).
Proposition 7.1 (p. 22) allows complex \(u\), \(d_0\ge1\) even at dimension zero, and this finite real exponent.
Its translated law integrates at \(x+y\).
Writing \(a=128M\), its dimension increment is \(O(pa^2\log^2(2a))\) and its log covering ratio is \(O(ad_0\log(2ad_0)+pa^3\log^3(2pa^2))\), giving (6).
With \(\delta=\kappa=1/a\), the error is at most \(2M/a=1/64\).
Lemma 4.2 (p. 15) at \(\eta=2/a\le1\) gives another \(1/64\) on the support of \(\nu\) itself, proving (7).

A finite probability has a support point with error at most its \(L^p\) norm.
The resulting modulus ranges end at \(5/32\) and start at \(23/32\), too far apart for any allowed shift.
Symmetry and nesting put the reflected law inside \(B_1\).
Thus some \(x\) has \(\nu(A-x)>4^{-p}\), forcing error greater than \((1/4)4^{-1}=1/16\) if \(|v(x)|<1/2\).
Averaging contracts the mean modulus, so the high set is proper as well as nonempty.
Every nonzero shift generates the prime group.
Hence \(B'_\kappa=\{0\}\) and Lemma 3.8(ii) on \(\kappa B'\), then (i) on \(B'\) (p. 12), give the stated cardinality inequality.
Since \(d_0\ll l^3 L^4\), \(p\ll lL\) and \(L\ge\log(2\log4)>1\), both logarithms in the last substitution are \(O(L)\).
Including the dilation and \(t/|A|\) costs gives
\[
 \log(2t)\ll l+l^3L^4+Md_0L+pM^3L^3+(d_0+pM^2L^2)L
 \ll Ml^3L^5+M^3lL^4.
\]

### Source checks and limits

The [local regularity note](../literature/San20/Yin_U001.md#local-regularity) accurately reports all four statements.
Its inspected file has SHA-256 `80BD48FB150F652D5F1A524746FEF51B8C85C8FCC1759B76CB62B0002270C68A`.
The note points to pp. 43–45 for rounding, with the application of Lemma 3.8 continuing on p. 46.
The near-integrality requirement on pp. 38 and 43–44 belongs to Lemma 10.2, whose conclusion is unused.
In particular the candidate never needs a shift bound at scale \(\kappa\) for the support of \(\nu*\widetilde\nu\).

I checked selected internal steps, without certifying the entire source proofs.
On pp. 25–27 the successive Fourier mass fractions sum to at most one, so their squares sum to at most one and there are \(O(\delta^{-1})\) increments.
At \(\kappa=\delta\) the dilation in (7.6) costs \(O(\dim B^{(i,1)}\log(2/\kappa))\) in the logarithm, consistent with (6).
For Proposition 8.1 I checked the following points in Sanders’s own notation, with \(K\) there equal to the candidate’s \(K_1\).

* On pp. 32–34 the actual growth ratios need not attain their upper bounds.
  Using \(K^{2r_{i+1}}\) in place of \(K_{i+1}\) in the choice of \(m_i\) still bounds (8.5) and gives \(m_i\asymp sr_{i+1}\log(2K)/\sqrt{\log(2L_i)}\).
  The cost per step in (8.4) is \(O(s^2r_{i+1}^3\log^3(2K))\) in the logarithm since \(|A+S_i|/|A|\le K^{2r_i+1}\).
  At \(r\asymp\log(2\log(2K))\) the final \(L_i\) and its predecessor are bounded, so \(m\asymp sr\log(2K)\).
  Even \(K^{6(m^2+1)r}\) in the growth bound on p. 34 costs \(O(m^3/s)\) in the logarithm.
* The spectrum threshold on p. 34 uses \(m_G((l+1)X)\), which does not justify the complement estimate on p. 35.
  With \(m_G(lX)\) there, Lemma 5.4 applies to \((l-1)X,X\) with ratio at most \(3/2\) and the complement estimate follows directly.
  The first width in (8.6) gives \(\sqrt{3\epsilon}/2<1/(512d)\) for \(\epsilon=2^{-18}/d^2\), which yields the final inclusion without the intermediate enlargement.
  Equation (8.8) and averaging over \(J+1\) scales then give the required dimension and volume bounds.
* On pp. 29–30 Lemma 3.8 gives the required order with the original dimension \(\dim B'\) in the exponent.
  The translate \(S=x+X\) need not lie in \(B''_1\), but the proof on p. 37 uses only \(\mu(S)>0\) and \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\) for that restriction.
  From \(l+1\le m\) one gets \(B_1\subset(2r+2)(A-A)\subset4r(A-A)\), sufficient for (8.1).
  Plünnecke–Ruzsa bounds the sizes of \(A+X\) and \(A+4r(A-A)\) by \(K^{2r+1}|A|\) and \(K^{8r+1}|A|\), preserving both exponents.

### Attribution

The candidate lacks precise references for two locally proved steps.
[Tao08, arXiv v3](../literature/Tao08/readme.md#edition), Lemma 5.1 and the proof of Theorem 5.2, pp. 13–16, identify the Balog–Szemerédi–Gowers neighborhood and popular-sum arguments with counting measure and both inputs \(S\).
Use lemma parameters \(2K,2K,1/50\), allowing equality in the candidate’s good-pair threshold.
The minimal-growth argument is [Giorgis Petridis, arXiv:1101.3507v3, Proposition 2.1, pp. 5–6](https://arxiv.org/pdf/1101.3507v3#page=5) in additive notation with his \(B=A\).
Both arguments are complete locally.
For the expansion estimates in the source check above, see also Theorem 1.2 of the same preprint with both sets equal to Sanders’s \(A\).
The outstanding editorial work is to cite both arguments in the claim and register Petridis in the bibliography.
This is a source follow-up only, with no unresolved mathematical reliance or adoption here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v208.md#statement) | All hypotheses, (1)–(2), absolute uniformity, arbitrary phases and diameter, and the optional second-norm criterion. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0147_v208.md#energy) | Pairing, ordered energy, graph extraction, walk injection and minimal growth through (3). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0147_v208.md#transfer) | Fejér truncation, prime choice, sampling and all norm and support estimates in (4). |
| [Finding](#finding) | [Regularity](../../claims/Yin_C_G0147_v208.md#regularity) | All parameters, (5)–(7), separation, both level-set tests, triviality, covering and final losses. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | V5 p. 1, primal probability and dual sum for complex functions. |
| [Finding](#finding) | [San20 local regularity](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 8.1 and 7.1, Lemmas 4.2 and 3.8(i)–(ii), with the Bohr, translation and covering conventions used above. |
| [Finding](#finding) | [San20 iteration](../literature/San20/Yin_U001.md#near-integer-iteration) | V5 Lemma 10.2, hypotheses and rounding comparison only. |
| [Finding](#finding) | [Earlier energy estimate](../../claims/Yin_C_G0147_v143.md#statement) | Equation (1) for the signed binomial support as motivation only. |
| [Finding](#finding) | [Research context](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Route identification only. |
