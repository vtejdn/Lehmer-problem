---
author: Yin
---

# Independent review of the factor gap for mixed trace equations on a cycle

## Finding

I found no gap in the full argument of [C1021 v2](../../claims/Yin_C_G1021_v2.md#statement) for all $r\ge5$ and all sufficiently large common exponents $d$.
The constants are uniform in the period, solution, choice of lift and irreducible factor.
The proof gives a gap for this family and leaves the fixed smaller exponents with unbounded period unresolved.
This intermediate review makes no Task decision.

I recorded this finding for Sheng Yin at 2027-01-01T02:32 UTC as an isolated AI reviewer with no role in developing the proof.
I checked the entire working file with SHA-256 `BCAF2AEA9397EFEC89A2736B79DAE2E754A28C98D23707437ACC988B26A9D28A`.
The digest identifies the candidate alone.
I formed my initial findings from the supplied question, the fixed proof and the cited mathematical passages before checking the input selection and source inspection records.
I used no prior project verdict, proposer discussion or author defense.
I checked the external statements and their applications through the cited local source records without reopening the original papers or auditing their proofs.

### Coordinates, measure and the choice of a lift

The recurrence gives $C_d(T(z))=T(z^d)$ and leading term $X^d$ by induction.
The strict degree decrease holds already at $d=3$.
For two distinct reducible variables the displayed powers are disjoint, and the second power remains available termwise after the first replacement.
Induction therefore gives the same reduced sum from either choice, including cancellations by linearity.
Reduction kills every polynomial multiple of each relation and fixes each bounded monomial, proving freeness over $\mathbb Z$ as well as spanning.

Evaluation supplies a left eigenvector since it takes the unit to one.
Conversely each successive eigenspace is nonzero over $\mathbb C$ and invariant under the remaining commuting operators.
Applying the relations to a common eigenvector produces an actual solution even if the quotient has nilpotents.
For $N=d^r$ the extreme terms of $W^NP_j(W+W^{-1})$ are $W^{2N}$ and $1$.
Thus every root is a unit and a lift, and every irreducible factor is a minimal polynomial up to sign.
The repeated roots over trace $\pm2$ are torsion.

Removing zeros at zero preserves the boundary integral.
The centered Jensen correction cancels the negative interior logarithms in the constant term, with zero correction at integrable boundary zeros.
This gives the total natural logarithmic measure including $\log|a|$ and multiplicities.
For a unit the signed logarithms sum to zero and the finite places vanish.
Equal extension counts of embeddings give $m(p_z)=n h(z)$ for $n=[\mathbb Q(z):\mathbb Q]$.
This derives the degree factor independently of the height sentence questioned in Den09.
A nontorsion unit has $n>1$ and a monic noncyclotomic irreducible polynomial, so Dim19 gives $nH(z)\ge\log(2)/4$ since $H$ dominates the logarithm of the house.

At an embedding attaining $H_*$ the two summands in the powered trace have moduli $e^{dH_*}$ and $e^{-dH_*}$ in some order.
Moving the smaller term to the right bounds $e^{dH_*}$ by $7e^{2H_*}$, giving both estimates in (3).
The finite minimum of $h/H$ over nontorsion lifts is defined by the positive house bound whenever such lifts exist.
A relation $z^m=\xi A^n$ scales both quantities by $|n/m|$ at the level of the absolute logarithms in a common field.
Every commensurate lift therefore ties for the minimum, and maximizing $H$ among those tied gives $H(z)\le H(A)$ for each such lift, including its inverse.

### The two torsion translates

Bil97 applies to the fixed closed Laurent varieties in dimensions four and six, including reducible varieties and zero-dimensional torsion translates.
The sum of the coordinate heights bounds the projective height even with repeated coordinates.
On $V_0$ the term $dh(A)$ is at most $3\log(7)\lambda(A)$ and the other three heights sum to at most $3\log(7)/(d-2)$.
Under $\lambda(A)<c$ and the first threshold each contribution is below $\eta(V_0)/2$.

The character of $Y$ is nonzero and distinct from its negative.
A match with $D^{\pm1}$ would give a commensurate lift of size $dH(A)$.
After orienting $B,C$, a product match makes $BC$ a torsion multiple of $A^d$.
If $B^mC^n$ is torsion for a nonzero pair, then $m=n$ is excluded by this product.
Dividing $(BC)^n$ and $(BC)^m$ by that torsion value gives $B^{n-m}$ and $C^{m-n}$ respectively.
This includes either exponent being zero and makes each lift torsion or commensurate with $A$.
The resulting $dH(A)\le H(B)+H(C)\le2H(A)$ is impossible.

Independence of $B,C$ at the point now implies independence of their character vectors since a vector relation would give a torsion value there.
The four signed product and quotient vectors are distinct.
The two unmatched quotient terms exhaust $T(D)$, forcing $D=-B/C$ up to inversion by coefficient comparison.
The remaining coefficient gives $A^d=BC$ exactly.
Raising $A^m B^n$ to power $d$ gives $B^{m+dn}C^m$, proving pointwise independence of $A,B$ modulo torsion.
These comparisons use the character argument in C853 directly and require no finite-sum height conclusion from it.

At $i-1,i+1,i-2$ the trace inputs are respectively $(D,A,E)$, $(A,R,B)$ and $(E,B,G)$ with the last entry added after taking traces.
Since $D=-U$, they give $P,Q,Z$ as displayed and $Z=(-1)^dT(U^d)$.
For $r=5$ the equalities $E=R$ and $G=C$ account for both repetitions, and for $r=6$ only $G=R$ repeats.
All seven positions are distinct thereafter.
Inverting a repeated label preserves every trace in these substitutions.
The sum and product of $T(uv),T(u/v)$ give the quadratic with constant term $P^2+Q^2-4$ for $u=B^d,v=C^d$.
Its root $sZ$ gives precisely (6).

Only the cubic is imposed on $V_s$.
The height bound $6H_*$ follows from $U=-D$ and works for both signs.
On each maximal translate with dependent vectors choose a single nonzero relation $(p,q,k)$ before varying $d$.
At an eligible point it yields the torsion value $A^{p-dk}B^{q+2k}$, forcing $p=dk$ and $q=-2k$.
If $k=0$ then $p=q=0$, contradicting the choice of relation, and otherwise only $d=p/k$ is possible.
Finiteness for both signs therefore gives a common cutoff.
This proves independence of the three characters on the translate despite the pointwise relation $U=B^2/A^d$.

### The compact slice and both phase cases

A nonzero rank-three minor gives independent real affine coordinates $a,b,t$ on the cover, with the remaining parameters free.
This allows arbitrary real variations even for a nonprimitive character of $U$.
Expanding (6) gives (7) for both parities.
At $t=0$ one has $P=T(E)$.
If $|Q|>2$, then $P=\pm2$ and $\cos a\ne0$.
The derivative of the extremal trace vanishes, leaving $P_t=4\cos a$.
This changes the sign of $P^2-4$ while $Q^2-4$ stays positive.
Thus (8) holds, and a transverse crossing of $Q=\pm2$ likewise forces $P=\pm2$ by continuity.

When $\rho$ depends only on $a$, taking $b=0,\pi$ forces $\cos a\cos\rho=0$, so continuity gives (9).
Otherwise $a,\rho$ are independent slice coordinates.
At their common zero the affine $b$ is $\pi$ modulo $2\pi$ for every remaining parameter, forcing all remaining slopes to vanish.
The two axial evaluations at $\pi$ make both slopes odd integers, and the upper bound near zero gives $m^2,n^2\le2$.
Solving for $\rho$ gives (10) after possible inversion, which preserves $Q$.

For (10) with $q\ne0$, along $b=-2\epsilon a$ at $t=0$ I obtain $Q=-2$ and $Q_t=-4q\cos a\sin a$.
For fixed $w$ the forced values $P=\pm2$ have a common sign on both sides of zero by continuity through zero.
The quadratic coefficient of the product in (7) is $128Pq\cos^2 a\sin a$, negative for one choice of side.
This contradicts (7) at small nonzero $t$.

For (9) with $q\ne0$, setting $b=t=0$ gives $Q=2$ and $Q_t=-4\eta q\cos a$.
Where $\cos a\ne0$ one obtains $P=\pm2$, $Z=sP$ and $T(G)=(s-2)P$.
Odd $d$ gives modulus six.
For even $d$ the phases of $E,G$ are constant modulo $2\pi$ along an open $a$ interval since both values are signs.
Their affine slopes in $a$ thus vanish everywhere, making $Z$ independent of $a$.
The quadratic coefficient in $X=T(A)$ is $T(U)^2+T(R)^2+sT(U)T(R)Z$.
Its vanishing gives $|Z|\ge2$ on the dense set where $\sin t\sin(qt)\ne0$.
At $X=0$ the roots for $sZ$ are $T(EB),T(E/B)$, giving $|Z|\le2$ for the same fixed $b,t,w$.
Continuity gives $Z^2=4$ on the compact part.

### Return to the algebraic point and uniformity

A Laurent identity on the compact part has zero Fourier coefficients in the original monomial parameters and holds throughout the translate.
This transfers $Z^2=4$ to the point, forcing $U^d=\pm1$ in contradiction to independence of $B,C$.
For $q=0$ in (9) the transferable identity is $Q=T(B)$, forcing $C^d=B^{\pm1}$.
For $q=0$ in (10) it is $Q=-T(A^2B^\epsilon)$, since the other product trace cancels $T(B)$.
The two inverse roots then give $A^{d^2-2\tau}B^{-d-\epsilon\tau}=-1$ with $\tau=\pm1$, impossible by independence of $A,B$.
The discriminant inequality and phase derivatives are used only on the compact part.

The two height thresholds and finite exceptional list depend only on the three fixed varieties.
Excluding a minimum below $c$ proves the ratio bound for every nontorsion lift.
Multiplication by its own degree and the house estimate give the claimed $c\log(2)/4$ for each factor regardless of multiplicity.
Bounded periods and the remaining bounded exponents give a finite list.
The proof yields no numerical cutoff or reduction from general integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1021_v2.md#statement) | I checked all quantifiers, both bounds and the interpretation of irreducible factors. |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G1021_v2.md#origin) | I checked the trace identity motivating the proof and treated the historical references as context. |
| [Finding](#finding) | [Coordinate polynomials](../../claims/Yin_C_G1021_v2.md#coordinates) | I checked reduction over the integers, joint eigenvalues, reciprocity and the identification of all lifts. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1021_v2.md#heights) | I checked degree normalization, the two estimates in (3) and the extremal choice among ratio minimizers. |
| [Finding](#finding) | [First translate](../../claims/Yin_C_G1021_v2.md#first) | I checked the fixed height threshold, both possible matches and the exact signs in (5). |
| [Finding](#finding) | [Neighboring equations](../../claims/Yin_C_G1021_v2.md#cubic) | I checked the repeated positions, parity, cubic elimination and finite exclusion of dependent translates. |
| [Finding](#finding) | [Compact slice](../../claims/Yin_C_G1021_v2.md#slice) | I checked the affine coordinates, discriminant, crossings and extension of Laurent identities. |
| [Finding](#finding) | [Phase classification](../../claims/Yin_C_G1021_v2.md#phases) | I checked both ranks on the slice and the odd slope restrictions. |
| [Finding](#finding) | [Mixed phase](../../claims/Yin_C_G1021_v2.md#crossing) | I checked the trace cancellation and the quadratic coefficient for opposite signs of the angle. |
| [Finding](#finding) | [Phase depending on one parameter](../../claims/Yin_C_G1021_v2.md#constant) | I checked both frequencies, both parities and the two bounds on the last trace. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G1021_v2.md#scope) | I checked the order of the choices, the factor bound and the remaining range of exponents. |
| [Finding](#finding) | [C853 v1, §1](../../claims/Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | I checked the torsion multipliers, linear independence of distinct characters and the consequence of a shared vector. |
| [Finding](#finding) | [Den09 U001, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading coefficient and zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary terms in the TIFR electronic edition, Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [Bil97 U001, heights](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the published height convention on p. 465 and its use for units and fixed tuples. |
| [Finding](#finding) | [Bil97 U001, Theorem 5.1](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | I checked the published statement on pp. 474–475 as recorded for the complement and the finite maximal translates. |
| [Finding](#finding) | [Smy08 U001, house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the unit’s record of the Dim19 v1 bound and the distinction between the house and total measure. |
| [Finding](#finding) | [Dim19 v1, Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I checked the application of the p. 1 statement of arXiv:1912.12545v1 through the cited house record, with no direct PDF inspection. |
