---
author: Yin
---

# The leading logarithmic cost of retaining a subset of the poles

## Finding

I found no unresolved gap in (1)–(10) of [C904 v337](../../claims/Yin_C_G0904_v337.md#statement) under its stated hypotheses.
In particular the coefficient of $\log n$ in (4) is one even when the coefficient field varies, and (5) covers the entire range of $V$.
The conclusion concerns the reduced denominator on the chosen original roots and is conditional on a sequence of shrinking strict records.
It gives no existence assertion for those records, no growing bound for whole halves and no Task verdict.

I completed this review at 2026-12-30T19:03 UTC for Sheng Yin, the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed file, the mathematical scope, the research context and notices of earlier adoptions.
I formed my initial findings from the candidate and the cited mathematical sections with assessments withheld.
I then compared the relevant input decisions, review findings, source records and contextual references.
I used no development dialogue or author defense.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v337.md` at SHA-256 `FE073BDDC427C021498354C9597C8A3600020705A539F198A28DCF2BC6672CD5`.
This digest fixes the scope before any later assessment or edit.

### Records, halves and the objective

The strict minimum in C933 v35 includes same-degree competitors and uses total logarithmic measure with the leading coefficient.
Below $\log 2$ a minimizer has unit leading and constant coefficients in absolute value after exclusion of a removable zero.
A proper factor of positive measure would contradict the strict decrease by additivity and nonnegativity.
Smyth's strict threshold applies eventually to the monic irreducible minimizer, giving reciprocity and constant coefficient one.
For a root $\alpha$, set $K=\mathbb Q(\alpha)$, $F=\mathbb Q(\alpha^j)$ and $\gamma=N_{K/F}\alpha$ for $j>0$.
The extensions of each embedding of $F$ agree on the modulus of $\alpha$, giving $\mu=[F:\mathbb Q(\gamma)]m(\gamma)>0$.
A degree drop would therefore give a forbidden lower-degree unit.
The hypotheses of v336 apply with its prescribed representatives, including a canonical half per block in the oriented case.
Writing $k_B=|S\cap B|$, summing the $b$ equal contributions in each half gives $V=n-\sum_B k_B^2/b$, between $n(1-n/b)$ and $n$.

Each embedding of the splitting field extends with the same multiplicity by separability, including when the larger number field is nonnormal.
Transitivity therefore gives inclusion probability $n/d$ at each root and $M=n\mu/d\le\mu$.
Both complex embeddings of a conjugate pair count.
Monicity of $D$ and integrality of both coefficient lists give joint maximum one at every finite place.
At infinity $\log\max(|Y^\sigma|,|D^\sigma|)=\log|D^\sigma|+\log^+|Y^\sigma/D^\sigma|$ almost everywhere, so the joint height is $I+M$.
The logarithms of nonzero Laurent polynomials are integrable even at circle zeros.
Every selected root is a unit, so the product of the evaluations is a nonzero algebraic integer and its absolute norm gives $\mathcal R(Y)\ge0$.
Shifting the least exponent to zero preserves the circle modulus and multiplies that product by a unit of absolute norm one.

### Complex obstacles in (6) and (7)

The energy in C933 v212 already includes the degree divisor, so its quadratic form corresponds to $E/n$ here.
For each reflected root $a=x/\max(1,|x|)^2$ the nonconstant part of its logarithm is $\kappa$ convolved with its Poisson probability, allowing a boundary atom.
Square summability of $-1/(2|j|)$ for $j\ne0$ gives the boundary formula in $L^2$ by radial limits.
The sum of these probabilities has mass $n$, giving $2\mathcal D u=1-\omega/n$ including the zero mode.
Averaging $T_t\mathcal D u$ for $0<t<s$ subtracts a positive measure from $1/2$, and the result $L_su$ is an $L^2$ function.
Thus the upper bound holds almost everywhere even for boundary roots.

The squared differences for $L_s$ decrease under truncation from above and their forms increase to $E/n$ as $s$ decreases to zero.
The truncated order interval is weakly compact since $u\in L^2$ and $\max u$ is finite.
Finite Fourier sums give weak lower semicontinuity, and the constant upper endpoint gives finite cost.
For a competitor $v$ of finite energy put $c=(u-v)_+$ and $w=v+c$.
Disjointness gives $\langle c,L_s(w-u)\rangle=-\langle c,T_s(w-u)\rangle/s\le0$.
Consequently $E(w)/n\le E(v)/n+\int c\,d\nu$ by passage to the limit.
The change in the negative mean pays exactly this allowance while the positive part is unchanged, proving the unconstrained minimization used in (7).

The two right derivatives bound the residual functional by the integral of the absolute direction on contact after division by $R+1$ and subtraction of the strict-set integral.
The positive-part quotients are dominated by the absolute direction, so the inequalities extend by density to real $L^1$.
Testing indicators yields $0\le p=1-2\mathcal D h\le R+1$ and saturation on $\{h>u\}$.
The constant mode gives mass one and the other modes give $h=m_Q+\delta+n\kappa*p$.
Translation continuity in $L^1$ of the kernel against bounded $p$ gives continuity, hence pointwise domination off the boundary zeros and automatically at them.
Parseval gives $\int ph\,d\nu=m_Q+\delta-2E(h)/n$, while saturation gives $\int p(h-u)\,d\nu=(R+1)\delta$.
Subtraction proves the last identity of (7) for arbitrary complex coefficients without conjugation symmetry.

### Uniformity of the trial and the energy estimate

The squared slack in the trial inequality is $(1-r)(1-r|y|^2)\ge0$.
This gives a majorant with mean excess $nt/2$, and the two Fourier signs give
$$
2E(v)=\sum_{k\ge1}\frac{r^{2k}}k\left|\sum_i a_i^k\right|^2
     =-\sum_{i,j}\log|1-r^2a_i\bar a_j|.
$$
The series is absolutely convergent at each trial radius.
Concavity gives $1-e^{-2t}\ge t/2$ for $0<t\le1$.
For distinct roots the disk distance comparison has squared slack $(1-|x_i|^2)(1-|x_j|^2)$ inside the disk, reflection reduces the exterior case to it, and the mixed case gives equality.
Using the trial inequality at $r^2$ costs $t$ per ordered pair.
The differences of the original roots have nonzero integral norms, so the negative logarithms of their moduli have nonpositive embedding means.
The two normalizing logarithms contribute $2(n-1)M$ in total.
I obtain
$$
2\overline{X_R}\le\log(2/t)+(n-1)t+2(1-1/n)M+Rnt.
$$
Both $nt$ and $Rnt$ are at most one, proving (8) with an absolute remainder for every $R>0$.

For $R\ge L^{-1}$ the quotient $\log\max(1,R)/R$ stays bounded, so (8) gives $\bar\delta=O(L^2)$ even for unbounded $R$.
When $V\ge\sqrt n$, this is eventually at most $(\log V)^3$.
Majorization makes this mean excess the exact mean absolute error in v336, which allows distinct real approximations at all embeddings.
Its energy includes both signs and has no degree divisor, giving $2\overline{E(h)}/n\ge A-O((V/n)\log L)$.
For $R\le L^2$ in this range, subtraction from (8) gives $2R\bar\delta\le L-A+O(\log L)$.
Since $A\le L$, the error is absorbed by a constant times $\Delta$, proving (9).

### Mixed evaluation and the two lower bounds

In v334 (8) the shifted numerator has degree exactly $qn$, the majorant constant is $m_Q+\delta$, and the bounded probability density is the one at this embedding.
The kernel satisfies $\kappa(z\bar w)=\kappa(w\bar z)$, and the absolute kernel integral against the density and the numerator root measures is at most $qn\|p\|_\infty\|\kappa\|_1$.
Thus the mixed pairing uses Fubini even for a nonsymmetric density.
Every numerator root on the boundary avoids the zeros of $Q$, and the reflected distance comparison supplies the evaluation inequality.
The numerator leading coefficient contributes its full logarithm on both sides after division by $n$, including for constant numerators.
Subtracting (7) gives the terms $2E(h)/n+(R-q)\delta-(1+q)m_Q$ in addition to the normalized evaluation sum.
The difference of logarithms is taken on the complete quotient separately at each embedding.
Bounding its integral against $p$ by $R+1$ times the positive-log integral there and then averaging proves (10).

At $R=1+q$, adding $(2+q)M$ to both sides leaves the extra nonnegative $\bar\delta+M$ on the right, giving (1) with no upper restriction on $q$.
In the range of (9), dropping $R\bar\delta$ and charging $q\bar\delta$ gives (2).
For $V/n\to1$, $\log V=L+o(1)$ and $\log L\le\Delta=o(L)$.
The prescribed maximum for $R$ tends to zero and satisfies $q\Delta/R\le\sqrt{q\Delta L}=o(L)$, also at $q=0$.
Moreover $q\Delta=o(L)$ implies $(1+q)M=o(L)$.
Division by $L+\mathcal R(Y)\ge L$ makes the error relative in (3) uniformly for arbitrarily large evaluation terms.

### The infimum and unrestricted variation

For $0\le q\le C$ the same choice with $C$ in place of $q$ controls the error simultaneously for every numerator and field.
Extension repeats the embeddings of existing data equally, and all constants for new data are independent of the extension degree.
The lower bound therefore passes to the varying-field infimum for each sequence with $V/n\to1$, in particular whenever $n=o(b)$.

The polynomial $D'$ has integral coefficients, leading coefficient $n$, span at most $n-1$ and nonzero values at the simple roots.
For $a(z)=zQ'(z)/(nQ(z))$ the inner and outer root groups have weights at most one.
Each nonempty group uses a normalized analytic average $H$ with $\Re H\ge1/2$ and $H(0)=1$.
The principal square root has mean real part one on inner circles, so Fatou bounds the half moment by $\sqrt2$ at the boundary, also after conjugating the circle variable.
Subadditivity including the exterior constant gives $\int |a|^{1/2}\,d\nu\le1+2\sqrt2\le4$ even with an empty group.
Since $\log^+(n|a|)\le L+2\log(1+\sqrt{|a|})$, concavity gives $I\le L+2\log5$.
This verifies the leading coefficient in (4) for every fixed $C\ge1$ without assuming attainment of the exact infimum.

The nearest union is obtained by minimizing separately in each half.
Its distance is $\sum_B\min(k_B,b-k_B)\le2V$, which suffices for $V<\sqrt n$ including zero.
Otherwise $\log V-O(\log L)\ge L/4$ eventually, so (1) gives (5) with the stated dependence when $I$ and $q$ are bounded.

### Source evidence and limits

I checked the selected decisions and the indicated parts of the earlier findings against their bindings.
The nine input Claim bodies through their final mathematical line match the earlier review digests before assessment sections.
I used the established v336 energy theorem and record and block inputs at those interfaces.
I did not re-audit their full upstream chains.

The retained Den09 and Hay59 inspections support the probability integral and the centered Jensen formula including circle zeros.
Here $Q(0)\ne0$, and removing a monomial gives a nonzero center value for the numerator.
The centered corollary and the recorded proof address the defective electronic theorem display in Hay59.
The Rin26 locator and the earlier inspection identify the maximum argument of Lemma I.1.3 on pages 7–8.
The dimension restriction in Theorem I.1.1 stays outside the proof.
I found the source evidence adequate for these uses and checked the local extension directly.
I relied on the cited local inspections for the original publications and performed no new full source audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v337 context](../../claims/Yin_C_G0904_v337.md#origin) | I checked the signed cancellation question and restriction to the original poles. |
| [Finding](#finding) | [C904 v337 statement](../../claims/Yin_C_G0904_v337.md#statement) | I checked all hypotheses, the two averages, the height identity and the quantifiers in (1)–(5). |
| [Finding](#finding) | [Complex polynomial](../../claims/Yin_C_G0904_v337.md#cap) | I checked the minimum in (6), the density, saturation and both pairings in (7). |
| [Finding](#finding) | [Trial](../../claims/Yin_C_G0904_v337.md#upper) | I checked the radial factor, Fourier sum, norm signs and absolute remainder for all positive parameters in (8). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0904_v337.md#variation) | I checked the mean error required by v336 and the parameter ranges for the energy bound and (9). |
| [Finding](#finding) | [Degree cost](../../claims/Yin_C_G0904_v337.md#lower) | I checked the Laurent shift, mixed evaluation, order of averaging, (10) and the deductions of (1)–(3) and (5). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment and both sides of the varying-field infimum in (4). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness through the given degree, reciprocity, units and the degree of every positive power. |
| [Finding](#finding) | [C904 v336](../../claims/Yin_C_G0904_v336.md#statement) | I checked the half counts, the error threshold and the unnormalized energy estimate for separate majorants. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the block size and the representative convention underlying the halves of v336. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#subset) | I checked the norm argument and the marginal inclusion probability for each root. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the equal extension counts used in v331. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height convention on the given Laurent pair. |
| [Finding](#finding) | [C933 v212 formulation](../../claims/Yin_C_G0933_v212.md#statement) | I compared the degree normalization and the original symmetry condition in (1)–(2). |
| [Finding](#finding) | [C933 v212 contact](../../claims/Yin_C_G0933_v212.md#contact) | I checked the Poisson truncation and the variations used in the complex extension. |
| [Finding](#finding) | [C904 v334 factors](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected Poisson probabilities, atoms and the Fourier convention. |
| [Finding](#finding) | [C904 v334 mixed estimate](../../claims/Yin_C_G0904_v334.md#mixed) | I checked the distance comparison for (8) of v337 and the mixed inequality for (10). |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#weights) | I checked the use of (9) for a subset with equal weights and possible circle roots. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the v1 Section 1 convention for normalized integration, leading coefficients and circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) and the electronic display qualification. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | I identified the cited Hexagon preprint 2612.06106v1. |
| [Finding](#finding) | [Rin26 method](../literature/Rin26/readme.md#obstacle) | I checked the recorded method scope on pages 7–8 and the rank restriction of Theorem I.1.1. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 used for the tail in C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I confirmed the scope of the published 1971 inspection on pages 169–175. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic-zero splitting field and conjugate orbit statements used for transitivity in v331. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and norm descent checks for C933 v35. |
| [Finding](#finding) | [R2943](Yin_R_G2943_v1.md#finding) | I checked coverage of the v336 halves, embedding errors, energy and uniformity. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I compared the pure lifts and the choices of representatives in C995 v1. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I compared the embedding and norm calculations in v331. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the coverage of extension multiplicities in v313. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I compared the pair height normalization in v309. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | I checked the earlier obstacle scope and the recorded inspection of Lemma I.1.3. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the reflected factors and nonsymmetric integral in v334. |
| [Finding](#finding) | [R2938](Yin_R_G2938_v1.md#finding) | I compared the principal square root estimate in v333. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited individual decision solely for the scope of the review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and the total logarithmic measure convention solely to delimit this finding. |
| [Finding](#finding) | [S48 context](../../strategies/Yin_S_G0048.md#residue-sums) | I identified the question about cancellation after adding a polynomial solely as context. |
