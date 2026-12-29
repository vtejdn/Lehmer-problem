---
author: Yin
---

# Independent review of root extraction and arbitrary finite monomial covers

<a id="finding"></a>
## Multiplicity over every conjugate and stability on every finite extension

At 2026-12-29T02:35 UTC I found the full argument of [C147 v315](../../claims/Yin_C_G0147_v315.md#statement) sound at its stated scope.
I reviewed the unassessed file with SHA-256 `59E57F02A80C8384643834D3D780BC94ACC222C4177DC981CF408229CB9570FE` for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the fixed text and the necessary mathematical passages before consulting prior assessments, reviews, source inspections or the originating questions.
I received no development discussion or defense of the argument.

### Cost of a root

The constant two and the coefficient bounds at multiplicative measure at most two give attainment of \(\mathfrak m_d>0\) at each fixed \(d\).
The competitors include nonmonic polynomials and constants.
Primitivity and irreducibility give \([\mathbb Q(\alpha):\mathbb Q]=d\) and \(d h(\alpha)=\mu\) for each root, regardless of the sign of the leading coefficient.
The nonzero constant term excludes zero, and positive height excludes torsion.

For every \(\beta^D=\alpha\), the field \(\mathbb Q(\beta)\) contains \(K=\mathbb Q(\alpha)\) and has relative degree \(1\le s\le D\).
The norm \(y\) lies in \(K\) and satisfies \(y^D=\alpha^s\) by multiplicativity.
Taking positive logarithms with local degree weights in \(K\) gives \(D h(y)=s h(\alpha)\), including the finite places that account for a nonunit leading coefficient.
Thus the primitive minimal polynomial of \(y\) has degree \(e\le d\) and positive measure \(e s\mu/(dD)\), at least \(\mathfrak m_d\).
This proves (2) without a unit hypothesis.
At \(\mu=\mathfrak m_d\), equality \(s=D\) makes the degree of \(\beta\) over the rationals \(dD\), the full degree of \(P(t^D)\).
The unit argument of C345 v574 is a comparison only.

### Norm and multiplicity

The finite image of \(w\bmod\mathbb Z\) has order \(D\), so \(Dw\) is integral on \(L\) and its reduction modulo \(D\) has kernel \(L_0\).
Over the cyclotomic field the translations form a group fixing \(G\).
Invariance of the product forces each surviving exponent into \(L_0\), and Galois conjugation permutes its factors.
The norm of a unit \(c X^v\) is a nonzero rational multiple of \(X^{Dv}\), with \(Dv\in L_0\).
Each nonunit \(J\) has positive width in some direction, which the translations preserve.
Extreme forms multiply in a domain, so its norm has \(D\) times this width.
Both Laurent rings are localizations of polynomial rings over the rationals in lattice bases and have unique factorization.
Since the norms multiply to \(G^D\) up to a unit, each is associated to a positive power \(G^{a_J}\) and the exponents sum to \(D\) with repetitions.

Specialization by \(Dw\) turns translation by \(\zeta\) into evaluation at \(\zeta t\) and sends \(G\) to \(G_w(t^D)\).
The image of a Laurent unit stays a unit and the image of the norm is nonzero because \(G_w\ne0\).
At a fixed \(t_0^D=\alpha\), the \(D\) points \(\zeta t_0\) run once over the fiber.
Neither Laurent monomials nor the derivative \(D t_0^{D-1}\) vanish there.
Separability of \(P\) gives order \(l\) at each \(\alpha\) in \(G_w\), so the sum of orders on the fiber is \(a_J l\).
It is positive for every \(J\) and every \(\alpha\), with \(a_J\) fixed before either specialization or choice of root.
The rational Laurent polynomial \(J_{Dw}\) vanishes to the same positive order at all \(s\) conjugates over \(K\) of any one of its roots in this fiber.
They stay in the fiber, proving the bound in (1).
Summing the lower bounds against \(\sum_J a_J l=Dl\) gives the asserted count.
At the minimum a single orbit exhausts the fiber, so \(D\mid a_J l\) and every \(a_J\) is a positive multiple of \(D/\gcd(D,l)\).
Their sum \(D\) therefore allows at most \(\gcd(D,l)\) factors.
This includes \(D=1\) and forces a single factor for \(l=1\).

### Application and evidence

Under the strict record hypotheses of C147 v309 the record is primitive, irreducible, has nonzero constant term and attains the minimum over all degrees through \(d\).
The order comparison (4) of v307 applies to the original row and gives order one in \(Q_A\), even if \(Q\) occurs repeatedly in that row.
The factorization of \(Q\) on \(\Gamma_b\) specializes to a nonzero product, so the factor \(G\) carrying \(P\) already has order one in its image.
For each finite extension \(L\) of \(\Gamma_b\), its subgroup \(L_0\) of integral weights contains \(\Gamma_b\) and is compatible.
The partition in v309 preserves irreducibility there, with the same image under \(w\).
Primitive integral representatives and rational irreducibles agree here by Gauss's lemma.
The simple minimum case applies with the actual index \([L:L_0]\), without testing a size condition on the enlarged lattice.
Any proposed rational factorization using rational exponents has finite support and lies in one such extension after adjoining all its exponents to \(\Gamma_b\).
Nonunits remain nonunits there by their supports.
This proves stability over the rationals and leaves both extension of coefficients and splitting under specialization outside the conclusion.

I checked the selected decisions and applicable review bindings for the project inputs below.
The texts of C147 v307, C147 v309 and C933 v35 before assessment history with one final newline matched the digests in their selected independent reviews.
I found no unresolved source issue in the stated uses.
I reused the recorded height and primitive product inspections without rereading the original publications or repeating every transitive proof review.
I checked the originating questions for context only and did not verify development credits, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v315, origin](../../claims/Yin_C_G0147_v315.md#origin) | Distinction between compatible covers, arbitrary covers and specialization, and the one-variable comparison. |
| [Finding](#finding) | [C147 v315, statement](../../claims/Yin_C_G0147_v315.md#statement) | All stated lattices, rational weights, positive multiplicities, factors counted with repetition, every conjugate, both counts and the simple minimum case. |
| [Finding](#finding) | [Root extraction](../../claims/Yin_C_G0147_v315.md#extraction) | Every root above each conjugate, all places, degree and positivity of the norm, (2) and irreducibility at the minimum. |
| [Finding](#finding) | [Factor norm](../../claims/Yin_C_G0147_v315.md#cover) | Rational descent, units, widths, exponents, nonzero image, orders on each fiber, conjugacy and divisibility in (1). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0147_v315.md#application) | Passage from a simple strict record on the finest compatible partition to every finite extension and all rational exponents. |
| [Finding](#finding) | [Degree minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment, all integer competitors, (9), primitivity, irreducibility and nonzero constant term. |
| [Finding](#finding) | [Unit comparison](../../claims/Yin_C_G0345_v574.md#lifts) | Relative norm argument for a minimum among units and all positive exponents, for comparison only. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08, arXiv:math/0701397v2, recorded normalization for primitive minimal polynomials, finite places and invariance under field extension. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, as used for primitive representatives on the compatible lattice. |
| [Finding](#finding) | [Order comparison](../../claims/Yin_C_G0147_v307.md#statement) | Threshold (2), positivity and simplicity in (4) for the original parent of the record. |
| [Finding](#finding) | [Descent of orders](../../claims/Yin_C_G0147_v307.md#orders) | Simple occurrence in the parent image, independently of the exponent of the parent in the original row. |
| [Finding](#finding) | [Compatible covers](../../claims/Yin_C_G0147_v309.md#statement) | Lattice (1), rational representatives and the partition for all compatible overgroups. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0147_v309.md#components) | Stabilization of the geometric factors on common power covers divisible by the maximizing denominator. |
| [Finding](#finding) | [Compatible partition](../../claims/Yin_C_G0147_v309.md#lattices) | Annihilator inclusion, rational descent and irreducibility on compatible extensions. |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G0147_v309.md#errors) | Nonzero product and simple disjoint positive measure factors under the original threshold. |
| [Finding](#finding) | [Strict record setting](../../claims/Yin_C_G0147_v309.md#records) | One-variable map, original row threshold and choice of the factor carrying the record. |
| [Finding](#finding) | [R2551](Yin_R_G2551_v1.md#finding) | Independent coverage of the v307 multiplicity comparison. |
| [Finding](#finding) | [R2553](Yin_R_G2553_v1.md#finding) | Independent coverage of the v309 partition, stability and record hypotheses. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the bounded degree minima and strict records in C933 v35. |
| [Finding](#finding) | [R562 v711](Yin_R_G0562_v711.md#finding) | Coverage of the earlier unit norm comparison only. |
| [Finding](#finding) | [Compatible tests](../../strategies/Yin_S_G0048.md#fibers) | Identification of the cover question only. |
| [Finding](#finding) | [Specialization](../../strategies/Yin_S_G0050.md#trace) | Identification of the remaining splitting question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the originating decision only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the unrestricted gap question. |
