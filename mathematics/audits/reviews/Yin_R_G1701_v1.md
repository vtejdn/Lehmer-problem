---
author: Yin
---

# Independent whole-proof review of Euler indices in prescribed classes, C0917 v112

## Finding

**I recommend acceptance of both parts of the [statement](../../claims/Yin_C_G0917_v112.md#statement), including the prime-cover consequence, under their respective hypotheses.**
I found no mathematical gap or unresolved necessary premise.
This finding makes no adoption or Task decision.

At 2026-12-13T09:04 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and checking scope without proposer discussion, defense or earlier verdict on it.
I checked the statement, proof and required mathematical inputs and formed my findings before consulting the prior project reviews cited below.
I inspected all 207 lines of `mathematics/claims/Yin_C_G0917_v112.md`, 11,844 bytes, SHA-256 `680E79E2B4DC8AF89EAF14BB5DEC5A49D61C080225F14AF3FF0ECD80713411D3`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate separately.

### Products, signs and divisor sums

Each \(F_k\) is integral by symmetry in the conjugates and has constant one and degree \(d\) since all bases are nonzero.
The root formula gives \(m(F_k)=k\mu\) with every occurrence retained.
If all conjugates had modulus at most one, the coefficients of every \(F_k\) would be bounded by the same binomial coefficients.
Only finitely many polynomials \(F_k\) would be possible, forcing repetition among the powers of \(\alpha\) and contradicting nontorsion.
Every \(\ell\mid R_0\) divides \(j\), so the signed substitution exponents in (1) are integers even when \(j\) has repeated prime factors.
All substituted cyclotomic factors have measure zero.
Summing the \(D\) layer measures with absolute and signed multiplicities gives respectively \(M_j\) and \(j\mu\prod_{q\in\mathcal Q}(1-1/q)>0\).
Thus the complete \(U,W\) are distinct integral polynomials with constant one, including when there are common factors.

At each order the negative of the next residual coefficient gives the unique integer Euler exponent by [v22](../../claims/Yin_C_G0917_v22.md#euler).
Negative binomial powers preserve integrality and only finitely many terms enter each order.
For \(A/B\) the list is finite since the normalized cyclotomic factor of order \(r\) equals \(\prod_{i\mid r}(1-z^i)^{\mu_{\rm M}(r/i)}\), by inversion of the factorization of \(1-z^r\).
Comparing the two negative logarithmic derivatives of \(F_1\) gives \(t_k=\sum_{i\mid k}i f_i\).
In the negative logarithm of \(S_j^{1/j}\) the coefficient at \(n\) is
\[
 \frac1{jn}\sum_{\ell\mid R_0}\mu_{\rm M}(\ell)t_{jn/\ell}
 =\sum_{v\mid jn}\frac{f_{jn/v}}v\sum_{\ell\mid(v,R_0)}\mu_{\rm M}(\ell)
 =\sum_{\substack{v\mid n\\(v,R_0)=1}}\frac{f_{jn/v}}v .
\]
Indeed \(v=jn/i\), and a surviving \(v\) is coprime to \(j\).
The correction contributes \(+\sum_{\ell\mid(n,R_0)}\mu_{\rm M}(\ell)(Jc)_{n/\ell}/\ell\), giving the same restriction on the harmonic divisor of \(Jc\).
This checks (8) and the specialization of [v111 (7)](../../claims/Yin_C_G0917_v111.md#identity) with \(h=1,\ b=j\).
The list \(f_{jn}+c_n\) is integral, while the actual Euler exponents of \(U/W\) are \(jK_{\mathcal Q}(f^{(j)}+c)\) with \(f^{(j)}_n=f_{jn}\).
No divisibility of those exponents by \(j\) is required.

### The first coefficient in (7)

I checked the extension beyond the integral polynomial lists of [v96](../../claims/Yin_C_G0917_v96.md#ranks).
For \(x=1/\gamma\) and \(J_0(w)=(1+w)/(1-w)\), the unweighted derivative term \(z/(z-x)\) on the circle is
\((1-J_0(z/x))/2\) for \(|x|\ge1\) and \((1+\overline{J_0(\bar xz)})/2\) for \(|x|<1\), almost everywhere.
As in [v79](../../claims/Yin_C_G0917_v79.md#actual) and [v94](../../claims/Yin_C_G0917_v94.md#green), separating the two signs and the two ranges gives four analytic sums before outside signs and conjugation, plus the absolute constant group.
These functions \(Z_l\) have nonnegative real parts and nonnegative center values summing to
\((V_G+|\sum_i a_i|)/(2t)\le V_G/t\).
Cauchy–Schwarz gives
\[
 \max(1,|R_G/t|)^2\le 1+5\sum_l |Z_l|^2
                         \le\prod_l |1+\sqrt5 Z_l|^2 .
\]
Each rational factor on the right before taking modulus has no disk zero or pole.
Centered Jensen on its numerator and denominator and concavity over five groups give the asserted \(5\log(1+V_G/(\sqrt5 t))\le\sqrt5 V_G/t\).
This needs real weights but no conjugate partners.

Even at coincident bases the logarithmic derivative has at most simple poles.
One constant-one linear factor per distinct actual finite pole gives a denominator \(E\) of measure at most \(M_G\).
Since \(R_G=hc z^h+O(z^{h+1})\), the polynomial \(ER_G/(tz^h)\) has nonzero center value \(hc/t\).
Its log mean is at most \(M_G+\sqrt5 V_G/t\) and at least \(\log(h|c|/t)\).
Thus \(t=\sqrt5 V_G>0\) gives exactly (7), with the depths counted without weights.

### Multiples and the uniform lower bound

For (3) the sign split puts \(-f_{jn}\) copies of \(1-z^n\) in \(A\) when \(f_{jn}<0\) and \(f_{jn}\) in \(B\) when \(f_{jn}>0\), for \(n<N\).
Consequently \(\deg A+\deg B=B_j(N)\) before cancellation.
In each substituted layer the factor \(\ell\) in the degrees cancels \(1/\ell\) in the absolute weights after taking the root.
The complete weighted degree is \(V=D(d/j+B_j(N))\), while the unweighted depth is \(M_j\).
Formula (8) vanishes through \(N-1\), hence the normalized germ agrees with one modulo \(z^N\), including the empty prefix at \(N=1\).

In [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) take \(X=U,\ Y=W,\ b=j\) and approximating polynomials both one, so the approximant costs are zero.
I checked the arithmetic step with [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy).
Removal of a common integral factor of constant one preserves the quotient and its reflection and can only decrease each measure and degree.
The reduced pair has nonzero integer resultant, so its weighted log resultant is nonnegative.
At length \(k=\max(1,\lceil V\rceil)\) the reduced weighted degree divided by \(2k\) is at most \(1/2\).
The resulting lower bound for \(\log\rho_k\) is \((t-m(W)/j)/2\), where \(t=j^{-1}\int\log^+|U/W|\,d\nu\).
Combining this with the reflected upper estimate leaves \(3M_j/j\) as an upper bound for the measure terms in \(t\).
Integrating \(\log|U-W|\le\log 2+\log|W|+\log^+|U/W|\) adds \((\log 2+m(W))/j\) in passing to the difference.
Thus for \(x=V/N\),
\[
 \frac{m(U-W)}j\le
 \log 2+2\sqrt2+\frac{\log 2+4M_0}{j}
       +8x\big(1+M_0+5\log(1+x)\big).
\]
This proves (3) with the claimed dependence.

The first infimum in [v111 (5)](../../claims/Yin_C_G0917_v111.md#data) covers these input-dependent corrections with all the substitutions retained.
Here \(R_0\le j=b\) gives \(A_0=1\), \(\min\mathcal L=\min\mathcal Q\to\infty\), \(j\to\infty\) and the same fixed \(M_0<(\log 2)/8\) bounds the full depth.
I checked the [difference argument](../../claims/Yin_C_G0917_v111.md#radial) at this specialization.

* The conjugation-invariant exterior list has weights \(\mu_{\rm M}(\ell)/j\).
  For each negatively signed base, its \(q\)-th power occurs with positive sign at \(\ell/q\) for any prime \(q\mid\ell\), and \(\sum_{q\in\mathcal Q}\log q=\log R_0\le\log j\).
  Positive signed depth leaves an exterior base with nonzero net multiplicity even with collisions.
  Thus \(\sum_{n\ge1}n r_n z^n\) for the exterior correction of v111 has a pole inside the disk, since the reflected bases contribute poles outside.
  The sequence \(r_n\) is unbounded, while the boundary logarithm has bounded Fourier coefficients for each input.
  Finite support of \(a_n=f_{jn}+c_n\) would bound \(Ja\) and \(K_{\mathcal Q}Ja\), contradicting [v111 (7)](../../claims/Yin_C_G0917_v111.md#identity).
* Suppose \(m(U-W)/j\) stays bounded and let \(r\) be the \(T\)-th occupied index of \(a\).
  The actual quotient has at most \(TD\) occupied indices through \(r\) by the dilations in \(jK_{\mathcal Q}a\).
  Since \(D\le j^{\log 2/\log\min\mathcal Q}=j^{o(1)}\), [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) gives \(h_{1/r}(U,W)/j\ll m(U-W)/j+(1+M_0)(1+TD)^2/j\).
  The last term tends to zero for fixed \(T\), so [v26 (2)–(3)](../../claims/Yin_C_G0917_v26.md#reflection) supplies one real even interpolant for \(K_{\mathcal Q}Ja-r_\bullet\) through \(2r\) with an eventual variation bound independent of \(T\).
  The [omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) start at \(\min\mathcal Q>2\) eventually and cost at most a constant times the earlier absolute mass divided by \(\sqrt{\min\mathcal Q}\).
  Removing earlier columns costs at most a constant times that same mass.
  In [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff) the pole-clearing multiplier has constant one and the derivative weight at \(r\) is one, so the first remaining coefficient is bounded in terms of the earlier mass and the fixed variation bound.
  This step uses no common power condition.
* Induction bounds that mass at each fixed rank, making the omitted cost \(o_T(1)\).
  Adding back the missing harmonics to the interpolant before column removal gives a single real even measure for \(Ja-r_\bullet\) with a bound independent of \(T\), with a threshold allowed to depend on \(T\).
  Hence [v110 (2)](../../claims/Yin_C_G0917_v110.md#single) bounds mass through \(r\) by a single \(K\), since \(2r-2Ar/\log j\ge r\) eventually.
  Choosing \(T>K\) contradicts integrality.
  The separate octave estimate of v110 is unnecessary here.

It follows that \(V/N\to\infty\) for every sequence of positive integer cutoffs, since a bounded subsequence would bound (3).
At an occupied \(n\), erasing exactly the earlier terms leaves only the divisor one at order \(n\) in (8).
Exponentiation gives first coefficient \(-f_{jn}\).
Thus (7) bounds the increment \(n|f_{jn}|\) by \(\sqrt5 e^{1+M_0}D(d/j+B_j(n))\).
With \(N=\lfloor cd/j\rfloor+1\), the strict cutoff \(n<N\) includes equality at \(jn=cd\).
At most \(T\) occupied indices would imply
\[
 V/N < (D/c)(1+\sqrt5 e^{1+M_0}D)^T ,
\]
including the case of an empty prefix.
For bounded \(D\) and fixed \(c>0,T\) this contradicts divergence on any such subsequence, proving (4).
No uniformity in a growing rank or full degree of powers enters this part.

### Exact valuations, the first term and the pole

For \(m=jn\), each specified valuation is \(v_p(j)+v_p(n)\).
Thus \(m_{\mathcal P}=j\) forces \(j\mid m\) and is equivalent to that divisibility together with \((n,R)=1\), including valuation zero at every added prime.
The projection preserves positions in the cofactor list.
The logarithms of \((U/W)^{1/j}\) and \(Z\) differ only by substituted terms with \(\ell>1\), all killed by this projection.
For example at \(j=2,\ A=1-z,\ B=1\) the former germ has the extra factor \((1-z^2)^{-1/2}\).
Expanding \(K_{\mathcal P}J\) leaves \(1/\ell\) precisely at harmonic divisors coprime to \(R\).
For \(n\) coprime to \(R\) all divisors and cofactors survive, while otherwise every allowed divisor leaves a cofactor sharing a prime with \(R\).
This gives (9) on both sets of positions.

The multiplier of \(\Delta_\zeta\) is \(h_\zeta(n)\), vanishing exactly at the discarded indices.
For any primitive choices the subset products \(\eta_S=\prod_{p\in S}\zeta_p\) are distinct, since taking the \(R/p\)-th power detects membership of \(p\).
Write \(b_*=\beta^j\) for a base of largest modulus in \(F_j\).
Its modulus exceeds one, and every layer with \(\ell>1\) has strictly smaller maximum even after rotation.
If \(\eta_S\gamma^j=b_*\) for a conjugate \(\gamma\), then \(\gamma^{jR}=\beta^{jR}\).
Full degree at \(jR\) separates the \(d\) embedding values, so \(\gamma=\beta\) and \(S\) is empty.
Torsion corrections have poles of their logarithmic derivatives only on the circle.
At \(x=1/b_*\) the sole singular term of \(z(d/dz)\Delta_\zeta\log Z\) is \(z/(j(z-x))\), of residue \(x/j\).
This verifies the adaptation of [C0147 v181](../../claims/Yin_C_G0147_v181.md#coverage) with the largest layer and additional primes.

Full degree merely at \(j\) would be insufficient in general.
For example, let \(\delta=(1+\sqrt5)/2,\ \alpha^2=\delta\).
The norm of \(\delta\) is \(-1\), so it is no square in its quadratic field and \(\alpha\) has minimum \(X^4-X^2-1\).
This gives a nontorsion unit of degree four, and \(\alpha^6=2\delta+1\) together with \(\alpha=\alpha^3/\delta\) gives \(\mathbb Q(\alpha^3)=\mathbb Q(\alpha)\).
Yet \(F_1=1-z^2-z^4\) has only even Euler indices by uniqueness.
For \(j=3,\ \mathcal P=\{2,3\},\ A=B=1\) the projected list is zero.
The stated all-power hypothesis excludes this case.

In (9), \(2^k\le\ell<2^{k+1}\) places distinct cofactors in \((n/2^{k+1},n/2^k]\).
A common octave bound \(B_*\) would imply \(|Y_n|\le B_*\sum_{k\ge0}2^{-k}=2B_*\).
Then the derivative coefficients \(-n h_\zeta(n)Y_n\) have modulus at most \(2nLB_*\).
For the fixed input this gives a holomorphic continuation throughout the disk, impossible for the rational derivative with the pole just proved.
The octave masses are therefore unbounded, in particular \(H<\infty\), for every allowed correction.
There is no small-measure condition here.

### Phases, size and the prime cover

Triangularity gives \(Y_n=0\) for \(n<H\) and \(Y_H=e_H\).
Now \((H,R)=1\), so exponentiation by \(H\) permutes the primitive roots at each prime.
At two the optimal factor is two, and at odd \(p\) the nearest angle to \(\pi\) differs by \(\pi/p\), giving \(2\cos(\pi/(2p))\).
Hence \(|h_\zeta(H)|\ge\kappa L\) with \(\kappa=\prod_{p>2,\ p\ {\rm prime}}\cos(\pi/(2p))>0\) since the logarithms are \(O(p^{-2})\).
The product
\[
 \exp(\Delta_\zeta\log Z)=\prod_{S\subseteq\mathcal P} Z(\eta_S z)^{(-1)^{|S|}}
\]
has coefficient \(-h_\zeta(H)e_H\) at its first nonconstant order \(H\).
These are the \(L\) copies of \(Z\) counted in line 191.
Their total absolute weight is \(LV'\) since the \(D\) full layers each cost \(d/j\) and the unsubstituted correction costs \(\deg A+\deg B\).
Rotation preserves every modulus, so the unweighted depth is \(LM_j\).
Thus (7) gives \(H|e_H|\le(\sqrt5 e/\kappa)e^{LM_j}V'\), proving (5) without a factor \(Q\).

With \(A/B=(1-z)^{-f_j}\) the sole possible correction is \(c_1=-f_j\), including the empty choice if \(f_j=0\).
Hence \(H>1\) and \(|e_H|=|f_{jH}|\ge1\).
Inverting the trace identity gives \(jf_j=\sum_{\ell\mid R_0}\mu_{\rm M}(\ell)t_{j/\ell}\).
Each absolute trace is at most \(d e^{j\mu}\) since \(\log^+|\beta|\le\mu\) for every conjugate.
The degree cost \(|f_j|\) therefore gives \(V'\le(1+e^{M_j})Dd/j\).
Under \(LM_j\le C_0\), (6) holds with
\[
 m=jH\le C(C_0)Dd,\qquad
 C(C_0)=\frac{\sqrt5}{\kappa}e^{1+C_0}(1+e^{C_0}).
\]
For every proposed covering set \(S\) of at most \(s\) primes take \(\mathcal P=\mathcal Q\cup S\).
Even with overlap, \(L\le2^sD\), so \(2^sDM_j\le C_0\) gives the same cutoff for every \(S\).
The resulting cofactor is greater than one and avoids every prime of \(S\), including the case \(s=0\).
This rules out a cover, with the witness allowed to depend on \(S\).
It supplies no pairwise coprimality conclusion.

Finally, in [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) put \(K=\mathbb Q(\alpha)\), \(F=\mathbb Q(\alpha^a)\), \(u=[K:F]>1\), \(\gamma=N_{K/F}(\alpha)\) and \(v=[F:\mathbb Q(\gamma)]\).
The norm is a unit with \(\gamma^a=(\alpha^a)^u\), so is nontorsion.
The \(u\) extensions of each embedding of \(F\) give equal moduli for \(\alpha\), whose product is the modulus of that embedding of \(\gamma\).
Counting each conjugate of \(\gamma\) \(v\) times yields \(m(\gamma)=\mu/v>0\) and degree \(d/(uv)<d\).
Iteration terminates and preserves shrinkage termwise.
This only justifies replacement in an existence question.
It does not transfer Euler indices to the original polynomial or settle the [unrestricted problem](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

I found the sources adequate at the uses above.
I inspected the retained pages of [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59, Part I, §1.2, pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001) and [Smy08 v2, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
I accept the probability normalization and centered Jensen formula (1.2) with the zero contribution of boundary zeros and the opposite sign for poles.
The polynomial application has nonzero center value after division, and the rational applications follow by subtraction.
The normalized-height sentence in Den09 and malformed general display in Hay59 do not enter.
Smy08 identifies the root formula and Kronecker's assertion in the irreducible nonzero case, with positivity also checked above.
I did not re-audit the complete external proofs.

* I used [R1647](Yin_R_G1647_v1.md#finding) and [R1650](Yin_R_G1650_v1.md#finding) for the underlying v94 estimates including reflection, Green identity, finite determinant and reduction.
  The current v94 proof through line 316 matches R1650's digest, with the qualifications of R1647 on order at least \(N\) and scaling by \(N\).
* I used [R1693](Yin_R_G1693_v1.md#finding) for v111's difference bound and its radial and interpolation inputs, including [R1692](Yin_R_G1692_v1.md#finding) for the one-measure theorem with variable primes.
  The current v110 proof through line 211 matches the digest checked in R1693.
  The current v111 text through line 283 differs in digest from R1693's input.
  I checked its actual (4), first part of (5), (7), missing columns and radial proof against that finding.
  Line 53 now explicitly conditions the earlier-mass bound on the contradiction hypothesis, as required there.
  I found no change affecting these uses.
* I compared the Euler recursion and coefficient argument with [R1522](Yin_R_G1522_v1.md#finding) and [R1649](Yin_R_G1649_v1.md#finding), and the rotation mechanism with [R1440](Yin_R_G1440_v1.md#finding).
  The norm calculation above is my independent check of the existence step, also covered by R1522.
  The [selected C0231 finding](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) remains a self-review.

This is a mathematical review of v112 at the fixed digest, with reuse at the indicated upstream scopes.
It does not certify later versions, downstream arguments, Task completion or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v112 statement](../../claims/Yin_C_G0917_v112.md#statement) | Both parts, (3)–(6), finite and sequential hypotheses, all quantifiers and implied constants. |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | All of (1), complete powers, multiplicities, integrality, signs, measures and nonidentity. |
| [Finding](#finding) | [v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | All of (2), prescribed valuations, cofactor positions, finite correction, distinct germs and empty case. |
| [Finding](#finding) | [v112 coefficient](../../claims/Yin_C_G0917_v112.md#coefficient) | Complete (7) for arbitrary real weights and complex bases, boundary poles, scale and constants. |
| [Finding](#finding) | [v112 prefix](../../claims/Yin_C_G0917_v112.md#prefix) | (8), (3), divergence for arbitrary cutoffs and proof of (4) at bounded rank with collisions. |
| [Finding](#finding) | [v112 rotation](../../claims/Yin_C_G0917_v112.md#rotation) | (9), all primitive choices, unique contribution at the selected pole, unbounded octave masses and existence of the first term. |
| [Finding](#finding) | [v112 cover](../../claims/Yin_C_G0917_v112.md#cover) | Phase selection, (5)–(6), deletion, uniform cutoff, cover quantifiers and existence-only descent. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and finite binomial corrections. |
| [Finding](#finding) | [v111 mixed products](../../claims/Yin_C_G0917_v111.md#data) | Complete products, (4) and the difference infimum of (5) at full normalization. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Dilation operators, trace inversion, correction, reflection and positive signed depth in (7). |
| [Finding](#finding) | [v111 missing harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First estimate of (8) through twice a fixed occupied index and variation cost. |
| [Finding](#finding) | [v111 radial proof](../../claims/Yin_C_G0917_v111.md#radial) | Actual support, fixed-rank induction, single measure and contradiction for the complete pair. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integral case of (1) with common factors and the occupied count. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signs, weights and interpolation through twice the endpoint in (2)–(3). |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(4) for first remaining coefficients with empty additional list. |
| [Finding](#finding) | [v110 hypotheses](../../claims/Yin_C_G0917_v110.md#statement) | Signed exterior list, uniform cost and conclusion of (2). |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | (1) for the full prime set and a positive power for each negative occurrence. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Variable-prime use of (2) with the trimmed range and uniform rank bound. |
| [Finding](#finding) | [v94 estimate](../../claims/Yin_C_G0917_v94.md#statement) | Finite (2) for the original integral pair and constant approximant at every positive length. |
| [Finding](#finding) | [v94 groups](../../claims/Yin_C_G0917_v94.md#green) | Derivation of (7) with real scaling, including the sharper logarithmic constant. |
| [Finding](#finding) | [v94 arithmetic](../../claims/Yin_C_G0917_v94.md#arithmetic) | Reduction, resultant sign, length and denominator loss in (2). |
| [Finding](#finding) | [v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) | (4) for the reduced integral pair with both weights reciprocal to the root order. |
| [Finding](#finding) | [v79 derivative](../../claims/Yin_C_G0917_v79.md#actual) | Two kernel formulas and the five groups without a symmetry assumption. |
| [Finding](#finding) | [v96 ranks](../../claims/Yin_C_G0917_v96.md#ranks) | First-coefficient proof of (7) and successive deletion, with the rotated extension checked in v112. |
| [Finding](#finding) | [C0147 v181 rotations](../../claims/Yin_C_G0147_v181.md#rotation) | Coefficient multiplier and annihilation of noncoprime positions. |
| [Finding](#finding) | [C0147 v181 poles](../../claims/Yin_C_G0147_v181.md#coverage) | Separation under rotation and the changed degree and layer argument in v112. |
| [Finding](#finding) | [C0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19) for shrinking unit families and the pointwise limitation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability arclength including circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen (1.2), signs and boundary terms. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root formula and Kronecker attribution for the nonzero irreducible case. |
