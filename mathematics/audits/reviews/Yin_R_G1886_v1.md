---
author: Yin
---

# Independent review of the shifted trace with two exterior roots

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T13:53 UTC I found all three parts of the [theorem](../../claims/Yin_C_G0345_v943.md#statement) and the [conditional measure equivalence](../../claims/Yin_C_G0345_v943.md#limits) mathematically supported.
Two qualifications affect reuse.
The introductory phrase “possible equality” describes a valid conditional branch that cannot occur for the stated integral inputs.
The Mil22 citation in the repetition argument does not supply transitivity of integrality.
I verified that same theorem and its applicability in The26b below.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a proposer defense or a prior verdict on this candidate.
I received the assigned questions and fixed path and verified the 15,579-byte working file before inspection against SHA-256 `264B8E12E0D2FC9009820855074996290190DD4532632B0A8EA1244A89045988`.
This finding covers that text before any decision append.
I read the governing rules and Task context, examined the candidate and the necessary v938 arguments, located the editions through the source notes and checked the original passages.
I formed my first findings before comparing the four Kedlaya source units and consulting prior project verdicts.
I then checked the v938 decision, R1881 and its bindings, and the earlier rank comparison at its limited scope.
The first 25,976 bytes of v938 through its mathematical body match R1881's recorded SHA-256.
I used its independent coverage only for the unchanged inputs identified below and checked their application here directly.
I found no local mathematics erratum file.
This review makes no Claim or Task decision.

### Identifying the transforms and counting the roots

I take \(m\) to be a nonnegative integer throughout and \(Q\) to be real as in both source lemmas.
The power sums of \(s,q\) start at \(2,X-3\) with recurrence coefficients \(X-3,-2\).
They preserve the top coefficient in positive degree and give integral polynomials for integral inputs.
From \(w+w'=X-1\) and \(ww'=X\), Ked26 (4.3) at indices \((m+j,j)\) gives precisely \(w^m s^j+(w')^m q^j\).
Consequently (5.2) with \(n=k+m\) gives the claimed transform, and adjoining \(1+s\) skips its first term as in Remark 5.6.
For \(y=w/w'\), one gets \(y+y^{-1}=(X-1)^2/X-2\), \(Xy=w^2\) and \(w^2+1=s(X-1)\), with the reflected identities for \(q\).
Thus Ked24 (2.4) uses \(m=2n\).
The identities hold first in the rational function field, so cancellation before evaluation also covers \(X=1\).
Neither a ring identification over the integers nor an interval hypothesis on the transformed roots is needed for these identities.

For real \(J\) nonvanishing on the circle, reflection reverses both the traversal and the argument.
Each half therefore contributes half the full change \(2\pi h\) from the \(h\) interior linear factors with multiplicity.
The endpoint arguments are integral multiples of \(\pi\).
The \(h\) intervening levels \(\pi/2\bmod\pi\) give distinct zeros because \(X\) decreases strictly on the upper semicircle.
For the open-disk input \(Q\), this accounts for \(2n+k\) roots in Ked24 and \(n=k+m\) in Ked26, or respectively \(4n+2k\) and \(2n\) crossings on the full circle.
Exhaustion of the degree gives simplicity, including for repeated roots of \(Q\).
Degree zero gives the constant \(2\).
For a closed-disk input, \(t^kQ(s/t)\) tends coefficientwise to \(Q\) as \(t\uparrow1\).
In positive degree a convergent subsequence of the ordered root tuples in the compact interval gives the limiting monic polynomial by multiplication, allowing endpoints and collisions.

Once all \(h\) crossings are accounted for, continuity forces their order without assuming that the argument is monotone.
Starting at argument \(j_0\pi\), the \(j\)-th crossing has argument \(j_0\pi+(j-1/2)\pi\).
The extra factor \(1+s\) has positive imaginary part there, giving sign \((-1)^{j_0+j}\) for the next real part.
The signs at the first and last endpoints are \((-1)^{j_0}\) and \((-1)^{j_0+h+1}\) because the multipliers are \(1+r\) and \(1-r\).
These also give the two ratios in Ked26 (5.3).
With \(h+1\) new interior roots there is precisely one in each gap including both end gaps, also when \(h=0\).
Reversing the list to increasing \(X\) preserves the two new end entries.

### Zero, the exterior roots and the uniform estimates

Removing every factor \(1+s\) preserves the absolute value at \(-2\) and leaves a nonzero integer at \(-1\).
The squared difference \(2-|z|^2\) gives a ratio greater than \(r\) for the \(c-2\) remaining interior factors.
Each exterior factor gives a ratio greater than one, with \(2+z>-1-z\) using the strict lower endpoint \(-3/2\) for the negative root.
Thus \(H(-2)>r^{c-2}\), with positive sign by even degree and the real root locations.
If \(H(-1)\ne0\), then \(c=N\ge4\) and its absolute value is less than \(H(-2)/2\).
If \(H(-1)=0\), there is no cancellation.
The two preimages of zero now give (2), including \(m=0\).
Bounded \(c\) on a subsequence bounds every coefficient of \(H_*\) by the root product and the common radius \(3/2\).
The resulting finite set cannot have strictly positive exterior parameters tending to zero.

For \(H_m\), the added roots at \(-1\) give \(h=N+m-2\).
The signs at \(0,a,b\) and near positive infinity are \((-1)^m,(-1)^{m+1},-1,+1\).
Indeed \(H(\pm r)<0\) by even degree and one simple root beyond each endpoint.
The two forced exterior roots exhaust the degree together with the semicircle count.
This proves simplicity and supplies the exact counts required for strict interior interlacing at each shift.
If \(U_m\) retains both exterior roots with unit constant term, monic division gives \(\lvert T_m(0)\rvert=\lvert P_m(0)\rvert\le b^{\deg T_m}\), also for a constant complement.
This proves (3) and both divergence assertions.

On the negative branch one has \(0<t<\log r\), since \(X\) reaches zero at \(t=\log r\).
At a transformed exterior root both evaluations vanish together or neither does.
In the first case \(t=\eta_\sigma\).
In the second, the squared-distance difference \((e^{2t}-1)(2-|z|^2)\) gives an outward ratio above \(e^t\) for every interior factor, including each added one.
The opposite exterior factor has ratio above one.
For \(\eta=\eta_\sigma\) the remaining factor therefore gives \(\lvert e^t-e^\eta\rvert\le e^{-ht}(e^\eta-e^{-t})\).
Dividing by \(e^\eta\) for \(t\ge\eta\) gives \(t-\eta\le2te^{-ht}\).
For \(t<\eta\), division after collecting terms gives \(\eta-t\le(1-e^{-2t})/(e^{ht}-1)\).
Both bounds are at most \(2/h\), uniformly even when \(ht\) tends to zero.

The sign of \(P_m(X(s))\) is \(\sigma^m\operatorname{sgn}(t-t_{m,\sigma})\) on the indicated branch.
At \(t=\eta\), \(1+q\) has sign \(\sigma\), fixing the side of the limit for all \(m\) unless \(H(q)=0\).
At \(t=t_{m,\sigma}\), the next value is \((s-q)(1+s)^mH(s)\), of sign \(\sigma^{m+1}\operatorname{sgn}(t-\eta)\).
Comparison gives strict motion toward the limit in the unequal case and (1) gives convergence for fixed \(H\).

The equality implication is correct, but reading the introduction as asserting attainability would be false.
The monic gcd of \(H(s)\) and \(s^NH(2/s)\) over \(\mathbb Q\) is integral by Mil22, Proposition 1.14.
Its roots come in pairs \(u,2/u\), with no zero or boundary root and exactly one exterior member per pair.
The exterior roots are simple, so each pair occurs at most once.
For either sign the pair sum \(\tau\) satisfies \(2r<|\tau|<17/6\) by \(r<|u|<3/2\) for the exterior member.
A single pair has nonintegral sum.
For two pairs of opposite signs the coefficient of \(s^2\) is \(4+\tau_+\tau_-\in(-145/36,-4)\), again impossible.
This checks the interpretation of the introductory sentence independently of the proof of the dichotomy.

### Division, repetition and the measure limit

The additional v938 hypotheses include even \(d\ge20\), all the signs of \(B\), and \(P_0(0)=R_0(0)\).
The geometric bound \((r^d-1)/(r-1)<2^d\) permits the strict disk comparison in Sha23 for \(s^{2d}\) and \(A\).
It puts all roots of \(A\) inside and hence all roots of \(R_0\) in \((a,b)\).
The bound \(\lvert R_0(0)-(1+2^{2d})\rvert\le d+2^d-1\) gives \(R_0(0)>0\), so monic division gives the integral \(U\) with \(U(0)=1\).
In v938 (7), the coefficient \(p_{d-j}\) of \(s^{-j}\) in \(BU(X)\) is divisible by \(2^j\) since each contributing term uses at least \(j\) copies of \(2/s\).
The antisymmetric correction cancels those negative powers, preserves the reflected sum and has \(p_0/2^d=b_0\) as the leading coefficient of \(V\) in degree \(d-1\).
This uses the full integral data, without any inference from compressed observations.

Reflection changes the sign of \((s-q)V\), so the remainder in (4) is \((s-q)(w^m-(w')^m)V\).
Here \(w-w'=s-q\) and \((s-q)^2=X^2-6X+1\).
The divided difference starts with \(1,X-1\) and the recurrence with sum \(X-1\) and product \(X\) makes it monic of degree \(m-1\).
The remainder has leading coefficient \(b_0\ne0\) and degree \(d+m<2d+m\), including \(m=1\).
This rules out \(R_m\) as a divisor for every positive shift.

A root \(x\) shared at two indices is positive and distinct from \(a,b\), so \(w,w'\) are distinct with nonzero product \(x\).
If one amplitude vanishes, both do, giving a root at every index.
Since \(H\) has no roots on the circle, this \(x\) lies outside \([a,b]\).
The factorization \(P_0=R_0U\) forces \(U(x)=0\), making \(x\) a unit because \(U(0)=1\).
This argument works without relying on the impossibility of equality above.
Otherwise \(y^m=-H(q)/H(s)\ne0\) holds at each of the two indices.
Taking their quotient makes \(y=w/w'\) a root of unity of order dividing the index difference.
Both \(x\) and \(x^{-1}\) solve \(Z^2-(4+y+y^{-1})Z+1=0\).
The transitivity step below applies, even at \(x=1\) where the localized source presentation would not specialize.
Thus every root of any repeated monic integral factor is a unit.
The constant term, a signed product of those roots, is a rational algebraic unit and must be \(\pm1\).
For fixed \(H\), (1) gives a common bound for all roots at all indices.
Elementary symmetric functions then bound the integer coefficients at any fixed degree bound, giving only finitely many possible factors and hence finitely many exceptional indices.

For the reciprocal resultant each root \(u\) contributes \(-u(z^2-(u+u^{-1}-4)z+1)\).
The product is integral for integral monic \(U_m\), with leading and constant coefficients \(U_m(0)\).
The trace lies in \([-2,2]\) for \(a\le u\le b\), including the double quadratic root at \(u=1\).
Each positive exterior \(u\) contributes precisely \(\operatorname{arcosh}((u+u^{-1}-4)/2)>0\) to the total logarithmic measure.
Coincident quadratics contribute with multiplicity.
The unit leading coefficient costs zero.
On either exterior interval \(u+u^{-1}\) increases strictly away from six in the outward direction.
Thus the sum tends to zero exactly when both roots tend to their respective endpoints, equivalently both \(t_{m,\pm}\to0\).
The absolute errors in (1) tend to zero when \(N+m\to\infty\), giving the stated equivalence for varying inputs.

### Source findings and limits of acceptance

I checked the edition descriptions, page offsets and corresponding passages of both Ked24 versions and the published Ked26 against the local originals.
The records of earlier searches are bounded reports.
I did not repeat external searches or infer that no other correction exists.
I verified the mathematical points in all four source units at the scopes below.

In Ked24 the displayed \(x\) gives \(x+x^{-1}-4=2\cos\theta\), incompatible with \(e^{2\pi i\theta}\) already at \(\theta=1\).
Under the local radian interpretation \(y=e^{i\theta}\), the prescribed branches give \((x-1)/(\theta-\pi)\to1\) at \(\pi\).
Hence \(s\) tends to \(-1-i\) at \(\pi\) and \(-1+i\) at \(-\pi\), reversing the printed special values.
Both versions also repeat the final endpoint in the displacement sentence.
In Ked26 (5.4) the stated \(w\) at zero is \(r-1\), opposite to the quadratic root \(1-r\), already changing the sign for \(n=1,k=0,Q=1\).
With the radian interpretation, \(1+s=-e^{i\theta/2}\sqrt x\) by continuity from \(-2\pi\).
Odd multiples of \(\pi\) give a negative real value in both papers.
They cannot count real-part zeros or establish the interlacing step.
The direct semicircle argument avoids both printed phases.

At equal indices, \(s=-z\) gives (5.7) and the summand \((-z)^{k-j}(z^{2j}+2^j)\) before weighting.
For \(k=1,Q(s)=s\) the next printed display gives \(3z\) in place of \(z^2+2\).
Remark 5.9 is consistent with the doubled constant and the positive-degree power sums, all even at \(X=1\) by their recurrence.
Their monic triangular form leaves exactly the stated parity condition.
Remark 5.8 supplies the interior comparison at \(-1,-2\).
There is a further sign discrepancy in the parenthesis on Ked26 printed p. 10.
Equations (4.6) and (5.2) give \((-1)^{n-k}Q(-2)\) for \(n>k\), whereas that parenthesis has \((-1)^nQ(-2)\).
For \(Q(s)=s,n=2\) these give \(2\) and \(-2\) respectively.
The claim evaluates at the two preimages directly, and its \(k=N\) is even.

Ked26 footnotes 1 and 2 on printed pp. 5–6 explicitly qualify Ked24 (2.2) and Lemma 5.1.
The author specifies the left presentation as intended, says that the two presentations coincide only after inverting two, and excludes a zero common to all indices from the repetition test.
The phase changes and specialization above are local interpretations and checks.
The footnotes do not announce those changes.
In Ked24 U002 the initial polynomials share \(X-2\), and its recurrence preserves this factor and monicity in degree \(2n+1\).
This disproves the unrestricted implication in the earlier paper.
Ked26 Lemma 3.10 uses a different recurrence and requires a nonzero root occurring twice but not always.
The candidate uses its multiplier argument with explicit amplitudes and treats universal zeros separately.
The unqualified at-most-once wording of Remark 3.12 still needs the common-root exclusion, since multiplying a monic sequence satisfying (3.1) by \(X-2\) preserves the recurrence and monicity.

For Ked26 Lemma 3.11(a), the U002 example \(P_0=1,P_1=X+1\) remains monic integral of degree \(n\).
The signed values at \(-1\) begin \(1,0\) and satisfy \(b_n=2b_{n-1}+b_{n-2}>0\) for \(n\ge2\).
This unit occurs only once and gives \(\alpha+\alpha^{-1}-4=-6\).
The interval condition in Remark 3.9 is absent from the printed lemma.
The example refutes the unrestricted recurrence conclusion, without deciding its uses under additional assumptions or part (b).
I used no abelian variety theorem, general recurrence expansion or classification from either paper.

The local Mil22 PDF identifies itself as the 2022 Kea Books edition on PDF p. 4, while the bibliography describes course notes version 5.10.
Printed pp. 7–8 support rational integrality, monic factors and the subring assertion in Aside 1.15.
They do not state transitivity of integrality as cited at v943 line 237.
I accept that exact standard input from The26b, Commutative Algebra, revision ed88ff78, Lemma 36.6 (Tag 00GN), printed/PDF p. 77.
Lemmas 36.4–36.7 apply to \(\mathbb Z\subset\mathbb Z[y,y^{-1}]\subset\mathbb Z[y,y^{-1},x,x^{-1}]\) because \(y,y^{-1}\) are roots of unity and the displayed quadratic is monic.
I checked the statements and the finite-subalgebra argument there.
This resolves the mathematical premise while leaving a source correction for the responsible author.
I checked Sha23 through its disk comparison proof and accepted the argument principle at statement level.
I checked the Mil22 resultant and symmetry statements and the Smy08 product convention at their applications, without a recursive audit of textbook proofs.

### Scope for Lehmer's problem

The prescribed divisor fails at every positive shift, while other complements of growing degree remain open.
The exact negation of the v938 supply would require some \(\varepsilon_0>0,D_0\) such that every admissible pair at even \(d\ge20\) above \(D_0\) has \(\max(\eta_+,\eta_-)\ge\varepsilon_0\).
Neither that negation nor a simultaneous shrinking integer supply follows from the shift argument.
Even excluding that entire mechanism would leave the unrestricted alternative for integer polynomials undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v943.md#statement) | All hypotheses, the three conclusions, variable and fixed inputs, and the introductory equality qualification. |
| [Finding](#finding) | [Source identities](../../claims/Yin_C_G0345_v943.md#source) | Both index changes, rational substitutions, polynomial continuation and equal-index specialization. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0345_v943.md#phase) | Both corrected counts, degree zero, the closed-disk limit, endpoint ratios and strict alternation. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v943.md#origin) | Removal of all roots at minus one, signs, (2) and divergence of the remaining degree. |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G0345_v943.md#outside) | Degree exhaustion, both branches of (1), uniformity, equality, strict motion, convergence and (3). |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v943.md#division) | Identity (4), leading coefficient and nonzero remainder of strictly lower degree at every positive shift. |
| [Finding](#finding) | [Repetition](../../claims/Yin_C_G0345_v943.md#repetition) | Both amplitude cases, integrality with the citation qualification, unit factors and fixed-degree finiteness. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v943.md#limits) | Both directions of the exact measure limit, multiplicities and surviving construction question. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Conditional transfer and its hypotheses only. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Interval, trace, order of the resultant and measure convention. |
| [Finding](#finding) | [v938 integer data](../../claims/Yin_C_G0345_v938.md#inputs) | Even degree parameter, signs, exact division and normalization of the quotient. |
| [Finding](#finding) | [v938 provenance](../../claims/Yin_C_G0345_v938.md#provenance) | Source precedents and the open-disk restriction. |
| [Finding](#finding) | [v938 proof](../../claims/Yin_C_G0345_v938.md#proof) | Power sums, strict disk bound for A, value at zero, monic quotient, winding and roots of the prescribed factor. |
| [Finding](#finding) | [v938 radial argument](../../claims/Yin_C_G0345_v938.md#radial) | Simultaneous zeros and both inequalities for each sign, applied to the shifted input. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Resultant product and the two exterior contributions in (3), including the limit criterion. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Formula (7), Laurent cancellation, divisibility, degree and leading coefficient of V. |
| [Finding](#finding) | [v938 scope](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous integer supply and scope of its negation. |
| [Finding](#finding) | [v938 selection](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Actual assessment and selected evidence for the unchanged inputs above. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent v938 coverage of those inputs and source qualifications, excluding any automatic extension to shifts. |
| [Finding](#finding) | [Ked24 editions](../literature/Ked24/readme.md#editions) | Article identity, preprint date, page mapping, notices and stated search limits. |
| [Finding](#finding) | [Ked24 U001](../literature/Ked24/Yin_U001.md#ked24-u001) | Real monic inputs and closed versus open disk conclusions. |
| [Finding](#finding) | [Ked24 angles](../literature/Ked24/Yin_U001.md#angle) | Radian mismatch, branches and both one-sided continuations at each exceptional angle. |
| [Finding](#finding) | [Ked24 levels](../literature/Ked24/Yin_U001.md#phase) | Real-part test, number of levels and printed endpoint slip. |
| [Finding](#finding) | [Ked24 journal identity](../../literature/pdf/Ked24.pdf#page=1) | Cover and printed pp. 43 and 58, title, DOI and page correspondence. |
| [Finding](#finding) | [Ked24 preprint identity](../../literature/pdf/Ked24--arxiv-v3.pdf#page=1) | Title, preprint version and date. |
| [Finding](#finding) | [Ked24 U002](../literature/Ked24/Yin_U002.md#ked24-u002) | Common factor counterexample and precise scope of both author footnotes in Ked26. |
| [Finding](#finding) | [Ked24 journal](../../literature/pdf/Ked24.pdf#page=5) | 2024, printed p. 46, (2.2)–(2.4), trace, ring comparison and summands. |
| [Finding](#finding) | [Ked24 Lemma 4.1](../../literature/pdf/Ked24.pdf#page=7) | Printed pp. 48–49, hypotheses and the two root conclusions for all nonnegative indices. |
| [Finding](#finding) | [Ked24 proof](../../literature/pdf/Ked24.pdf#page=8) | Printed p. 49, angular branches, (4.2)–(4.3) and claimed displacement. |
| [Finding](#finding) | [Ked24 Lemma 5.1](../../literature/pdf/Ked24.pdf#page=9) | Printed p. 50, (5.2) and the missing universal-zero exclusion. |
| [Finding](#finding) | [Ked24 preprint algebra](../../literature/pdf/Ked24--arxiv-v3.pdf#page=3) | arXiv:2107.12453v3, p. 3, (2.2)–(2.4) compared to the journal. |
| [Finding](#finding) | [Ked24 preprint winding](../../literature/pdf/Ked24--arxiv-v3.pdf#page=5) | Preprint pp. 5–6, Lemma 4.1, parametrization and real-part proof. |
| [Finding](#finding) | [Ked24 preprint recurrence](../../literature/pdf/Ked24--arxiv-v3.pdf#page=6) | Preprint p. 6, end of the count and Lemma 5.1. |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Publication date, cover offset, references to Ked24 and scope of the reported search. |
| [Finding](#finding) | [Ked26 U001](../literature/Ked26/Yin_U001.md#ked26-u001) | Definition of the summands, indices and open-disk hypotheses. |
| [Finding](#finding) | [Ked26 phases](../literature/Ked26/Yin_U001.md#phase) | Quadratic branch at zero, continuous sign and invalid levels in the count and alternation. |
| [Finding](#finding) | [Ked26 specialization](../literature/Ked26/Yin_U001.md#specialization) | Equation (5.7), failed following display, corrected summand and integral image. |
| [Finding](#finding) | [Ked26 U002](../literature/Ked26/Yin_U002.md#ked26-u002) | Distinct printed hypotheses of Lemmas 3.10 and 3.11(a). |
| [Finding](#finding) | [Ked26 journal identity](../../literature/pdf/Ked26.pdf#page=1) | Cover, title, date, DOI, printed pp. 1–3 and context of the change in indexing. |
| [Finding](#finding) | [Ked26 unit example](../literature/Ked26/Yin_U002.md#example) | Monicity, signed recurrence, occurrence at a single index and trace outside the interval. |
| [Finding](#finding) | [Ked26 use limits](../literature/Ked26/Yin_U002.md#use) | Missing conjugate restriction and limit on applying the converse to a unit quotient. |
| [Finding](#finding) | [Ked26 recurrence](../../literature/pdf/Ked26.pdf#page=5) | Printed p. 4, (3.1) and the quadratic in (3.3). |
| [Finding](#finding) | [Ked26 ring notice](../../literature/pdf/Ked26.pdf#page=6) | Printed p. 5, footnote 1, (3.4)–(3.5) and limits on specialization. |
| [Finding](#finding) | [Ked26 repeated roots](../../literature/pdf/Ked26.pdf#page=7) | Printed p. 6, Remark 3.9, Lemmas 3.10 and 3.11(a), multiplier reasoning and footnote 2. |
| [Finding](#finding) | [Ked26 auxiliary polynomials](../../literature/pdf/Ked26.pdf#page=8) | Printed p. 7, scope of Remark 3.12 and definition (4.1). |
| [Finding](#finding) | [Ked26 transform](../../literature/pdf/Ked26.pdf#page=9) | Printed p. 8, (4.3), (4.6) and (4.7) including the sign at zero. |
| [Finding](#finding) | [Ked26 Lemma 5.1](../../literature/pdf/Ked26.pdf#page=10) | Printed p. 9, interlacing convention, hypotheses, (5.2) and (5.3). |
| [Finding](#finding) | [Ked26 root proof](../../literature/pdf/Ked26.pdf#page=11) | Printed pp. 10–11, value at zero, (5.4), phase count and interlacing. |
| [Finding](#finding) | [Ked26 remarks](../../literature/pdf/Ked26.pdf#page=12) | Printed p. 11, Remark 5.6 on shifts and (5.7), following display and Remark 5.8 on the ratio test. |
| [Finding](#finding) | [Ked26 integral image](../../literature/pdf/Ked26.pdf#page=13) | Printed p. 12, Remark 5.9 for comparison only. |
| [Finding](#finding) | [Ked26 reference](../../literature/pdf/Ked26.pdf#page=34) | Printed p. 33, identification of reference [3] with Ked24. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Ked24, Ked26, Sha23, The26b and Mil22 identities, with the Mil22 edition discrepancy. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality and multiplicity for the v938 input A. |
| [Finding](#finding) | [Sha23](../../literature/pdf/Sha23.pdf#page=83) | May 2023 notes, Theorem 7.43 and Corollary 7.44 on pp. 81 and 83–84, including the homotopy argument. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and natural logarithm only. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed p. 322, (2) for the total root product. |
| [Finding](#finding) | [Mil22 edition](../../literature/pdf/Mil22.pdf#page=4) | Publisher and date of the actual retained book. |
| [Finding](#finding) | [Mil22 citation](../../literature/pdf/Mil22.pdf#page=17) | Printed pp. 7–8, Proposition 1.11 on rational roots and limits of the citation for transitivity. |
| [Finding](#finding) | [Mil22 factors](../../literature/pdf/Mil22.pdf#page=18) | Printed p. 8, Proposition 1.14 and Aside 1.15 for monic rational factors and the subring assertion. |
| [Finding](#finding) | [Mil22 resultant](../../literature/pdf/Mil22.pdf#page=82) | Printed p. 72, Proposition 4.35(b) with monic first argument over the rational function field. |
| [Finding](#finding) | [Mil22 symmetry](../../literature/pdf/Mil22.pdf#page=110) | Printed p. 100, Theorem 5.36 over the integers for the coefficients of the product. |
| [Finding](#finding) | [The26b edition](../../literature/pdf/The26b--algebra-20261002.pdf#page=1) | Commutative Algebra, revision ed88ff78, compiled 14 July 2026. |
| [Finding](#finding) | [The26b integrality](../../literature/pdf/The26b--algebra-20261002.pdf#page=76) | Printed pp. 76–77, Definition 36.1 and finite integral generators in Lemmas 36.3–36.5. |
| [Finding](#finding) | [The26b transitivity](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | Lemma 36.6, Tag 00GN, and Lemma 36.7 for the exact standard premise in the repetition argument. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the individual objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the unnormalized logarithmic measure, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December requirement of full arithmetic data and control of the complement. |
| [Finding](#finding) | [Construction](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Context of the integer supply question only. |
| [Finding](#finding) | [Prescribed factor](../../strategies/Yin_S_G0019.md#prescribed-factor) | Joint coefficient constraints and limit on the use of Ked26. |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal seed assumptions as context only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank compared with retaining complete inputs. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of that comparison only. |
