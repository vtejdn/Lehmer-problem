---
author: Yin
---

# Independent review of the short-arc test for exceptional crossings

<a id="finding"></a>
## The multiplier bound and the deletion test

At 2026-12-28T10:27 UTC I found the [short-arc estimate and its consequences](../../claims/Yin_C_G0961_v5.md#statement) valid at the stated quantifiers.
I reviewed the entire argument as an isolated Codex reviewer for Yin, with no role in its development.
The supplied revision had SHA-256 `79409A99F002FB863793BEC82D0270248C1F794299961DADE906E1B36BAA842B`.
I formed and reported my initial findings from the candidate and its necessary mathematical inputs before consulting prior assessments or review findings.
I then checked the applicable decisions, review coverage and source attribution.

### Separation and the logarithmic integral

For \(u=\pi/(2M)\) the sine weights are positive and at most one.
Their generating polynomial equals
\[
 \sum_{j=0}^{M-1}\sin((2j+1)u)z^j
 =\frac{\sin u\,(1+z)(1+z^M)}{1-2z\cos(2u)+z^2}.
\]
Evaluation at one gives \(1/\sin u\), and at \(e(x)\) the denominator has modulus \(4|\sin^2(\pi x)-\sin^2u|\).
This yields the stated relative entry, including zero at an antipode.
On each semicircle consecutive distances increase by at least \((1+\eta)/M\).
In the resulting row bound each summand before doubling is at most \(\pi^2/(16j^2-\pi^2)\), uniformly after extending by zero.
Dominated convergence gives a limit strictly below the telescoping value one for every fixed \(\eta>0\).
The diagonal is of order \(M\), so the resulting lower bound holds for every complex vector independently of the size and position of the set.

Evaluation is represented by \(v_M(y)\), hence the sum of squares is the squared projection norm.
The evaluation vectors are independent by (3), and their number is less than \(M\) by spacing for large \(M\).
The multiplier is nonzero, vanishes to order at least two at each node and has mean \(1-|X|/M\).
For the empty set it is identically one.

After removing points within \(2/M\), the separation of the augmented set multiplied by \(M'\) is at least \((1-\sigma)\min(2,1+\eta)>1\).
Taking the coefficient of \(v_{M'}(y)\) to be one in (3) bounds its distance from the remaining span below by a constant times \(\sqrt M\).
At most five factors restore the removed zeros, and \(M'-1+5h<M\).
Each factor contracts the circle norm and has modulus at least \(2h\,d(y,x)\) at the evaluation point, with \(h\) comparable to \(M\) for fixed \(\eta\).
Only a nearest point can have distance below \(1/(2M)\).
Squaring the resulting evaluation bound and dividing by \(M\) gives (5), also at a prescribed zero.
Off the \(1/M\) neighborhoods the logarithmic cost is controlled by (4).
Within each nearest-point region of distance below \(1/M\), the logarithmic singularity costs at most a constant times \(M^{-1}\int_0^1(1-\log v)\,dv\), even with overlaps or ties.
This proves (6) uniformly.

### Cyclic classes and the degree budget

After discarding \(a\) circle members put \(K=k-r-a\), \(s=K\bmod q\) and \(d=r+a+s\).
In a nonsingleton class the forward index gaps are \(q\) internally and \(q+s\) across the cut in the shortened list.
Any such gap spanning at most the test length would put at least \(q+1\) members on a closed arc, including both endpoints and counting repetitions.
This excludes coincidences and gives the required separation in both directions.
When \(K<q\) all classes are empty and the individual construction suffices.

With \(\omega=\delta/8\), the product \(M(1+\delta)q/L\) is at least \((1+\delta)(1-\omega-c_\delta)\).
The slack above \(1+\delta/2\) at \(c_\delta=0\) is positive for \(0<\delta<1\).
Since \(L/q\ge1/c_\delta\), one choice of \(c_\delta\) makes (6) applicable and gives \(d<\lfloor\omega L\rfloor\) with \(\lfloor\omega L\rfloor\) comparable to \(L\) for fixed \(\delta\).
The individual construction works for any such sublist because its factors require only nonzero nodes in the closed disk.
For \(d>0\) the parameter \(p=1+\lfloor(\lfloor\omega L\rfloor-1)/d\rfloor\) is at least \(\lfloor\omega L\rfloor/d\), giving cost \(O_\delta(d^2/L)\).
For \(d=0\) take the constant one.
Total degree in either direction is strictly below \(q(M-1)+\lfloor\omega L\rfloor\le L\).
Orders and logarithmic costs add, giving \(O_\delta((qK+d^2)/L)\) with the sharper square \((r+a)^2\) when \(q\mid K\).
Thus bounded \(q\) allows a linear number of suitably spaced crossings at bounded cost when \(r+a=O(\sqrt L)\).

### Arithmetic consequences and limits

The reduced quotient and prefix are unchanged by circle cancellation.
I checked that the multiplier satisfies every order and frequency requirement of v4, including double orders at repeated circle nodes.
The original integral denominator has constant term \(\pm1\), so the quotient multiplied by \(b\) has integral Taylor coefficients.
The visible pole makes its disk pole sum positive and reciprocity bounds the sum by \(m(D_{\rm in})\).
With bounded \(b,B_t\), a bounded cost on any subsequence would bound the radial characteristic there by v4 and contradict the uniform meromorphic gap as \(m(D_{\rm in})\to0\).
I used the [independent review of v4](Yin_R_G2483_v1.md#finding) for its majorant and radial passage and the [meromorphic review](Yin_R_G1477_v1.md#finding) for the underlying uniform gap.
The mathematical text of v4 before its assessment matches the revision inspected in the former review.

Suppose in addition \(L\to\infty\), \(r=O(\sqrt L)\) and \(k=O(L)\).
Then v4 gives \(k/\sqrt L\to\infty\) even if some \(k\ge L\).
Thus any sequence of integers \(q\ge1\) with \(qk=O(L)\) has \(q=o(\sqrt L)\).
If the least deletion count divided by \(\sqrt L\) failed to tend to infinity, a subsequence would have \(r+a=O(\sqrt L)\), satisfy the size restriction eventually and have bounded cost, a contradiction.
The conclusion holds for each fixed \(\delta\) and permits concentration on a small part of the circle.

The two integral seeds in (9)–(10) have degree \(n+1<2n\) and output \((z+1)P\).
For a Salem minimal polynomial \(P\), irreducibility prevents either seed from cancelling its unique disk root.
The only possible common circle factor is \(z+1\), and every remaining circle root is simple, so only negative crossings contribute circle members.
Bounded degree and bounded measure would bound all integral coefficients and allow only finitely many inputs, hence \(n\to\infty\) on a shrinking sequence.
With \(t=0\) we have \(L=n\), \(k\le n+1\), \(r=b=1\) and \(B_0=0\), as required.

### Source check

I verified [Aubel and Bölcskei, author manuscript, §4.2, p. 9, (12)](../../literature/pdf/AB19.pdf#page=9) against the cited source note.
The authors credit Moitra and require \(N>1+1/\Delta\) for wrap-around spacing \(\Delta\) in turns.
For at least two nodes, \(N=M\) and \(\Delta\ge(1+\eta)/M\) meet this strict threshold for \(M>(1+\eta)/\eta\).
Conjugating the nodes leaves the spacing unchanged.
This verifies the attribution independently of the local proof of (3).
I found no missing source for the substantive steps used here.
I did not re-audit the original Moitra paper, the deeper inputs of the meromorphic theorem or unrelated parts of the earlier claims.
This intermediate result gives a necessary concentration condition and leaves the unrestricted measure gap open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0961_v5.md#origin) | Individual costs and the possibility of linear counts at bounded cost under spacing. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0961_v5.md#statement) | All multiplier bounds, fixed excess spacing, variable integer counts, deletions, shrinking sequences and both Salem seeds. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0961_v5.md#spacing) | Weighted Gram matrix, relative entries and the uniform strict row bound in (3). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0961_v5.md#projection) | Projection dimension, orders, evaluation estimate and integrability in (4)–(6). |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0961_v5.md#packing) | Cyclic gaps, multiplicities, rounding, remainders and both degree bounds after deletions. |
| [Finding](#finding) | [Reduced pair](../../claims/Yin_C_G0961_v4.md#statement) | Definitions of the multiset and prefix, signed counts and required Laurent multiplier properties. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_G0961_v4.md#majorant) | Application of the positive logarithmic bound for arbitrary prefix length. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0961_v4.md#universal) | Uniform cost on the residual sublist, nonzero nodes and strict degree cutoff. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0961_v4.md#arithmetic) | Visible pole and bounded denominator and prefix, divergence for growing delay and the two seeds. |
| [Finding](#finding) | [Half-degree encoding](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Identities (9)–(10), integrality, seed degrees and shared factors. |
| [Finding](#finding) | [Meromorphic gap](../../claims/Yin_C_G0147_v201.md#poles) | Uniform positive pole sum under the radial hypothesis of (2)–(3). |
| [Finding](#finding) | [Review of v4](Yin_R_G2483_v1.md#finding) | Coverage of the unchanged multiplier estimate and arithmetic passage. |
| [Finding](#finding) | [Meromorphic review](Yin_R_G1477_v1.md#finding) | Prior proof coverage for the uniform gap without a pole count bound. |
| [Finding](#finding) | [Spacing comparison](../literature/AB19/readme.md#separation) | Attribution and strict spacing threshold in the author manuscript, p. 9, (12). |
