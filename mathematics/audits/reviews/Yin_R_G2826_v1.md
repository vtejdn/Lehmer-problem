---
author: Yin
---

# Independent review of the discriminant and opposite-root tests in C979 v8

## Finding

At 2026-12-30T07:24 UTC I found no mathematical gap in the full [statement](../../claims/Yin_C_G0979_v8.md#statement), proof and [consequences](../../claims/Yin_C_G0979_v8.md#consequences) of C979 v8, including (1) through (11).
I reviewed the entire working file `mathematics/claims/Yin_C_G0979_v8.md` at SHA-256 `4709A2042BC43A1CF6212874F064E16E63DE562F6F717BAA742D816507043776`.
The bounds hold for every admissible placement, and the pairing conclusion is an injection for the specified set of sources.
The question of universal divergence in the remaining cases lies outside this finding.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the mathematical objective, the requested checks and the main agent's startup facts.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories and prior findings withheld.
I then checked the relevant input decisions, review findings and local source evidence.
I used no development dialogue or author defense.
This intermediate review makes no adoption or Task decision.

### The quotient and the radial estimate

I used total natural logarithmic measure with the leading coefficient, all multiplicities and probability arclength.
Irreducibility and positive measure exclude roots of unity, so inversion pairs the roots without fixed points and \(d\) is even.
Two distinct conjugates agreeing after squaring would identify two embeddings on a generator of the full field.
Thus \(P\) and \(P(-X)\) have simple, disjoint root sets, \(Q\) is monic and squarefree, and \(1\le k\le d\).

In v7 (8)–(9), \(2j\mid M_j\) clears the denominator for either sign of \(c_j\).
The resulting factors have constant term one, leading coefficient one and the required equal reductions modulo two.
The root orders on the two sides have respective 2-adic valuations four and at most three, even across different or repeated indices.
This gives integral \(C\) and the two initial measures \(\mu\) without any upper bound on the \(M_j\).
Cancelling the even Euler factors leaves \(b_N^{-1}\) times a formal tail starting beyond \(N\), so the coefficient of \(X^N\) in \(U\) is \(+2\).
Negation inverts \(U\) and fixes both \(W\) and the placement factors in v7 (10), giving \(R/R_-=U^2\).

In v7 (12) the two rows over \(\mathbb Q\) satisfy the relation with scalars \(1,-1,2\), initial order zero and minor \(AW-B\) of order \(N\).
The displayed \(W,Y\) have integral series and neither zeros nor poles in the open disk.
The sum of measures in C972 v2 (1) is therefore \(2\mu+m(C)\), and the comparison row has nonnegative radial height.
The centered Jensen means of \(A,B\) are nonnegative even at a radius through zeros.
Applying \(2\max(x,y)-x-y=|x-y|\) to the two logarithms and using negation invariance gives \(\|\log|S_N|\|_1\le4h_s(A,B)\) at radius \(e^{-s}\).
At \(L=2\) in v7 (16) the numerator is exactly \(2K\), and the fixed denominator \(1+\log 2\) and \(\mu\le1/10\) give (1).
Here \(K\) always denotes the integral defined in v8.

### Differentiation and residues

Reciprocity gives a pole at \(x_\beta\) and a zero at \(-x_\beta\) after rescaling, with signed orders \(-1,+1\).
Only \(u_\beta>1/(2N)\) contributes to \(\mathcal Z\), and each such pair contributes \(2(u_\beta-1/(2N))\) to the log sum in (8).
When \(u_\beta=1/(2N)\), the two points lie on the boundary.
The binomial zeros and poles scale to radius \(1/r>1\).
The empty interior list causes no difficulty.

Removing the signed factors leaves \(g\) rational, holomorphic and nonvanishing in the open disk.
For a factor \(1-\lambda z\) with \(|\lambda|\le1\), the positive Fourier coefficient of its log modulus is \(-\lambda^j/(2j)\).
At \(|\lambda|=1\), radial passage follows from \(|1-s\lambda z|^2\ge s|1-\lambda z|^2\) on the circle for \(1/2\le s<1\), the upper bound two on the modulus and local integrability of the logarithmic singularity.
Denominator factors enter with the opposite sign, so this also handles boundary poles.
The logarithmic derivative with respect to \(z\) satisfies \(g'/g=rU'(rz)/U(rz)-f\).
The first term vanishes through degree \(N-2\), giving \([z^{j-1}]f=-2j\widehat{\log|g|}(j)\) for \(1\le j<N\).
Consequently \(\|T\|_\infty\le N(N-1)K\).

Direct differentiation gives \(D'_t/D_t=1/(z-t)+\bar t/(1-\bar t z)\).
Multiplication by \(z\) on the circle gives the positive Poisson kernel of mean one.
Thus \(\|F\|_1\le H\), the simple residues are \(e_t\), and \(BF/z^{N-1}\) extends holomorphically past the closed disk.
Here \(B\) removes all the interior poles, \(T\) ensures the order at zero, and the boundary singularities of \(U(rz)\) do not occur in \(F=f-T\).
The boundary integral bounds each Taylor coefficient by \(H\), proving (9).

### The discriminant

At \(t\) the cancellation in \(BF\) contributes \(|D'_t(t)|=(1-|t|^2)^{-1}\).
Hence \(\prod_{v\ne t}\rho(t,v)\le H(1+|t|)|t|^{N-1}\), which gives (10) with ordered pairs and at most \(2k\) single terms.
In the formula for \(\rho^2\), simultaneous expansion increases the squared difference and decreases the product of the two depth factors.
This gives \(\rho(rt,rv)\le\rho(t,v)\) in the direction required for an upper bound on the logarithmic cost.

After dividing the root differences by both normalizers, a pair inside the disk contributes \(|1-\bar b_i b_j|\rho(\alpha_i,\alpha_j)\).
For two exterior entries the normalized difference is \(|b_i-b_j|\le |1-\bar b_i b_j|\), and a mixed pair gives equality in the comparison.
Distinct boundary roots preserve the inequalities and prevent a vanishing comparison factor.
For \(w=\bar b_i b_j\) the difference \(|1-aw|^2-a|1-w|^2\) equals \((1-a)(1-a|w|^2)\).
Summing the absolutely convergent log series over all pairs gives \(-\sum_{m\ge1}a^m|\sum_i b_i^m|^2/m\le0\).
Removing the diagonal costs at most \(D\log D\) at \(a=1-1/D\), and undoing the comparison costs at most \(-D(D-1)\log(a)/2\le D/2\).

Each normalizer occurs \(2(D-1)\) times in the ordered product, giving \(2(D-1)m(Q)=4(D-1)\mu=O(D)\) in the logarithm.
That product of absolute root differences is exactly \(\Delta\).
Retaining the extra factors for \(r\mathcal Z\) therefore bounds the cost in (10) by \(D\log D+O(D)-\log\Delta\).
The integral nonzero discriminant gives \(\Delta\ge1\).
With \(D=2d\) and \(2H=4d+2N^2K\), (8) and (10) give (2).

### Matching every subset

For any nonempty source subset with pole set \(E\), the boundary has distance \(a\) to \(E\) and depth at least \(h-2\epsilon h\ge7h/8\).
The distance function gives \(|z-t|\ge|a-\operatorname{dist}(t,E)|\).
For \(b_t<h/2\) the radial separation is at least \(3h/8\), giving the cost \(O(b_t/h)\).
For \(b_t\ge h/2\), split the logarithmic bound at length \(\ell=\epsilon h\).
The singular part has mean at most \(2\ell^{-1}\int_0^\ell\log(\ell/y)\,dy=2\) for any position of the singularity.
Concavity gives \(\log(1+2b_t/\ell)\le(2b_t/h)\log(1+1/\epsilon)\).
Summing these bounds before choosing \(a\) controls the entire boundary by (8).
At least half the interval satisfies (11) with an absolute constant, leaving room to avoid the finitely many incidences, tangencies and circumradii.

The oriented arcs have total length at most \(2\pi a|E|\).
The winding number is the indicator of the union off its boundary, since inner curves cancel the count in each hole and crossings along a generic ray alternate.
Subtracting the signed principal parts leaves a holomorphic function with a primitive on a disk containing the closure.
Thus the integral divided by \(2\pi i\) counts zeros minus poles, including any extra poles in the union.
On the boundary, \(|z|^{N-1}\le e^{-Nh/2}\) since \(N\ge5\).
The length factor absorbs \(1/(1-|z|)\) up to an absolute multiple of \(|E|\le d\).
By (9) and (11) the logarithm of the resulting upper bound is at most
\[
 O(1)+3\log N+\log(1+K)-Nh/2+C_2(\mu/h)\log(2/\epsilon).
\]
Condition (4) makes this negative for sufficiently large absolute \(A_0\).
The integer vanishes, so the union contains at least \(|E|\) distinct zeros, each adjacent to a source of \(E\) within \(2\epsilon h\).

The radius may depend on the subset because all these counts use the same graph with targets \(\gamma\) satisfying \(|x_\gamma|<1\).
The empty subset satisfies the bound as well.
From an unmatched source in a maximum matching, a reachable unmatched target gives an augmenting path.
Otherwise the reached targets are matched to distinct reached sources other than the initial one, and the reached targets include all neighbors of the reached sources.
This contradicts the subset bound and proves (5), including the vacuous case \(I_h=\varnothing\).
A source cannot match itself since \(2|x_\beta|\ge2e^{-\mu}>2\epsilon h\).
The injection need not be interpreted as an involution.

### Uniform bounds on shrinking sequences

C933 v186 (1) compares the same determinant of \(d\) shifts at length \(2d\) on both sides.
Its parameter \((2/\mu)^{1/3}\) is separate from the exterior root count.
Rounding that parameter to an asymptotically equal even integer in v181 (7) and using \(q\le G\) gives the lower coefficient \(1/512-o(1)\).
At \(s=d\) in C345 v989 (9), division of the logarithm by \(d\) and subtraction of \(2\mu\) give the upper bound \(\log(2d)+(2-2/d)\mu\) using \(|\operatorname{disc}P|\ge1\).
Hence \(d\to\infty\) and \(\mu\gg\log^{-3}(2d)\).

The positive-part sum in (2) is at least \(\mu-k/(2N)\).
Using \(\Delta\ge1\) and \(d\le N\) leaves
\[
 (N-1)\mu\le k\log(1+K)+O(d\log(2d)+k\log(2N)).
\]
For fixed \(A\), the threshold \(N_0=A d\log(2d)/\mu\) is \(O_A(d\log^4(2d))\).
Thus \(\log(2N_0)\le2\log(2d)\) eventually.
For every \(N\ge N_0\), monotonicity of \(\log(2N)/N\) and \(k\le d\) bound the error divided by \(N\mu\) by an absolute multiple of \(1/A\).
Choosing \(A\) large gives \(\log(1+K)\gg N\mu/k\).
This scale diverges at least as fast as \(A\log(2d)\), so (1) absorbs the additive constant in \(\log(1+m(C))\ge\log(1+K)-O(1)\), proving (3).

If \(dh^2/\mu\to\infty\), then \(dh/\log(2d)=\sqrt{dh^2/\mu}\sqrt{d\mu}/\log(2d)\to\infty\).
The monotonicity of \(N/\log(2N)\) gives \(Nh/\log(2N)\to\infty\) uniformly for \(N\ge d\).
The choice (6) eventually satisfies \(\epsilon\le1/16\) and gives \((\mu/h)\log(2/\epsilon)=cNh+o(Nh)\).
Taking \(A_0c<1/2\) gives (4) for bounded \(K\), also for bounded \(m(C)\) by (1).
For \(u_\beta\ge2h\), eventually \(u_\beta-1/(2N)\ge3h/2\), and \(1-e^{-3h/2}\ge(3h/2)/(1+3h/2)\ge h\) for \(h\le1/4\).
At \(h=\max u_\beta/2\) one has \(dh^2/\mu\ge d\mu/(4k^2)\), proving the deepest-root assertion.

For \(k=1\), conjugation forces the sole exterior root \(\beta\) to be real.
The lower bound on \(\mu\) gives \(N\mu/\log(2N)\ge d\mu/\log(2d)\to\infty\), so both signed points are eventually interior.
For the odd \(j=N-2\), the coefficient from \(D'_t/D_t\) is \(-t^{-j}+\bar t^j\).
The residues \(+1\) at \(-x\) and \(-1\) at \(x\) give \(2(x^{-j}-x^j)\) even when \(x<0\).
Its modulus is \(4\sinh(j(\mu-1/(2N)))\), with argument \(N\mu-2\mu-1/2+1/N\).
The bound \(2jK\) therefore gives \(K\gg e^{N\mu}/N\).
This lower scale diverges uniformly because it is eventually increasing for real \(N\ge d\) and \(d\mu/\log(2d)\to\infty\).
Equation (1) transfers the same bound to \(m(C)\), proving (7).
Evaluating the supremum in v7 at \(L=2\) gives at least \(2K/(1+\log 2)\) for every admissible odd \(N\), so its infimum diverges in this case.

### Source evidence and limits

I checked the selected decisions for [C979 v7](../../claims/Yin_C_G0979_v7.md#decision-arbitrary-contact-and-a-fixed-range) and [C933 v186](../../claims/Yin_C_G0933_v186.md#decision-angular-moment-separation).
Their mathematical bodies before assessment, with LF endings and one final newline, reproduce the digests in [R2825](Yin_R_G2825_v1.md#finding) and [R2309](Yin_R_G2309_v1.md#finding).
I checked the supporting row and determinant estimates at the substitutions above and matched their mathematical texts to the digests in R2634, R2306 and R2286 under the same convention.
I used the local source inspections at the passages bound below and did not re-audit the original source proofs or the entire transitive proofs of the accepted inputs.

The GMR18 attribution agrees with arXiv:1512.05444v2, printed page 14, (7.2)–(7.3), for a single interior zero with arbitrary constant phase.
C917 v34, v51 and v96 give the cited methods, and the calculations in v8 justify the changed normalization and contour.
C345 v512 records an application of the finite marriage criterion with copied targets.
The scoped references establish this methodological comparison and supply no original bibliographic attribution for the criterion.
I checked the complete alternating-path proof in v8 directly.
I found no unsupported external premise in these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C979 v8 motivation](../../claims/Yin_C_G0979_v8.md#origin) | I checked the independence of the odd quotient from the placements and the role of the two contour methods. |
| [Finding](#finding) | [C979 v8 statement](../../claims/Yin_C_G0979_v8.md#statement) | I checked the hypotheses, total measure, (1)–(5), admissible radii, constants and target set. |
| [Finding](#finding) | [Shrinking sequences](../../claims/Yin_C_G0979_v8.md#consequences) | I checked (6)–(7), the deepest root and the quantifiers for bounded third measure and the single exterior root. |
| [Finding](#finding) | [Signed residues](../../claims/Yin_C_G0979_v8.md#subtraction) | I checked the signs, ordinary derivative, boundary singularities, Taylor orders and both estimates (8)–(9). |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0979_v8.md#discriminant) | I checked (10), simultaneous expansion, all ordered pairs, normalization, integrality and the deduction of (2). |
| [Finding](#finding) | [Subset contours](../../claims/Yin_C_G0979_v8.md#matching) | I checked (11), the choice for each subset, boundary orientations, signed counts and the injection in (5). |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G0979_v8.md#bounds) | I checked the uniform absorption in (3), the choice in (6), the odd coefficient in (7) and the infimum over orders. |
| [Finding](#finding) | [C979 v7 hypotheses](../../claims/Yin_C_G0979_v7.md#statement) | I matched the polynomial, power degrees, measure and definition of the third entry. |
| [Finding](#finding) | [C979 v7 construction](../../claims/Yin_C_G0979_v7.md#construction) | I checked (7)–(9) for both signs and arbitrary admissible indices, including repetitions. |
| [Finding](#finding) | [C979 v7 quotient](../../claims/Yin_C_G0979_v7.md#orders) | I checked the leading coefficient of the odd quotient and the placement cancellation in (10). |
| [Finding](#finding) | [C979 v7 radial height](../../claims/Yin_C_G0979_v7.md#comparison) | I checked the row hypotheses and the absolute cost in (12). |
| [Finding](#finding) | [C979 v7 test](../../claims/Yin_C_G0979_v7.md#placements) | I checked (16) at real scale two for every placement and the order of the infimum and supremum. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#statement) | I used only the shrinking assumptions and determinant bounds in (1) to obtain the lower bound on total measure. |
| [Finding](#finding) | [C972 v2](../../claims/Yin_C_G0972_v2.md#statement) | I checked the use of (1) in v7 with one embedding, initial order zero and minor order equal to the chosen odd integer. |
| [Finding](#finding) | [C933 v181 normalization](../../claims/Yin_C_G0933_v181.md#statement) | I matched the degree assumptions, shift count, even parameter and prediction ratio in (7). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of the lower coefficient at length twice the degree. |
| [Finding](#finding) | [C345 v989 normalization](../../claims/Yin_C_G0345_v989.md#statement) | I matched the Gram determinant of the successive shifts. |
| [Finding](#finding) | [C345 v989 upper bound](../../claims/Yin_C_G0345_v989.md#width) | I checked the width substitution and centered exponent in (9). |
| [Finding](#finding) | [C917 v34](../../claims/Yin_C_G0917_v34.md#meromorphic) | I compared the meromorphic subtraction and signed integral (4) with the ordinary derivative used here. |
| [Finding](#finding) | [C917 v51](../../claims/Yin_C_G0917_v51.md#matching) | I compared the component count with the oriented union, including inner boundaries. |
| [Finding](#finding) | [C917 v96](../../claims/Yin_C_G0917_v96.md#boundary) | I checked the linear factor coefficient and radial passage at boundary zeros in the convention of (5). |
| [Finding](#finding) | [C345 v512](../../claims/Yin_C_G0345_v512.md#distinct) | I compared its subset criterion with the locally proved matching for individual targets. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) | I checked the recorded arXiv v2 formula on page 14 for the conjugate denominator and positive boundary sign. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the v1 Section 1 convention for probability measure, natural logarithms and the leading coefficient. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization on pages 3 and 6–7 used to identify the cyclotomic products in v7. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) for the radial means in v7 with boundary zeros allowed. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 squared Vandermonde convention used in the determinant bound. |
| [Finding](#finding) | [R2825 v1](Yin_R_G2825_v1.md#finding) | I checked the coverage of the v7 construction, (10), (12) and (16) for arbitrarily large placement indices. |
| [Finding](#finding) | [R2309 v1](Yin_R_G2309_v1.md#finding) | I checked the coverage of C933 v186 (1) and the normalization of both determinant inputs. |
| [Finding](#finding) | [R2634 v1](Yin_R_G2634_v1.md#finding) | I checked the scope of C972 v2 (1) for every positive radial depth. |
| [Finding](#finding) | [R2306 v1](Yin_R_G2306_v1.md#finding) | I checked the scope of the prediction estimate and its consequence at length twice the degree. |
| [Finding](#finding) | [R2286 v1](Yin_R_G2286_v1.md#finding) | I checked the coverage of the determinant bound (9) at arbitrary width. |
| [Finding](#finding) | [R562 v645](Yin_R_G0562_v645.md#finding) | I checked the earlier matching application only as a methodological reference. |
