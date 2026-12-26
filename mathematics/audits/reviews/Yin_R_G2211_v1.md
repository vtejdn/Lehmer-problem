---
author: Yin
---

# Isolation over a common scalar prime and orders at the charged depth

## Finding

At 2026-12-26T18:34 UTC I found the full argument of [C904 v277](../../claims/Yin_C_G0904_v277.md#statement) valid under its stated hypotheses.
The completion identity holds even with ramification.
The fixed-order estimate holds for every positive integer \(J\) on the specified unramified part of the reduced mass.
The degree-ten family disproves the proposed inference from the residue test to the test at the actual depth under the listed local, orbit and power hypotheses.
Its total logarithmic Mahler measure grows linearly in \(k\).
This intermediate review makes no Task decision.

Sheng Yin is the human record author.
I carried out this initial independent review as a separate Codex agent in an isolated context with no role in proof development or repair.
I received the fixed working file, digest, scope, human requirements and the main agent's startup checks.
I checked the entire 27,778-byte candidate, 496 lines, SHA-256 `D5EEE936E12FB20C569C2548A2B8B2D5B8EEA1C98333697DE6ADDC4BFF73B148`, before any assessment append.
I formed my first findings from that text and the relevant mathematical bodies of its cited Claims before consulting the source evidence, the cited v275 decision and R2203.
I used no development dialogue, defenses, drafts, profiles or navigation summaries.

### Ordered layers and the local fields

With \(x,y\) of different labels in a common part, each choice for the first image leaves \(n-e>0\) choices for the second.
The orbit hypothesis supplies every pair, and the two images determine an embedding of \(K\).
Hence \(D=d(n-e)\) with multiplicity one over any of the indicated algebraic closures.
Inversion permutes the parts and preserves the label exclusion.
The two copies in (3) therefore use the same graph with positive exponents, recording the underlying root and exponent even at coincident values.
Equal exponents are included in the neighbor test and excluded from the \(L(L-1)\) choices in (2).

At a prime \(\mathfrak p\mid p\) of \(K\) with ramification index \(e_{\mathfrak p}\) and residue degree \(f_{\mathfrak p}\), its \(e_{\mathfrak p}f_{\mathfrak p}\) embeddings give the common valuation \(\operatorname{ord}_{\mathfrak p}/e_{\mathfrak p}\).
Thus the negative part in (2), summed over these embeddings and multiplied by \(\log p\), gives the exponent of the reduced denominator times \(f_{\mathfrak p}\log p\).
This includes cancellation between any numerator and denominator factors.
The nonzero integral trinomials give finite lengths and finite prime support.
The bound \(r\le v_p(\sigma A^*_{a,b})+v_p(\sigma A_{b,a})\) alone does not ensure a representation at every depth, so the restriction in (3) matters.

In the local splitting field \(\Omega\), every automorphism over \(\mathbb Q_p\) preserves the valuation and restricts to a rational permutation of the roots respecting the partition.
Fixing \(z\) fixes its part and its vertex \(z^i\).
The unique neighbor then has its root \(w\) fixed, since the vertex retains the root itself.
Uniqueness at \(w^j\) gives the reverse stabilizer inclusion.
Finite Galois correspondence gives \(\mathbb Q_p(z)=\mathbb Q_p(w)=\mathbb Q_p(z,w)\) without any condition on ramification or any need for inversion to fix the part.

The closure of each of the two images of \(E\) is the corresponding field in (6), by density of \(\mathbb Q\) in \(\mathbb Q_p\) and completeness of the finite extension.
Equal image fields alone do not identify the primes, as distinct split embeddings already show.
For one prime the two completed embeddings \(\iota_z,\iota_w\) have a common domain and image, so \(\tau=\iota_w\iota_z^{-1}\) takes \(z\) to \(w\) and preserves every order test.
Normality and separability give an extension to \(\Omega\), which preserves this part because it takes one member to another.
If \(\tau^2z=z\), exchange acts on the two original coordinates even in the inverse copy.
Both exchange and simultaneous inversion interchange the numerator and denominator of (1), forcing \(v_p(\sigma R_{a,b})=0\) whenever either is realized locally.
Thus on a represented positive layer \(\tau^2z\ne z\).
Also \(\tau^2z=w^{\pm1}\) would imply \(w=z^{\pm1}\) by applying \(\tau^{-1}\).

### Frobenius, lifting and the order bound

On the unramified degree-\(m\) model, arithmetic Frobenius raises each Teichmüller digit to its \(p\)-th power.
Its \(m\)-th iterate fixes every digit and its residue action has exact order \(m\), giving all automorphisms.
Digits in a residue subfield give the indicated subextension.
A monic lift of the irreducible polynomial of a residue generator remains irreducible over \(\mathbb Q_p\), and its simple roots lift in both the model and the given unramified completion, identifying them.
For every simple lift used here the field is complete, the polynomial and point integral and the derivative a unit.
Thus \(|g(b)|<1=|g'(b)|^2\) gives uniqueness in the residue class and distance \(|g(b)|\), preserving the full prescribed precision.
For a general element only the residue action is identified with ordinary powering.

If \(|\xi|=|1+\xi|=1\), then \(\Re\xi=-1/2\) and \(-1-\xi=\xi^2\).
Consequently the monic gcd of \(U,V\) is exactly \(\Phi_3\) for \(3\mid\ell\) and one otherwise, since \(U\) is separable.
The monic quotient \(U/g\) has at most \(\ell\) distinct roots, all on the unit circle and none of them zeros of \(V\).
Evaluation at these roots diagonalizes multiplication by \(V\) over \(\mathbb C\), so the integral matrix has nonzero determinant of absolute value at most \((2^\ell+1)^\ell\).
Applying the integral adjugate to the constant class gives an integer polynomial \(A\) with \(AV\equiv b_\ell\bmod U/g\) after a sign choice.
Multiplication by \(\Phi_3\) yields (7) since \((U/g)\Phi_3\) is a multiple of \(U\).
This also covers \(\ell=1\) and the first common-factor case \(\ell=3\).

For an edge counted in \(\mathcal I_J\), integrality of valuations in the common unramified field replaces \(t\) by \(s=\lceil t\rceil\).
The common order \(\ell\) belongs to the underlying roots.
Both powered vertices have order dividing \(\ell\), and \(-1-v\equiv w^j\bmod p^s\) at \(v=z^i\).
Thus both \(U(v)\) and \(V(v)\) vanish modulo \(p^s\).
Hence \(v_p(\Phi_3(v))\ge s-v_p(b_\ell)\ge s-h_p\).
For \(s>h_p\) and \(p\ne3\), \(\tau\) permutes at most two residue roots and \(\tau^2\) fixes the residue of \(v\).
The difference of the two \(\Phi_3\) values factors with unit second factor reducing to \(2\bar v+1\), including at \(p=2\).
For \(s>h_p\) at \(p=3\), \(v=1+3c\) with \(c\) integral by unramifiedness, and \(3(1+3c+3c^2)\) has valuation one.
Then \(s-h_p=1\) and residue equality suffices for (8).

The distinct admissible vertex \((\tau^2z)^i\) is therefore also adjacent to \(w^j\) through \(s-h_p\).
For fixed \(p\), copy and first vertex, two isolated occurrences at different depths must share their partner, since the deeper neighbor is present at the shallower depth.
The ordered vertices recover \(a,b,\sigma\) in that copy.
Take the largest qualifying ceiling \(s\), finite by (2).
If \(s>h_p\), the competitor obtained there excludes every depth through \(s-h_p\) for that partner.
If \(s\le h_p\), all the depths are already at most \(h_p\).
The length is at most \(h_p\) in either case, including zero when \(h_p=0\).
Summing over \(dL\) starting vertices includes both orientations.
Allowing both copies only overcounts a layer qualifying twice.
The resulting bound is \(2dL\log B_J/W\), giving exactly (4) by \(\log b_\ell\le\ell(\ell+1)\log 2\).

### The three-cycle and the arithmetic modulo nine

The values \(1,2,1\) at \(0,1,-1\) modulo three exclude a linear factor of \(h\), and the irreducible cubic is separable.
The norm of \(\theta\) is \(\theta^{1+3+9}=-1\), excluding orders one and thirteen, and \(\theta\ne-1\) excludes order two.
I expanded \(f^{\circ2}=-2-2X^2-X^4\) and obtained
\[
  f^{\circ3}-X=-(X^8+4X^6+8X^4+8X^2+X+5).
\]
Division by \(-X^2-X-1\) gives the displayed \(H\) with zero remainder, and its reduction is \((X^3-1)h\).
The three roots of \(h\) modulo three avoid one and are simple in this product.
From \(T^4=-1-2T\) follows \(T^9=-4-3T+8T^2\), so \(f(\theta)=\theta^9\ne\theta\).
The lift \(u\) has period dividing three and is not fixed.
Consequently \(f(u)\) is again a root of \(H\), and uniqueness above \(\theta^9\) identifies it with \(\phi^2u\).
Commutation and \(\phi^3=1\) give \(f^{\circ2}(u)=\phi u\).

For (11)–(15) I checked the expanded coefficients and independently recomputed each product by integer polynomial division by \(h\) in Python.
In the ordered basis \(1,T,T^2\), the triples for \(T^3,T^4,T^5,T^6\) are
\[
 (-1,-1,1),\quad(-1,-2,0),\quad(0,-1,-2),\quad(2,2,-3).
\]
The first two give (11).
I obtained \(H(T)=(6,-6,3)\) and \(H'(T)=(-15,2,-5)\).
Modulo three the derivative is \(T^2-T\), a unit, and the linear correction \(6(1+T)(T^2-T)\) leaves \(H(T)+6(T^2-2T-1)=-18T+9T^2\).
The quadratic and higher corrections vanish modulo nine.
Among the 27 lifts of \(\theta\) modulo nine I also verified directly that only \((6,7,0)\) solves \(H=0\).

My reductions for (12)–(14), including \(u^3\equiv T^3\) since \(u-T\in3\mathcal O_C\), were
\[
\begin{aligned}
 u^2,\ y_0,\ y_0^2,\ w_0
    &\ \longmapsto\ (0,3,4),\ (8,6,5),\ (6,4,5),\ (2,5,4),\\
 u^{12},\ u^{13},\ u^{26}
    &\ \longmapsto\ (7,2,7),\ (2,3,6),\ (4,3,6),\\
 w_0^2,\ w_0^3,\ w_0^4
    &\ \longmapsto\ (2,2,0),\ (5,6,8),\ (4,8,4),\\
 w_0^8,\ w_0^8u^2
    &\ \longmapsto\ (8,4,7),\ (7,3,0).
\end{aligned}
\]
The three differences in (15) have triples \((3,3,6),(6,0,3),(6,3,0)\).
After division by three each gives a nonzero residue by independence of \(1,\theta,\theta^2\).
All three valuations are exactly one.

### Integral realization, orbit and powers

Each inverse pair gives a monic reciprocal quadratic of constant term one, and Frobenius fixes their product.
Thus \(Q_k\) has coefficients in \(\mathbb Z_3\).
Its six cubic residues have distinct exponents \(1,3,9,25,23,17\) modulo 26.
The four order-five residues are distinct from these and form one orbit since \(3^2\equiv-1\bmod5\).
Hence all ten roots are simple modulo three.
There are four paired inner coefficients and one middle coefficient to choose in (16), with coprime moduli.
Modulo eleven the order of two divides ten and divides neither five nor two.
Every primitive eleventh root in characteristic two therefore has degree ten, proving irreducibility of \(\Phi_{11}\) there and of the monic lift over \(\mathbb Q\).
The constant term ensures invertibility at every finite place.
Even with negative exponents a vanishing trinomial would give a polynomial of degree at most ten over \(\mathbb F_2\), nonzero at one and with at most three terms, vanishing at a primitive eleventh root.
Its minimal polynomial has eleven terms, so this is impossible.

At \(\alpha\) the approximation has precision at least \(k+1\) and unit derivative.
Simple lifting and the rational shift give (17) for all three images.
Each generates \(C\) over \(\mathbb Q_3\) by residue degree, and \(x\mapsto y\) is obtained by postcomposing with \(\phi^2\), preserving the induced prime.
The inverse roots and the four lifts in the unramified quartic exhaust degree ten inside the unramified degree-twelve field.
The completion of the rational splitting field there is unramified, hence so are its conjugates.

Restriction of Frobenius to the rational splitting field permutes the ten roots in cycles of lengths \(3,3,4\).
On the four-cycle, reciprocity and uniqueness identify the square of Frobenius with inversion.
The label permutation has type \((3)(2)\), so its cube is a transposition on labels.
Transitivity on labels makes all components of the graph of conjugate transpositions equally large.
Their common size divides five and exceeds one since the graph contains an edge, forcing connectivity.
Path conjugations give every transposition and hence \(S_5\).
On the roots the sixth power flips exactly the two labels from the four-cycle.
Conjugation realizes every two-label flip since inversion commutes with the action.
Using a spare label permits either orientation change at either target while fixing the other target.
The full ordered orbit thus has \(10\cdot8=80\) elements.

The shift preserves (15) even at \(k=2\).
For \(v_3(b)=r\ge1\) finite, \(1+r<1+2r\) and \(1+r<3r\).
The linear term controls cubing \(1+b\), while a power prime to three contributes a unit geometric sum.
All return exponents are multiples of 26 and \(v_3(x^{26m}-1)=1+v_3(m)\).
The least positive exponent at depth \(t\) is \(26\cdot3^{\lceil t\rceil-1}\), also for \(y\).
This excludes torsion for \(x\) and all its conjugates.
Within a label the quotient of distinct roots is \(z^{\pm2}\) for a nontorsion root \(z\).
Across labels a torsion quotient would remain torsion after flipping only its first root and a spare label, making the first root's square torsion by division.
Every positive power therefore has ten distinct conjugates.
Zero measure would bound all their monic minimal polynomial coefficients by the degree-ten binomial coefficients, allowing only finitely many powers.
Thus \(\mu>0\), and heights \(i\mu/10\) separate exponents, giving all 100 distinct vertices.

### Cancellation, neighbors and mass

The constant term of \(1+x^2+y\) in the shift \(3^k\) vanishes by (10).
The linear coefficient \(2u+1\) is a unit and \(2k\ge k+1\), giving valuation exactly \(k\).
Modulo three I obtained the respective triples
\[
  A_{1,2}\ \longmapsto (1,2,2),\qquad
  x^2y A^*_{2,1}\ \longmapsto (0,2,2),\qquad
  xy^2 A^*_{1,2}\ \longmapsto (1,0,2)
\]
by expanding the cleared starred factor as \(x^a y^b+x^a+y^b\).
All three are units, so \(v_3(R_{1,2})=-k\).
Only the second copy represents this interval at the chosen embedding.

The required neighbor residues \(\theta^9,\theta^2\) have orders 26 and 13, respectively, excluding every power from the four-cycle.
After excluding the starting label, for \(x^2\) the signed exponents on \(y,w\) must be \(1,3\bmod26\).
For \(y\) those on \(x,w\) must be \(2,-8\bmod26\), since \(3(-8)\equiv2\bmod26\).
Each has precisely one representative with \(1\le |m|\le10\).
This exhausts the neighbors of both endpoints even with equal exponents allowed.
The two extra vertices differ from the intended neighbors at valuation one by (15), using the unit \(w^8\) to clear the negative power.
Adding either difference to a sum of valuation \(k\ge2\) gives valuation one.
The intended edge is therefore nonisolated for \(0<t\le1\), isolated for \(1<t\le k\) and absent thereafter.
At \(t=1\) the two scalar orders are \(26<10\sqrt8\), while throughout the isolated interval both are at least \(78>10\sqrt8\).

As a finite cross-check I lifted \(H\) at \(\theta\) and \(h\) at \(\theta^3\) one digit at a time, using the latter lift as the image of \(T\) under Frobenius.
Multiplying the six linear factors and \(\Phi_5\) modulo \(3^{k+1}\) and choosing the odd representatives gave the coefficients of \(P_k\) from degree zero through five as \((1,7,9,49,51,29)\) for \(k=2\) and \((1,7,81,13,87,11)\) for \(k=3\).
In both cases the two numerator valuations followed by the two denominator valuations were \(0,0,0,k\), with both competitors at depth one.
The argument for arbitrary \(k\) uses the simple lifts and congruences above.

For one embedding and one ordered exponent pair the isolated length \(k-1\) gives \((k-1)\log 3/7200\) in (18).
Jensen and the nine inner coefficient bounds give \(\mu\le\log(2+18\cdot3^{k+1})\).
In either coordinate each conjugate occurs eight times, and inversion permutes the roots.
The archimedean triangle bound thus gives normalized log norm at most \(\log3+(a+b)\mu/10\) for either sign.
Since \(a+b\le20\), both integral denominator factors together give at most \(2\log3+4\mu\) after normalization.
Cancellation decreases or preserves this bound, and averaging over the 90 ordered choices gives \(\mathcal M_{\rm tot}=O(k)\).
For \(A_{2,1}\) the displayed embedding contributes \(k\log3\) and every other finite contribution is nonnegative.
Combining with the archimedean estimate gives \(k\log3\le\log|\mathrm N_{K/\mathbb Q}A_{2,1}|\le80\log3+24\mu\).
Consequently \(\mu\asymp k\) and \(\liminf\mathcal I/\mathcal M_{\rm tot}>0\).

At \(J=28\) the sum in (4) is \(28\cdot29\cdot30/3=8120\), uniform in \(k\).
For the unramified representations the residue order divides every positive-depth order, and the exhibited isolated layers all pass the residue test.
Thus \(\mathcal I_{28}\le\mathcal I^{\rm res}_{28}\le\mathcal I\) and the latter two masses are both at least \((k-1)\log3/7200\).
Both ratios with numerator \(\mathcal I_{28}\) tend to zero.
This concerns representations over a common unramified scalar prime.

Under v275 (1)–(2) at \(L=d\), (26) and (6) give mass at three bounded by a constant times \(\epsilon_d+1/\log d=o(1)\).
At that same window the right side of v277 (4) for \(J=\lfloor d\sqrt{n-e}\rfloor\) has order \(d^2\sqrt{n-e}\).
The fixed-degree example and this bound leave open the positive proportion at actual depth along a subsequence of every hypothetical shrinking record sequence.
They yield no unrestricted gap or arbitrarily small positive measures.

### Source evidence and scope

I found the source locators adequate for the indicated uses and accept the statements and conventions at the inspection depth of the cited U records.
BGH21 v5, §2, p. 4 supplies the ideal normalization.
Bui15, §1, p. 246 with the restriction to finite unramified extensions in U001 supplies the digit convention, including prime-to-\(p\) Teichmüller representatives at two.
Con26e, Theorem 9.1, pp. 18–19 applies over the finite extensions used here.
Smy08 v2, introductory formulas on printed pp. 322–327, supplies Jensen and the absolute height normalization with both complex embeddings counted.
I relied on the units' recorded primary-source inspections and did not re-audit the external proofs.

The 45,204-byte v275 body through its final prose line and newline matches the candidate SHA-256 recorded by R2203.
I checked the cited decision and that finding's relationship and bindings for the earlier interfaces, including the small-prime estimate and the scope of the criterion.
The split quartic there has distinct scalar primes and a reduced upper endpoint \(k-1\).
Here the same-prime orbit and the absence of numerator cancellation require their own checks.
The orbit formula from v274 is an explicit hypothesis here and was verified directly for the example.
The comparison with v244 uses only the first-digit Frobenius convention.
No earlier review supplies the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v277.md#origin) | Separation of the same-prime question from the split quartic. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v277.md#statement) | Orbit hypotheses, both copies, scalar orders, layer weights, all quantifiers and conclusions (1)–(5). |
| [Finding](#finding) | [Local fields](../../claims/Yin_C_G0904_v277.md#completions) | Both stabilizers, completion images, induced prime, exchange, inversion and admissibility after two shifts. |
| [Finding](#finding) | [Frobenius and lifting](../../claims/Yin_C_G0904_v277.md#local) | Unramified models, digits, subextensions, simple-root hypotheses and precision. |
| [Finding](#finding) | [Order bound](../../claims/Yin_C_G0904_v277.md#cutoff) | Integral elimination (7), the cases \(p=3\) and \(p\ne3\) in (8), nested neighbors and the full count in (4). |
| [Finding](#finding) | [Three-cycle](../../claims/Yin_C_G0904_v277.md#cycle) | Irreducible cubic, residue order, composition and factorization (9), exact period and conjugacy (10). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0904_v277.md#digits) | All products, derivative, linear correction and valuations in (11)–(15). |
| [Finding](#finding) | [Integral family](../../claims/Yin_C_G0904_v277.md#lift) | Reciprocal prescriptions, irreducibility, nonvanishing, all lifts in (16)–(17), label action, flips and complete ordered orbit. |
| [Finding](#finding) | [Scalar orders](../../claims/Yin_C_G0904_v277.md#orders) | Exact returns at every real depth, nontorsion, power degrees and distinct vertices. |
| [Finding](#finding) | [Quotient and graph](../../claims/Yin_C_G0904_v277.md#neighbors) | Four valuations, all possible neighbors, both competing depths and exact intervals. |
| [Finding](#finding) | [Proportions](../../claims/Yin_C_G0904_v277.md#mass) | Lower bound (18), global norms, measure growth, both ratios and limits of the comparison. |
| [Finding](#finding) | [C904 v244 local calculation](../../claims/Yin_C_G0904_v244.md#local) | Comparison of Frobenius with ordinary powering on the residue field only. |
| [Finding](#finding) | [C904 v274 orbit](../../claims/Yin_C_G0904_v274.md#orbit) | Formula (5) as hypothesis, embedding count, inversion and reduced norm conventions (6)–(7). |
| [Finding](#finding) | [C904 v275 estimates](../../claims/Yin_C_G0904_v275.md#statement) | Shrinking hypotheses (1)–(2), ordered layers (3)–(4) and the scope of (5)–(6). |
| [Finding](#finding) | [C904 v275 valuations](../../claims/Yin_C_G0904_v275.md#layers) | Completion extensions, ramification weights and (16) for integral norms and reduced denominators. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#primes) | Scalar completion image in (23) and the starting-vertex count at one prime. |
| [Finding](#finding) | [C904 v275 elimination](../../claims/Yin_C_G0904_v275.md#overlap) | Bézout elimination in the two-variable calibration as a method only. |
| [Finding](#finding) | [C904 v275 ordered copies](../../claims/Yin_C_G0904_v275.md#isolation) | Inversion and exponent swap, multiplicities and the graph including equal exponents. |
| [Finding](#finding) | [C904 v275 split quartic](../../claims/Yin_C_G0904_v275.md#quartic) | Different scalar primes, reciprocal coefficient lifting and the reduction test for nonvanishing. |
| [Finding](#finding) | [C904 v275 order calculation](../../claims/Yin_C_G0904_v275.md#quartic-orders) | Binomial mechanism in (31) rechecked at three in the unramified cubic. |
| [Finding](#finding) | [C904 v275 quartic depths](../../claims/Yin_C_G0904_v275.md#quartic-depths) | Comparison of (33), competing neighbors and the reduced interval in the earlier example. |
| [Finding](#finding) | [C904 v275 norm comparison](../../claims/Yin_C_G0904_v275.md#scope) | Method of comparing a single embedding with global norm and coefficient bounds. |
| [Finding](#finding) | [C904 v275 small primes](../../claims/Yin_C_G0904_v275.md#small-primes) | Application of (26) with (6) at three in the original window. |
| [Finding](#finding) | [C904 v275 criterion](../../claims/Yin_C_G0904_v275.md#orders) | Actual-depth cutoff and subsequence requirement for shrinking records. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Exact earlier assessment and selection of R2203 for the cited interfaces. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | Earlier reviewed body, independent relationship, relevant findings and bindings for v275 only. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Section 2, p. 4, absolute prime norm and conversion of the integral valuation. |
| [Finding](#finding) | [Bui15 U001](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, p. 246, arithmetic Frobenius on digits and the finite unramified restriction. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, pp. 18–19, complete-field statement, uniqueness and distance for simple lifts. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen integral, total logarithmic measure, heights and multiplicities for units. |
