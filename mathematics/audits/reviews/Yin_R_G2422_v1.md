---
author: Yin
---

# Independent review of the sharp sum of rational return degrees

## Finding

At 2026-12-27T23:30 UTC a Codex agent acting for Sheng Yin independently reviewed the entire working candidate [C345 v1017](../../claims/Yin_C_G0345_v1017.md#statement).
The SHA-256 of the full file was `65BE2022C971D1AB1874F88DFFFFBDD5A5F0EB4524E1098C001C357CB1ED183D`.
The reviewer worked in a separate context and took no part in developing the proof.
The initial findings came from the fixed candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the input decisions of C345 v1010, C933 v35 and C231 v1, the norm passage following the history in C231, the cited norm review and the retained source evidence.
No proposer discussion, defense or earlier verdict supplied a step of this review.

I find no gap in the three inequalities, the stated equality examples or the uniform implication for shrinking strict records.
The review covers the intermediate claim at the given hash.
It gives no Task verdict and uses no conclusion of the separate review of C345 v1016.

### Adjusted degrees and the integer representatives

The field equality gives a polynomial representative for every target since \(\mathbb Q[x]=\mathbb Q(x)\).
Both minima exist by discreteness, and all witnesses are finite and nonzero at \(x\).
The choice \(R_0=1\) gives both zero minima and \(u_0=0\).
For \(A_j=R_j^q/Z^j\), the map \(Z/R_j\) has adjusted function \(1/A_j\) at \(q-j\) for \(j>0\).
The transformation is involutive, so the two adjusted minima agree.
For \(i+j=k+bq\), the witness \(R_iR_j/Z^b\) has adjusted function \(A_iA_j\).
Cancellation can only lower the degree of the product presentation, giving (2) by summation over \(i\).

For adjusted minimizers put \(F=R_iR_j/(Z^bR_k)\).
Then \(F(x)=1\), \(F^q=A_iA_j/A_k\) and \(q\operatorname{ord}_0 F=u_k-u_i-u_j\).
A mismatch makes the difference of the reduced numerator and denominator a nonzero polynomial vanishing at \(x\).
Its degree is at most \(\deg F\), so \(qD\le q\deg F=\deg F^q\le q(e_i+e_j+e_k)\).
Coprimality survives taking powers, and repeated indices and \(k=0\) cause no exception.
This proves the required lifting observation directly.
Equality of the representatives alone imposes no rational function identity in this argument.

### The two counts for odd order

If \(e_k\ge D/2\), summing the triangle inequality gives \(S\ge qD/4\ge DB_q/q\).
For even \(q\), the representative at \(q/2\) is nonzero and twice it differs from \(u_0\), so (3) forces this case even for \(q=2\).
In the remaining case \(q=2t+1\) and every \(e_i<D/2\).
Then \(e_i+e_{q-i}=2e_i<D\) forces opposite representatives to sum to zero by (3).
There are exactly \(t\) negative representatives, whose degrees sum to \(S/2\) by symmetry.

For maximal \(u_k\), put \(a=e_k\) and pair \(i\) with \(k-i\) modulo \(q\).
Every negative representative gives a strict mismatch since its partner is at most \(u_k\).
The mismatch count \(b\) counts each affected index once, including a possible fixed point of the involution.
The sum of the two degree terms over all indices is \(2S\).
By (3) every mismatch contributes at least \(D-a\), and by (2) each of the \(q-b\) equalities contributes at least \(a\).
For \(b\ge t+1\) the resulting lower bound for \(2S\) exceeds \(qD/2\) by \((b-q/2)(D-2a)>0\).
For \(b=t\) the mismatch set consists precisely of the negative representatives.
Both classes are invariant because the test is symmetric in the partners.
Each class therefore contributes twice its own degree sum, namely \(S\), including any fixed point with both degree terms.
This yields \(S\ge t(D-a)\) and \(S\ge(t+1)a\).
Weighting by \(t+1\) and \(t\) cancels \(a\) and gives \(qS\ge t(t+1)D=B_qD\).

### Ordinary minima and the even degree restriction

Using an ordinary minimizer gives \(e_j\le n_j+j/q\), whose total loss is \((q-1)/2\).
For (4), at every point of the projective line the pole contribution divided by \(q\) is the positive part of \(-\operatorname{ord}R+(j/q)\operatorname{ord}Z\).
The expression inside the positive part has integral intercept and slope \(0\) or \(\pm1\) in the parameter \(j/q\), so there is no interior change of sign on the unit interval.
The finite sum over possible poles includes infinity and interpolates between \(\deg R\) and \(\deg(R/Z)=\deg(Z/R)\).
This also applies to constant witnesses.

If \(e_k>D/2\), every pair with sum \(k\) has capped sum at least \(D/2\).
Indeed a capped term alone suffices, and two unchanged terms sum to at least \(e_k\).
Hence \(2\sum c_i\ge qD/2\), while with no change the original estimate applies.
For \(a=n_j,\ b=n_{q-j}\), multiplication by \(Z\) after inversion gives \(\lvert a-b\rvert\le1\).
If the degrees differ, transforming a smaller minimizer realizes the larger minimum since the degree increases by at most one.
Writing the resulting witnesses in order \(j,q-j\) gives \(2c_j\le a+b+(1-2j/q)(a-b)\), with error at most \(\lvert1-2j/q\rvert\).
For equal degrees at least \(D/2\), the cap suffices.
For equal degrees \(a<D/2\) and even \(D\), the numerator of \(RS-Z\) before cancellation has degree at most \(2a+1\le D-1\) and vanishes at \(x\).
Thus \(RS=Z\) identically and (4) gives \(e_j\le a\).
At a self-complementary index one could take \(S=R\), so this last case would imply \(R^2=Z\), impossible by order at zero.
Summing over nonzero indices counts each ordinary minimum twice and gives the loss \(E_q\) after division by two.

### Sharpness and its range

For \(D=qb-1\) a rational factorization of \(Z^D-2\) would give monic integral factors of positive degree.
Indeed, clearing denominators and removing contents gives primitive factors whose product stays primitive by reduction modulo each prime, forcing the rational scalar to be a sign and the leading coefficients to be units.
Modulo two both monic factors would be positive powers of \(Z\), making their constant product divisible by four.
This directly verifies irreducibility for every indicated \(b\ge2\).
Since \(x^b=2\alpha\), both fields have degree \(D\).
The maps \(Z^{bi}/2^i\) and \(2^i/Z^{bi-1}\) give complementary values and reciprocal adjusted functions of degree \(iD\).
Counting the midpoint once for even \(q\), the sum of \(\min(j,q-j)\) is \(t^2\) for \(q=2t\) and \(t(t+1)\) for \(q=2t+1\).
The upper bounds sum to the proved lower bound, forcing each adjusted minimum.

For odd \(q=2t+1\) and odd \(b\), the degree is even and the ordinary upper bounds sum to \(\sum_{i=1}^t(2bi-1)=bt(t+1)-t=DB_q/q-t^2/q\).
Pairing the terms of \(E_q\) gives \(t-t(t+1)/q=t^2/q\), so these ordinary minima are attained as well.
At every fixed \(q\), applying the product degree bound to \(R_j^q=A_jZ^j\) for adjusted minimizers gives \(n_j\le e_j+j/q\).
Thus the same family also forces the leading coefficient for unrestricted ordinary degrees as \(b\) grows.
The exact even-degree equality assertion concerns odd \(q\).
All \(D\) conjugates of \(\alpha\) have modulus \(2^{1/D}\), so the total natural logarithmic measure of \(\alpha\) is \(\log 2\).
This family gives no sharpness conclusion along shrinking records.

### Strict records and source scope

For a fixed degree bound the coefficient estimate \(2\binom ji\) at the ceiling \(\log 2\) leaves finitely many integer polynomials, so positive record measures going to zero require \(d\to\infty\).
Strict decrease excludes a zero root and any factorization with a positive-measure factor of smaller degree by additivity and nonnegativity.
Below \(\log 2\) the absolute constant term is one by the root product.
The root is a nontorsion algebraic unit since the monic irreducible polynomial has positive measure.
For \(\mu<\log\theta_0\), Smyth's theorem applies because the root differs from zero and one and the multiplicative measure is \(e^\mu<\theta_0\).
Reciprocity pairs roots without fixed points since neither sign of one occurs, giving even \(d\).

For any \(q\ge2\) set \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^q)\), \(\gamma=N_{K/L}\alpha\) and \(f=[L:\mathbb Q(\gamma)]\).
The extensions of each embedding of \(L\) give the same modulus for \(\alpha\), say \(r\).
Their contribution is \([K:L]\log^+r=\log^+(r^{[K:L]})\), precisely the contribution of the corresponding image of \(\gamma\).
The norm is integral and each conjugate of \(\gamma\) occurs \(f\) times in this product over embeddings of \(L\).
Thus \(m(\gamma)=\mu/f>0\), and a proper subfield would give degree at most \(d-1\) and measure at most \(\mu\), contradicting strict decrease even for \(f=1\).
This verifies the pointwise field equality for every \(q\) with a common threshold.
Only the strict record conventions and the power field assertion of C345 v1010 enter here.
Since \(B_q/q\ge(q-1)/4\) and \(E_q\le(q-1)/2\), the mean of the minima is at least \(D/4-1/2\).
Any proposed simultaneous witnesses have at least this mean, incompatible with \((1/4-\epsilon)D\) once \(D>1/(2\epsilon)\), even if \(q\) varies with the record.
The corollary supplies no such witnesses.

I checked the retained source identifications and applicability for the root formula, the strict reciprocal threshold and the two elementary factorization facts.
The source evidence covers these uses, including the distinction between total measure and height.
I relied on the local inspections for the external statements and did not re-audit the original publications.
The cited self-review in R515 supplies context for the norm calculation checked here.
The counting theorem of v1016 and the other results of v1010 lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1017 statement](../../claims/Yin_C_G0345_v1017.md#statement) | I checked the field hypothesis, both minima, all three bounds and the sharpness quantifiers. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0345_v1017.md#origin) | The earlier threshold count supplies context only. |
| [Finding](#finding) | [Adjusted degrees](../../claims/Yin_C_G0345_v1017.md#metric) | I checked the complementary map, cyclic product, summation and mismatch implication in (2) and (3). |
| [Finding](#finding) | [Extreme representative](../../claims/Yin_C_G0345_v1017.md#odd) | I checked both parities, the mismatch count, invariant classes and weighted estimate. |
| [Finding](#finding) | [Ordinary degrees](../../claims/Yin_C_G0345_v1017.md#ordinary) | I checked pole interpolation, truncation, complementary minima and the strict degree test for even degree. |
| [Finding](#finding) | [Binomial family](../../claims/Yin_C_G0345_v1017.md#sharp) | I checked the degrees, witnesses, exact sums, parity and total measure. |
| [Finding](#finding) | [Record corollary](../../claims/Yin_C_G0345_v1017.md#records) | I checked the uniform mean and the consequent obstruction for a shrinking subsequence. |
| [Finding](#finding) | [C345 v1016 lifting](../../claims/Yin_C_G0345_v1016.md#lift) | I verified the signed product identity and order test directly with the actual degrees. |
| [Finding](#finding) | [C345 v1016 binomial](../../claims/Yin_C_G0345_v1016.md#equality) | I checked only the irreducibility argument for the binomial used here. |
| [Finding](#finding) | [C345 v1010 conventions](../../claims/Yin_C_G0345_v1010.md#statement) | I checked the strict record definition, root and total logarithmic normalization. |
| [Finding](#finding) | [C345 v1010 power fields](../../claims/Yin_C_G0345_v1010.md#images) | I checked the original even degree, divergence and simultaneous field equality. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded degree finiteness, the unit and reciprocity arguments and strict exclusion of degree loss. |
| [Finding](#finding) | [C231 v1 statement](../../claims/Yin_C_G0231_v1.md#statement) | I checked the degree and measure formulas in part D for a degree-lowering power. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the single descent step in (17) and (18), including embedding multiplicities. |
| [Finding](#finding) | [R515 v1 norm evidence](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the context of the cited self-review for the norm product only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded one-variable root formula and natural logarithm for the cited preprint. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, additivity and total measure convention for a minimal polynomial. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the recorded theorem on printed page 169 to the strict threshold and excluded roots. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pages 169–175 and the unused coefficient endpoint. |
| [Finding](#finding) | [Smy71 U001 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the endpoint qualification leaves the main theorem applicable. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the attribution to Lemma III.6.11 for clearing denominators over the integers. |
| [Finding](#finding) | [Hun74 Eisenstein criterion](../literature/Hun74/readme.md#eisenstein) | I checked the hypotheses of Theorem III.6.15 at the prime two for the binomial. |
