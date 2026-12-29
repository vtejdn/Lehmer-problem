---
author: Yin
---

# Independent review of the cyclotomic factors in the trace construction

<a id="finding"></a>
## The classification and the allocation to the selected lift hold

At 2026-12-29T02:56 UTC I found the full argument of [C964 v4](../../claims/Yin_C_G0964_v4.md#torsion) valid at the stated parameters.
I reviewed the working text before assessment, with SHA-256 `64D5DB33348FE416005CB40B3618487FC4E3E765C51E8DAF427E05CA5EB60FE9`.
I was an isolated reviewing agent for Yin with no role in developing the proof.
I formed and reported my first findings from the claim and the mathematical text of v1 before consulting its assessment, prior review or source evidence.
I received no development discussion, author defenses or prior verdict on v4.

### The two signs

The reduction \(X^D+1\) has simple roots since \(D\) is odd, so the monic \(F\) is squarefree.
For a torsion root \(\zeta\), the reduction of its monic minimal polynomial divides \(X^D-1\) modulo two.
Thus \(\zeta^{2D}-1\in4\mathbb Z[\zeta]\) by squaring the congruence for \(\zeta^D\).
In degree \(e\) a nonzero difference would have absolute norm at least \(4^e\), whereas its conjugates have moduli at most two.
This proves the sign restriction used in v1, where each sign gives at most \(2s\) roots by the degree in \(u\) and injectivity of the \(q\)-th power on that sign class.

With \(u=\zeta^q\) we have \(u^D=1\) since \(q\) is even, and \(F(\zeta)=\zeta^D B(u^{-1})+B(u)\).
The ring \(\mathbb Z[u]\) is torsion free, so cancelling two modulo four gives a congruence modulo two before passing to the residue field.
Reduction preserves the order \(L\) of \(u\) since the full factorization of \(X^L-1\) reduces to a separable polynomial for odd \(L\).
If \(L=1\), then \(B(1)=(-1)^b\) forces the negative sign and \(\zeta=-1\) by coprimality of \(q,D\).

For \(L>1\) and the negative sign, multiplying the reduced sum by \(v^b(v+1)\) leaves \(v^{2b+1}+v^{b+1}+v^b+1\).
Its factorization forces \(L\mid b\) or \(L\mid b+1\).
Conversely, complete periods and the possible final list of all nonidentity powers are each closed under inversion, so the equality holds in characteristic zero.

For the positive sign, the constant term after division by two completes the sum from \(-b\) to \(b\), giving \(L\mid 2b+1\).
Thus \(b\) has remainder \((L-1)/2\) modulo \(L\).
The complete products cancel, and the two half products multiply to \((1-2^L)/(1-2)=2^L-1\).
Their opposite signs imply \(C(u)^2=1-2^L\).
Since \(u^2\) is also primitive of order \(L\) and generates the same field, its common minimal polynomial with \(u\) gives the automorphism needed to conclude \(C(u^2)=\pm C(u)\).
Modulo four the two signs give \(T^2+T=0\) or \(1\), respectively.
Hence \(T^4=T\), while summing the even powers gives \(T^2=v/(1+v)\ne1\).
In an algebraic closure, \(v=T^2/(1+T^2)\) belongs to \(\mathbb F_4^\times\), forcing \(L=3\).
Then \(u+u^{-1}=-1\), and the half products sum to four, contradicting the original equality.

For the negative sign, writing \(\zeta=-w\) gives \(w^D=1\), so \(u=w^q\) and \(w\) have the same order because \(\gcd(q,D)=1\).
The two groups of admissible \(w\) have orders \(g_b,g_{b+1}\) and meet only at one.
Both orders are odd, so removing one copy of \(X+1\) gives exactly (1), including when either or both orders are one.

### The selected factor

For \(k=q^2\) and \(b+1\le q\), each \(L=g_i>1\) in (1) has \(\operatorname{ord}_L(q)\le L-1<k\).
This order divides the power of two \(k\), hence divides \(k/2\), even for composite \(L\).
The case \(L=1\) imposes no condition.
The indicated choice \(r\ge2,\ b=\lfloor q/r\rfloor\) satisfies \(1\le b\le q/2\) and \(4s\le2q(q+1)<q^3-2\le d\).

Reduction removes the minus sign and preserves every odd order, so only \(-1\) reduces to one.
Every other residue \(t\) lies in the half-degree subfield, where \(1/(t+1)\) is neither zero nor one and has trace zero by cancellation of the two halves.
This puts \(t\) in \(S\).
The lift in v1 uses complementary simple residue factors, so \(\overline H\) is coprime to the reduction of \(C_F/(X+1)\).
A common root of \(H\) and \(C_F/(X+1)\) over an algebraic closure of \(\mathbb Q_2\) would be integral and reduce to a common residue root.
Monic division then gives \(C_F/(X+1)\mid Q\) over \(\mathbb Z_2\), and \(Q(-1)\) is a unit since \(1\notin S\).

Under integral descent this accounts for every cyclotomic factor because \(Q\mid F\).
For odd \(g\), the quotient \((X^g+1)/(X+1)\) takes the values \(1,g\) at \(1,-1\), respectively.
The two quotients give the asserted divisibility by \(g_b g_{b+1}\) and remove \(g_b+g_{b+1}-2\) degrees from \(d\).
The review establishes neither descent nor a conclusion on the full Lehmer problem.

### Source coverage

The recorded source evidence suffices for the uses checked.
Bell's notes, pp. 6–7, give the minimal polynomial of a primitive root for every positive order, so the automorphism argument requires no squarefreeness of \(L\).
I used the recorded statement without reopening the original or auditing the proof of irreducibility.
Conrad's monic factor theorem applies to the minimal polynomial and its monic rational complement in \(F\).
I checked the lift and period arguments at the interfaces used here and verified that the mathematical text of v1 before its assessment matches the revision reviewed in R2560.
I did not recheck the unrelated measure bounds, audit development history or inspect drafts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0964_v4.md#origin) | The earlier bound \(4s\) and the new exact count. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0964_v4.md#torsion) | All positive \(r,b\), even \(k\ge4\), \(4s<d\), both signs, converse and multiplicities in (1). |
| [Finding](#finding) | [Selected lift](../../claims/Yin_C_G0964_v4.md#selection) | Additional conditions \(k=q^2,\ b+1\le q\), the indicated sequence, local divisibility and all conclusions under integral descent. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0964_v1.md#statement) | Definitions of \(F,A,B,S,Q_0,Q\), degrees and parameter range. |
| [Finding](#finding) | [Sign restriction](../../claims/Yin_C_G0964_v1.md#torsion) | Norm bound for a torsion root, orders, injectivity and the two degree bounds. |
| [Finding](#finding) | [Subfield](../../claims/Yin_C_G0964_v1.md#period) | Trace cancellation on the half-degree subfield and membership in \(S\). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0964_v1.md#lift) | Simple reductions, degree \(d\), omission of one and coprime monic factorization at two. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Recorded irreducibility and minimal polynomial on pp. 6–7 for the substitution \(u\mapsto u^2\). |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1, pp. 2–3, for the monic rational factors of \(F\). |
| [Finding](#finding) | [Coprime lifting](../../claims/Yin_C_G0345_v216.md#lifts) | Degree-bounded correction for complementary coprime factors at two. |
| [Finding](#finding) | [Period norm](../../claims/Yin_C_G0345_v874.md#norm) | Squaring a congruence modulo two and bounding the norm when the difference is nonzero. |
| [Finding](#finding) | [Earlier independent review](Yin_R_G2560_v1.md#finding) | Coverage of the v1 lift, subfield inclusion, sign restriction and prior bound. |
