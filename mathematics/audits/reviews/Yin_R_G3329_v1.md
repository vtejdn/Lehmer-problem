---
author: Yin
---

# Independent review of Frobenius differences of periodic trace lifts

## Finding

At 2027-01-01T13:32 UTC I found **no mathematical gap** in the [full statement and proof of C1028 v13](../../claims/Yin_C_G1028_v13.md#statement) at the input scopes below.
I checked the entire working file at SHA-256 `B771DF5360821CA6A91F4089CE7D2018F06DF49E3032783D86D91D33FD851971`.
Estimate (2) holds for every lift in (1).
I read both (4) and (5) under (3), with the further smallness condition on $h$ in (4) and the measure and power degree hypotheses in (5).
The two truncation examples establish the stated failure at fixed positive measure.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
I received the fixed input, mathematical objective, requested checks and startup facts without development dialogue or author defenses.
I first formed my findings from the candidate and the relevant mathematical sections of its cited Claims with assessment histories and selectors withheld.
Those sections state their own source qualifications.
I then compared the applicable decisions, review findings, bindings and local source inspections.
This finding covers intermediate mathematics only and makes no Task decision.

### Traces, supports and poles

Reciprocity gives $P=\prod_\alpha(1-\alpha X)$, so logarithmic differentiation gives $d-XP'/P=\sum_\alpha(1-\alpha X)^{-1}$.
The roots are units and inversion permutes them, giving integral bilateral traces with $t_{-j}=t_j$.
In the reduction every distinct root is nonzero and has multiplicity $0<m_z\le d<p$.
With $r$ distinct roots, the period equations at $j=0,\ldots,r-1$ form an invertible Vandermonde system on $m_z(z^n-1)$.
Thus the least period is the least common multiple of the root orders, and Frobenius gives $\bar t_{pj}=\bar t_j^p=\bar t_j$ even for negative indices.
These calculations precede the prime-to-$p$ sampling restrictions in the earlier grid arguments.

Multiplying the series at zero by $1-X^n$ leaves precisely $\bar E$, also when $p\mid n$.
The identity holds in the rational function field since $\bar P(0)=1$.
Factoring $V_n=X^{-n}(1+X^n)(1-X^n)$ gives $B=\bar B_E$.
The degree bound on $E$ puts $B_E$ in $[-n,n]$ and $Q_E$ in $[-N,N]$ for every integral lift.
Since $p\ge5$, the inequalities $1<\sqrt{\log p}<\log p$ give $n\le M<N/2$ even after flooring.
Taking $A=B_E$ works over the integers because $Q_E+B_E=B_E(X^p)$ contains $1+X^N$.

For arbitrary (1), $pDf$ has integral Laurent coefficients and reduces to $\bar D(B(X^p)-B-\bar Q)=0$.
This proves integrality of $Df$.
The roots of $P$ are simple and nontorsion by irreducibility in characteristic zero and positive measure.
A common root of the two factors of $D$ would imply $P\mid P(X^p)$ and hence a finite forward orbit under powering, impossible for a nonzero nontorsion root.
At an original root $\alpha$, the residue of $G$ is $-\alpha$.
At $\beta^p=\alpha$ substitution divides the residue of $L$ by $p\beta^{p-1}$.
Including the signs and final division by $p$ gives residues $\alpha V_n(\alpha)/p$ and $-\beta V_n(\alpha)/p^2$ for $f$.
Both survive because $\alpha^{2n}\ne1$ and $Q$ is regular there.

Every finite coefficient maximum of the pair $(Df,D)$ is one since $D$ is monic.
Factoring $D$ out of the archimedean maximum almost everywhere gives $T(Df,D)=m(D)+I(f)=2\mu+I(f)$ by invariance of probability arclength under powering.
Both entries are nonzero, and clearing negative exponents by a common monomial preserves the height and all orders away from zero.
Over $\mathbb Q$ the embedding condition of C904 v309 (7) is automatic.
The entire nonzero nontorsion class of poles of order one has primitive polynomial $D$, including every preimage, so (7) gives the second inequality of (2).

### Uniformity of the two moment estimates

Reversal makes $XP'/P-g$ purely imaginary on the regular circle.
For $|\gamma|\le1$ the term $z/(z-\gamma)$ is the conjugate of $1/(1-\bar\gamma z)$ there.
For $|\gamma|>1$ it equals $1-1/(1-z/\gamma)$.
These give the stated $|G|=g|\Im K|$ with the sign change in $G$.
Each kernel has positive real part in the disk and nonnegative real part at regular boundary points.
For $t>0$ the reduced numerator and denominator of $1+K/t$ are zero-free in the open disk.
Applying centered Jensen separately allows boundary zeros and gives mean logarithm $\log(1+1/t)$.
On $|K|\ge t$ the logarithm is at least $(\log 2)/2$, and elsewhere it is nonnegative.
The resulting tail $O(1/t)$ above one is integrable against $dt/(2\sqrt t)$.
Since $|V_n|\le2$ and $2g<p$, the half moment and positive logarithmic integral of $L/p$ are bounded absolutely, also after substitution.
The three summands in $f$ and $\mu\le1$ now give $H\le h+C_1$.

The one-variable presentation over $\mathbb Q$ bounds the size $s_0$ of a common set of exponents by $\log(2s_0)\ll e^{8H}$ and the joint projective coefficient height by $2s_0H$.
Making the pair jointly primitive turns the latter into a bound for the logarithm of its largest coefficient modulus.
Since $\log s_0+2s_0H\le s_0(1+2H)$, a single absolute $C_2$ works in the definition of $S$ for every $H\ge0$.
Thus $\sup|U|\le e^S$ and a nonzero integral Fourier coefficient gives $\sup|W|\ge1$.
For $m\ge2$ terms of $W$, BS13 gives relative length at most $C e^{-v/(m-1)}\le C e^{-v/S}$ for $|W|<e^{-v}$ on $[0,2\pi]$.
The frequencies are purely imaginary, null sets satisfy the estimate directly and an integral monomial has empty sublevel set for $v\ge0$.
With $\eta=1/(2S)$ the integrated tail costs at most $C\eta/(1/S-\eta)=C$ and the numerator costs at most $e^{1/2}$.
Common zeros affect only a null set.

Under (4) the choice of $C_*$ gives $C_2e^{8H}\le(\log\log d)/16$.
Consequently $2S\le(\log p)^{1/8}$ eventually for every $p>d$.
This gives $\rho\le\eta\le1/2$, so the bound for $f$ and the two half moments imply (7) by subadditivity and $x^\rho\le1+x^a$ for $x\ge0$ and $a\ge\rho$.
The exponent in (7) depends only on $p$ and its implied constant is absolute.

### The two sampling scales and the transfer

Jensen and convexity give the disk mean inequality for $|D_0|^s$ for every $0<s\le1$, with zero center values immediate.
The disk automorphism with $a=r/R_0<1$ has no pole on the closed disk and maps its boundary to itself.
Averaging the rotated center inequality in $t$ gives monotonicity of radial means.
The polynomial $z^{2m}D_0(1/z)$ therefore bounds the exterior means up to $1+1/m$ by a factor at most $(1+1/m)^{2ms}\le e^2$ times the unit mean.
A disk of radius $1/(4m)$ about a maximizing point fits within distance $1/m$ of $z$.
After interchanging nonnegative integrals, its area normalization costs $O(m^2)$, the allowable centers have mass $O(1/m)$ under either averaging measure by the chord bound, and the radial annulus costs $O(1/m)$.
This proves (8) with an absolute constant, including $m=1$ and the zero polynomial.

The shift $X^M A/p$ has degree at most $2M$.
For large $p$ the nearest point of the $N$-grid is within $\pi/N\le1/(4M)$, so every circle used to extract the derivative on the segment lies in the disk of radius $1/(2M)$ about $z$.
The first Fourier coefficient bounds the derivative by $4M D_M^*(z)$.
Subadditivity bounds the increase in $\Psi_s$ by the $s$-power of the increment.
Each grid cell has mass $1/N$ up to ties of measure zero, and $(4\pi)^s\le4\pi$.
Using (8) with $m=M$ on the increment gives (9).

Condition (3) gives the exact complex equality $A(\xi)=-Q(\xi)$ on every grid point.
For $X^NQ/p$ the degree is at most $2N$, so (8) with $m=N$ and (7) bound the grid mean of $\Psi_\rho$.
I checked the upper grid estimate directly since the two-polynomial statement in C147 v202 assumes nonvanishing there.
For a nonzero polynomial of degree $b$ the product of distances from a root $\alpha$ to the grid is $|1+\alpha^N|$.
The grid mean of the logarithm is therefore at most the total measure plus $(b/N)\log 2$, allowing $-\infty$ at grid zeros.
Adding a unit phase preserves the bound $b\le2N$ and averaging in that phase gives the positive logarithm, including at a zero of $Q$.
Subtracting the pencil logarithm from a common upper bound for this fixed polynomial permits the interchange even with a null exceptional phase.
This gives the single loss $2\log 2$ in (10).

For $0<s<\rho$ every term from order two onward in $e^{st}$ for $t\ge0$ is bounded by the corresponding term in $(s/\rho)^2e^{\rho t}$.
With $s=(\log p)^{-1/3}$ and $\delta=C_3(M/N)^s$, one has $\delta\le C_3 e^{-(\log p)^{1/6}}=o(s)$.
Thus $1-\delta>0$ eventually, and the lower bound $1+sI(A/p)$ for the continuous mean of $\Psi_s$ can be used in (9).
Solving for $I(A/p)$ gives an excess over $h+2\log2$ of at most $O(\delta(1+sh)/s+s/\rho^2)$.
Here $sh=o(1)$ in the indicated range and $s/\rho^2=(\log p)^{-1/12}$, proving uniformity in (4).

In characteristic $p$, (1) and (3) give $\bar A-B=0$ in the Laurent quotient by $1+X^N$ because $B(X^p)$ contains the full factor.
Multiplication by $X^M$ puts the difference in degrees $0$ through $2M<N$.
Since $X$ is a unit modulo the monic divisor, the difference vanishes coefficientwise even with repeated roots.
The resulting identity $P(A+gV_n)\equiv V_nR\pmod p$ gives precisely the numerator $X^n(A+gV_n)$ and signed cyclotomic denominator $C=1-X^{2n}$ of C1028 v7.
That bound allows Laurent numerators, arbitrary auxiliary multiplicities and every prime above the degree.
The signed quotient equals $A/(pV_n)+g/p$.
Since $m(V_n)=0$, we have $I(1/V_n)=I(V_n)\le\log2$.
Bounding the modulus of the sum by $(1+g/p)\max(1,|A/p|)\max(1,|1/V_n|)$ costs at most $\log3$ beyond $I(A/p)$.
This proves the required lower bound on $I(A/p)$.
At or below the threshold, (4) transfers it to $h$.
Above the threshold the bound follows immediately, and $h\ge0$ covers bounded degrees after enlarging the constant.

### Centered coefficients and the two cuts

The choice $E_0=d$ gives $b_{-n}=d-g=g$, $b_n=g$ and $b_0=d$.
For $-n<j<0$ the coefficient $E_{n+j}$ is the same centered representative as $[t_j]_p$ by periodicity.
At zero the two copies of $d$ cancel.
For $0<|j|<n$ with $p\mid j$ the two centered representatives at $j/p$ and $j$ coincide, so cancellation is exact.
The other interior coefficients are negatives of centered integers.
For $n<|j|\le N$ the only nonzero coefficients come from $b_{j/p}$, with value $g$ at both $\pm N$.
At both $\pm n$ the value is $-g$ if $p\nmid n$.
If $p\mid n$, Frobenius and periodicity give $[t_{\pm n/p}]_p=[d]_p$, so both values are $g$ for $2d<p$ and $g-p$ for $2d>p$.
Equality is impossible for this odd prime.
Only $p\mid n$ with $2d>p$ needs $+p$ at each endpoint and $-p$ at the same two positions of $A$.
The sum $Q+A$ stays fixed, and the argument covers every power of $p$ dividing $n$.

The $N$ consecutive exponents in $(-N/2,N/2]$ give a basis by shifting the ordinary monic remainder basis.
Reduction commutes with taking this representative, so $r_N(-Q)$ reduces to $B$ and the cut retains every required residue.
For the quartic the trace discriminant is $13$, and the negative value of $y^2-4$ at the smaller real embedding forces the second quadratic extension.
The larger trace lies in $(2,5/2)$, so exactly one root lies outside the circle and it is in $(1,2)$.
The fifth power permutes the reduced traces, and its square permutes the roots over each fixed trace.
Thus the fourth iterate fixes all roots and their orders divide $624$.
There are arbitrarily large multiples $n$ of $624$ prime to five.
The centered block has constant coefficient $[4]_5=-1$, so adding five once gives the required $E_0=4$.
The fixed block, geometric quotient and $I(1/(1-X^j))\le\log2$ for $j>0$ bound $I(Q_0/5)$ uniformly, with $r_N(-Q_0)=B_E$.

In the first perturbation $u=\lfloor(M-n)/2\rfloor$ grows linearly and $M+u-1<5n/2$ since $M<2n$.
Its lower exponent exceeds $n$, so no folding or overlap with $B_E$ affects the coefficient $-5u$ at $M$ in the remainder.
For the second perturbation $k/n\to\kappa/5$ and $u/n\to1/20$.
Thus $0<k-u+1\le k+u-1<n/2$ eventually and $n<5k\le M<5(k+1)$.
The two reflected blocks of $Z$ are disjoint, and $X^n Z$ is supported strictly inside $[0,2n)$.
Both halves of $\widetilde E$ lift the required traces, and exact repetition would force $1+X^n$ to divide the nonzero $Z$ of span below $n$, since $X$ is invertible modulo $1+X^n$.
Hence this is a genuine two-period choice.
The added difference $5(Z(X^5)-Z)$ preserves (1) and has all exponents of absolute value below $N/2$.
In the remainder $B_E+5Z-5Z(X^5)$ only the last term reaches $5k$ after truncation.
Its coefficient there is $-5u$ from the central coefficient of $D_u^2$, and every larger positive multiple of five is removed.

In each case $I(D_u)\le2\log2$ bounds the added cost after division by five through the product and sum inequalities and invariance under reversal and powering.
After the cut and division by five the leading coefficient has modulus $u$.
A Laurent shift and the root formula give $I\ge m\ge\log u$ for the resulting polynomial, proving divergence.
Subtracting the respective perturbations recovers $Q_0$ at bounded cost.

### Records and source evidence

The ceiling $\log2$ bounds the coefficients in degree $j$ by $2\binom ji$ at position $i$, including the leading coefficient.
Finiteness at bounded degree forces $d\to\infty$ on shrinking strict records.
Strict decrease rules out a zero root and a lower-degree positive factor, and Smy71 applies eventually below its strict multiplicative threshold.
Reciprocity then gives constant term one and inversion pairs the roots without fixed points.
If $L=\mathbb Q(\alpha^j)$ were proper in $K=\mathbb Q(\alpha)$, extensions of each embedding of $L$ would give equal moduli on $\alpha$.
The norm $\gamma=N_{K/L}\alpha$ would be a lower-degree unit with $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$ for its minimal polynomial $P_\gamma$, contradicting strict decrease even at equality.
This verifies the tail hypotheses of (5).
Taking logarithms in (2) gives $\log(1/\mu)\le36H+O(1)$.
The separate degree obstruction uses (3), and subtracting $pJ$ with the proposed support preserves (1) and costs at most $I(J)+\log2$ beyond $h$.
The examples leave existence of such low-cost adjustments on shrinking records open.

I found the direct source identifications and applicability sufficient at the inspected levels.
Den09 supplies the probability normalization and Hay59 (1.2) supplies the root calculation with integrable boundary zeros after removing monomials at zero.
Bel17 supplies the integral cyclotomic factorization, and BS13 Theorem 2.1 is used at statement depth.
I checked the cited Claim decisions and applicable finding bindings after the initial examination.
The mathematical texts of C904 v309 and C1028 v7 through their last prose lines with one final LF match the reviewed hashes in R2861 and in R3314 and R3315 respectively.
For C147 v202 that comparison did not recover the R1478 digest.
The direct phase argument above establishes the precise upper estimate used here independently of that historical match.

I retain the source limits of C1028 v7, including the two Witt steps underlying the asymmetric estimate, the reported build and external checks, export fidelity, release correspondence and the checkers' trusted foundations.
The individual degree bound from Vou96 is used at statement depth.
The earlier compression input retains the direct checks of the analytic denominator and entropy estimates reported there with the historical R1473 digest unmatched.
The Smy71 inspection separates the constant case in the coefficient lemma, and the proof uses the fractions only when the initial coefficient has modulus strictly below one.
I used local inspection evidence and did not repeat the external proofs, run formal kernels or re-audit the complete upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1028_v13.md#origin) | I checked how trace cancellation and sampling motivate the proposed transfer. |
| [Finding](#finding) | [C1028 v13 statement](../../claims/Yin_C_G1028_v13.md#statement) | I checked (1)–(6), the normalization, the two additional hypotheses in (5), the scope of (3) and both truncation assertions. |
| [Finding](#finding) | [Periodic series](../../claims/Yin_C_G1028_v13.md#period) | I checked the bilateral traces, divisibility and support for every period and every lift in (6). |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G1028_v13.md#poles) | I checked integrality, disjointness, both residues, the exact height and the full pole class in (2). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G1028_v13.md#moment) | I checked the half moment, the primitive presentation, sublevel integration and the choice of exponent in (7). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1028_v13.md#sampling) | I checked (8) and (9) with constants uniform down to arbitrarily small positive exponents. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G1028_v13.md#transfer) | I checked the exact complex grid values, the error in (4), coefficient recovery and the application giving (5). |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G1028_v13.md#center) | I checked every coefficient range, both signs and the endpoint adjustment for prime-divisible periods. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1028_v13.md#cut) | I checked the quartic, the period, both perturbations, the unequal trace blocks and the surviving leading terms. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1028_v13.md#limits) | I checked the record hypotheses, the two exclusions and the conditional adjustment for general lifts. |
| [Finding](#finding) | [C992 v27](../../claims/Yin_C_G0992_v27.md#grid) | I used the reciprocal expansion before the sampling step. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#period) | I checked the Vandermonde criterion on all reduced roots with their multiplicities. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint torus and projective coefficient normalizations in (1). |
| [Finding](#finding) | [C904 v309 hypotheses](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height domain for a pair of rational Laurent polynomials. |
| [Finding](#finding) | [C904 v309 pole bound](../../claims/Yin_C_G0904_v309.md#orders) | I used (7) for the primitive polynomial of all simple nonzero nontorsion poles. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the common support and coefficient bounds over the original field. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel identity before (10), independently of the pencil modulus. |
| [Finding](#finding) | [C904 v332](../../claims/Yin_C_G0904_v332.md#height) | I checked the scaling and sublevel argument of (18) for the new pair. |
| [Finding](#finding) | [C147 v202](../../claims/Yin_C_G0147_v202.md#grid) | I verified the upper phase comparison in the proof of (1) with grid zeros allowed. |
| [Finding](#finding) | [C1028 v7 bound](../../claims/Yin_C_G1028_v7.md#statement) | I matched (1) with the shifted Laurent numerator, signed cyclotomic denominator and original prime. |
| [Finding](#finding) | [C1028 v7 qualifications](../../claims/Yin_C_G1028_v7.md#sources) | I retained the external verification assumptions and the recorded limits on the earlier compression arguments. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) over all integer competitors, including equality in norm descent. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked the reduction to reciprocal units of full power degrees on a tail. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and probability Haar measure in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficient, multiplicities and Laurent shifts. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) with boundary zeros for polynomial, rational and disk means. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on page 556 for imaginary frequencies and sets of positive relative length. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the signed factorization at order $2n$ using Theorem 7 on page 6. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the inherited record reduction. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the recorded qualification at constant functions. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#conclusion) | I checked the stated scope of the asymmetric estimate inherited through C1028 v7. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#verification) | I checked the evidence limits on both intermediate Witt inputs. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the statement-level scope of Corollary 2 in the inherited estimate. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the reviewed coverage of the presentation and whole pole classes in C904 v309. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | I compared the bound and its binding with the current argument and retained the digest limitation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record and norm descent coverage for C933 v35. |
| [Finding](#finding) | [R3314](Yin_R_G3314_v1.md#finding) | I checked the scope of the inequality for every prime above the degree and its source assumptions. |
| [Finding](#finding) | [R3315](Yin_R_G3315_v1.md#finding) | I checked the second review of the same bound, its uniformity and inherited evidence limits. |
