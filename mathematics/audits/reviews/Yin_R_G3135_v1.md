---
author: Yin
---

# Independent review of the uniform gap for factors from mixed trace cycles

## Finding

I found no gap in the full proof of [C1021 v2](../../claims/Yin_C_G1021_v2.md#statement).
For every cycle length $r\ge5$ and every common integer exponent $d\ge d_0$, the same $c>0$ works for every solution and every nontorsion lift.
The proof gives $h(z)\ge cH(z)$ and total logarithmic measure at least $c(\log 2)/4$ for each corresponding irreducible factor, independently of degree and multiplicity.

I completed this review for Sheng Yin at 2027-01-01T02:34 UTC as an isolated AI reviewer with no role in the development or repair of the proof.
I checked the entire working file with SHA-256 `BCAF2AEA9397EFEC89A2736B79DAE2E754A28C98D23707437ACC988B26A9D28A`, including the origin, statement, all eight argument sections and final scope.
I first formed my findings from the candidate and the mathematical passages of its cited inputs with assessment histories withheld.
I then checked the input status, source evidence and the cited context at the points of use.
I used no earlier project verdict, proposer discussion or author defense.
This finding concerns the intermediate claim alone.

### Coordinate ring and embeddings

Substituting $T(z)$ in the recurrence gives $T(z^{n+1})$ from $T(z)T(z^n)-T(z^{n-1})$, and the leading term of $C_n$ is $X^n$ for $n\ge1$.
For $d\ge3$ each replacement strictly lowers total degree, including the quadratic neighbor product.
Two choices in the same variable give identical terms.
For distinct variables the unreplaced power survives in every term, so induction in smaller degree gives the same normal form of $M f_j f_k$ in both orders.
The linear reduction fixes the bounded monomials and vanishes on all monomial multiples of the relations, which proves integral freeness of rank $d^r$.

Evaluation gives a nonzero left eigenvector since it takes the unit to one.
Conversely each successive common eigenspace remains invariant under the remaining commuting matrices, so any specified eigenvalue extends to a joint eigenvalue tuple satisfying the relations.
This argument also works for a nonreduced quotient.
Only the leading term of $P_j$ can produce the two extreme coefficients of $L_j$, both one.
Every root is therefore a unit and is realized as a lift, and each irreducible factor is its monic minimal polynomial up to sign.

I checked the Haar probability convention in Den09 v1 and the centered formula (1.2) with the boundary argument in Hay59.
Removing the power at zero preserves the integral, and each interior correction $\log(1/|\alpha|)$ cancels its term in the logarithm of the remaining constant coefficient.
A circle zero of order $k$ gives a locally integrable singularity $k\log|\theta-\theta_0|+O(1)$ and zero correction.
This leaves $\log|a|+\sum_\ell\log\max(1,|\alpha_\ell|)$ with multiplicity.

For a unit the finite terms vanish, and the norm gives zero sum of signed logarithms over all complex embeddings counted separately.
Each embedding of $\mathbb Q(z)$ has $[K:\mathbb Q(z)]$ extensions to the common field.
Thus $h$ is half the mean absolute logarithmic modulus and $m(p_z)=n h(z)$ for $n=[\mathbb Q(z):\mathbb Q]$.
This accounts for the degree factor identified in the Den09 normalization finding.
A nontorsion unit has $n>1$ and a monic noncyclotomic irreducible polynomial, so the exact house bound of Dim19 gives $nH(z)\ge(\log 2)/4>0$.

At one embedding attaining the maximum $H_*$ for one vertex, all neighboring traces have modulus at most $2e^{H_*}$.
The reverse triangle inequality gives $e^{(d-2)H_*}\le4+2e^{-H_*}+e^{-(d+2)H_*}\le7$, hence $dH_*\le3\log 7$.
No simultaneous attainment for distinct vertices is required.
For $z^m=\xi A^n$, taking absolute logarithms at every embedding removes $\xi$ and scales both $h$ and $H$ by $|n/m|$.
Thus every commensurate lift ties the minimum ratio and has $H\le H(A)$ by the second selection criterion.
Both criteria survive inversion.

### The two uses of small height

I checked Bil97 (1) and Theorem 5.1 for the fixed closed subsets in dimensions four and six, including reducible sets and zero-dimensional torsion translates.
The maximum in the projective height is bounded place by place by the product of the coordinate maxima with one.
The complement bound is used only when the complement is nonempty.
For $c=\min(1,\eta(V_0)/(6\log 7))$ and $\lambda(A)<c$, the growing coordinate costs $d h(A)\le3(\log 7)\lambda(A)<\eta(V_0)/2$.
The remaining cost is at most $3\log 7/(d-2)$, strictly below the other half for all sufficiently large $d$.

C853 v1 has no selected assessment.
I checked its character comparison directly by restricting each Laurent monomial to a torsion scalar times a character and comparing the coefficients in the Laurent ring.
The finite-sum theorem of C853 supplies no premise here.
Since $Y=A^d$ is nontorsion, its vector is nonzero and distinct from its negative.
A match with either sign of $D$ violates the maximal choice of $H(A)$.
After inverting neighbors to match $BC$, we know initially only that $Y/(BC)$ is torsion.
If $B^m C^n$ is torsion for a nonzero pair, then $m\ne n$, and both $B^{n-m}/(BC)^n$ and $C^{m-n}/(BC)^m$ equal $(B^m C^n)^{-1}$.
Even when one exponent vanishes, each neighbor is torsion or commensurate with $A$, forcing $dH(A)\le2H(A)$.

Pointwise independence of $B,C$ now forces independence of their vectors, since a vector relation would give a torsion value.
The four signed product and quotient vectors are distinct.
Only the two $D$ terms can cancel the quotient pair.
Coefficient comparison forces $D=-B/C$ after orientation and then $Y=BC$ with scalar exactly one.
Raising $A^m B^n$ to $d$ gives $B^{m+dn}C^m$, proving pointwise independence of $A,B$.

At $i-1,i+1,i-2$ the neighbor products are respectively $-T(U)T(A),T(A)T(R),T(E)T(B)$ and the added traces are $T(E),T(B),T(G)$.
For $r=5$ the identifications are $E=R,G=C$, and for $r=6$ the sole identification is $G=R$.
All are compatible with the trace choices.
The sum and product of $T(B^dC^d)$ and $T(B^d/C^d)$ are $PQ$ and $P^2+Q^2-4$.
Since the second trace is $sZ$ with $s=(-1)^d$, the cubic follows even for a repeated root.
The repetitions and powers are needed only at the given point.

The second tuple costs at most $6\log 7/(d-2)$ because $U=-D$.
Choose one relation per dependent maximal translate of either sign before varying $d$.
Its torsion value at the point forces $p-dk=q+2k=0$ by independence of $A,B$.
A nonzero relation thus permits at most one exponent, since $k=0$ would force $p=q=0$.
Taking $d_0$ past these finitely many positive exceptions and satisfying both strict height thresholds works independently of $r$.
The resulting rank three concerns characters on the translate, even though $U=B^2/A^d$ at the point.

### Phase degeneracies and crossings

A nonzero rank-three minor remains nonzero over $\mathbb R$.
On the real cover this gives free affine coordinates $a,b,t,w$, absorbing the torsion shifts and the shift by $\pi/2$ for $U$.
This covers $t=0$ with arbitrary $a,b,w$ even for a nonprimitive character.
Only Laurent identities are carried back to the algebraic point, by uniqueness of the finite Fourier expansion in the original angles.

Expanding the cubic gives $(P^2-4)(Q^2-4)=(2Z-sPQ)^2$.
All terms are real on the compact part.
At $t=0$ we have $P=T(E)$, so $|Q|>2$ would force $P=\pm2$ and $\cos a\ne0$.
The derivative of the extremal trace vanishes, giving $P_t=4\cos a$.
Hence the product would change sign.
This proves the slice bound, and the same nonnegativity forces $P^2=4$ whenever $Q^2-4$ crosses zero there.

If the linear part of $\rho$ is proportional to that of $a$, including the zero vector, varying $b$ through $0,\pi$ forces $\cos a\cos\rho=0$.
Continuity and connectedness give one fixed sign in $R=\eta\,\mathrm i e^{\mathrm iqt}$.
Otherwise the entire fiber $a=\rho=0$ has $b=\pi$ modulo $2\pi$.
Affinity eliminates every extra direction in $b$, and the two axis values at $\pi$ make both remaining slopes odd integers.
The quadratic coefficients of the upper bound along the axes give $m^2,n^2\le2$.
Thus $e^{\mathrm i\rho}=-A^{-mn}B^n$ with $m,n=\pm1$, giving (10) after possible inversion.
This fixes the constant phase even when the new coordinates have nonintegral coefficients.

For $q=0$ the two possibilities give $Q=T(B)$ or $Q=-T(A^2B^\epsilon)$ on the translate.
At the original point the two inverse roots of the trace equation, possibly coincident, give $C^d=B^{\pm1}$ or $A^{d^2-2\tau}B^{-d-\epsilon\tau}=-1$ with $\tau=\pm1$.
These violate the respective independence statements since $d^2-2\tau\ne0$.

For (10) with $q\ne0$, fixing $w$ and taking $b=-2\epsilon a$ gives $Q=-2$ and $Q_t=-4q\cos a\sin a$ at $t=0$.
Both punctured half intervals $0<|a|<\pi/2$ force $P=\pm2$, with one common sign by continuity through zero.
The quadratic coefficient in $t$ is $(2P P_t)(2Q Q_t)=128Pq\cos^2 a\sin a$.
Choosing the side where this is negative and then fixing $a$ contradicts nonnegativity for small nonzero $t$.
This needs no crossing at $a=0$ and no uniform Taylor remainder.

For (9) with $q\ne0$, at $b=t=0$ we have $Q=2$ and $Q_t=-4\eta q\cos a$.
On $-\pi/2<a<\pi/2$ this forces $P=\pm2$, $Z=sP$ and $T(G)=(s-2)P$.
Odd $d$ would give modulus six.
For even $d$ both $E$ and $G$ are constant in $a$ on this interval, since they take only the values $\pm1$.
Their affine slopes in $a$ therefore vanish everywhere, making $Z$ independent of $a$.

For fixed $b,t,w$, varying $X=T(A)$ over $[-2,2]$ forces its quadratic coefficient $T(U)^2+T(R)^2+sT(U)T(R)Z$ in the cubic identity to vanish.
Consequently $|Z|\ge2$ wherever $4\eta\sin t\sin(qt)\ne0$, a dense set for every nonzero real $q$.
At $X=0$ the two possible values of $sZ$ are $T(EB)$ and $T(E/B)$, each of modulus at most two.
Continuity handles every omitted zero of the sine product, and the Laurent identity $Z^2=4$ then gives $U^d=\pm1$ at the point, contradicting independence of $B,C$.

### Scope and source completeness

The contradiction bounds the minimum ratio, so all nontorsion lifts satisfy the estimate and the all-torsion case is vacuous.
The factor assertion follows by taking one realized root per factor and using the full set of its conjugates in $n h(z)$.
I verified the cited source statements and their applicability, including the primary passages for Bil97 and Dim19, and accept them at that scope.
I did not re-audit the external theorem proofs.
I found no missing source input for this argument.

The [mixed equation in S85](../../strategies/Yin_S_G0085.md#mechanism) identifies the family.
The constants obtained here are existential.
For bounded lengths only finitely many polynomials remain below $d_0$.
The proof leaves unbounded lengths at those fixed exponents unresolved.
The unrestricted integer-polynomial question receives no verdict here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1021_v2.md#origin) | I matched the cancellation identity and the mixed equation to the stated family. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1021_v2.md#statement) | I checked the recurrence, both lift choices, the uniform quantifiers and the factor bound. |
| [Finding](#finding) | [Coordinate polynomials](../../claims/Yin_C_G1021_v2.md#coordinates) | I checked reduction over the integers, the full root correspondence and the unit assertion. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1021_v2.md#heights) | I checked the total measure, embedding counts, house constant, inequality (3) and minimizing choice. |
| [Finding](#finding) | [First translate](../../claims/Yin_C_G1021_v2.md#first) | I checked the first height threshold, degenerate matches, scalar signs and both independence claims. |
| [Finding](#finding) | [Neighboring equations](../../claims/Yin_C_G1021_v2.md#cubic) | I checked the short cycles, the signed cubic, the second threshold and the finite exceptions. |
| [Finding](#finding) | [Compact slice](../../claims/Yin_C_G1021_v2.md#slice) | I checked real rank, the cover, Fourier uniqueness, the discriminant and both crossing tests. |
| [Finding](#finding) | [Phase classification](../../claims/Yin_C_G1021_v2.md#phases) | I checked the dependent case and the affine slopes and constants in the independent case. |
| [Finding](#finding) | [Mixed phase](../../claims/Yin_C_G1021_v2.md#crossing) | I checked the trace relation for zero slope and the sign of the quadratic term for nonzero slope. |
| [Finding](#finding) | [Phase in one variable](../../claims/Yin_C_G1021_v2.md#constant) | I checked zero and nonzero slopes, both parities, the polynomial coefficient and the dense set argument. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G1021_v2.md#scope) | I checked the return to every factor and the limits for smaller exponents. |
| [Finding](#finding) | [Character comparison](../../claims/Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | I verified the restriction and linear independence of characters used in (4) directly. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithmic convention of v1, Section 1, pages 1 and 2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the degree factor resolves the recorded discrepancy in the height convention. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the signs and boundary terms in the TIFR electronic edition, Part I, Section 1.2, pages 3 and 4, formula (1.2). |
| [Finding](#finding) | [Bil97 height](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the local weights and the tuple estimate against formula (1) on page 465 of the published edition. |
| [Finding](#finding) | [Bil97 complement](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | I checked both conclusions of Theorem 5.1 on pages 474 and 475 of the published edition for all three fixed varieties. |
| [Finding](#finding) | [Dim19 Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I checked the hypotheses and exponent $1/(4n)$ in arXiv 1912.12545v1, page 1. |
| [Finding](#finding) | [House bound](../literature/Smy08/Yin_U001.md#smy08-house) | I verified the house convention and the scope of the later Dim19 input recorded here. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited objective solely to identify the scope of the intermediate result. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted domain solely for context. |
