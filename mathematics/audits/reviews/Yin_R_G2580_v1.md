---
author: Yin
---

# Independent review of the derivative bound for six real omissions

## Finding

At 2026-12-29T04:33 UTC I completed an independent review for Sheng Yin of the full statement and argument of C965 v7, SHA-256 `FDFE01D3D40B139E075B5B954E94BAD88DF680AA2C2909FE0CE03152E84D91DE`.
I worked as an isolated agent outside proof development.
I formed and reported my initial findings from the candidate and the relevant mathematical passages of C965 v4, C345 v905 and KRS11 U001 before consulting any assessments, prior reviews or conclusions about the extent of source inspection.

The proof gives \(|f'(0)|<99/100\) for every meromorphic \(f\) on the open unit disk with \(f(0)=0\) omitting \(\pm1,\pm\gamma,\pm1/\gamma\), where \(\gamma=(3+\sqrt{13})/2\).
This includes a universal covering based at zero.
At \(h=2,c=1,j=3\) the quadratic \(x^2-hx+c\) has a double root at one and \(x^2-jx-c\) has roots \(\gamma,-1/\gamma\).
The zero discriminant excludes this case from the assertion of C965 v4.
The review covers no deduction of the omissions from Mahler measure and makes no Task completion finding.

### Squaring and normalization

The Möbius factor \((1-f)/(1+f)\) is finite and nonzero, including its value \(-1\) at a pole as seen in the coordinate \(1/f\).
The two positive reciprocal arguments give opposite values of modulus \(\sqrt a\), and their negatives give the reciprocals.
These exhaust the two fibers after squaring, so \(W\) omits \(0,1,a^2,\infty\), starts at \(a\) and has derivative \(-4af'(0)\).

The cyclic order of the ideal triangle puts the side over \((0,1)\) on the imaginary axis running from infinity down to zero.
The reflection \(x\mapsto1-\bar x\) corresponds to \(w\mapsto1/\bar w\) by its action on the vertices, fixing \(i\) on that side.
Thus \(g(0)=0\), and \(g\) increases with nonvanishing derivative by local inversion.
The based lift of \(1-V\) squares to the identity by uniqueness and has derivative \(-1\) at zero, so it is negation by the Schwarz lemma.
This proves oddness since \(x(-u)=1-x(u)\).
The map \(z\mapsto z/(z-1)\) permutes the punctures and has derivative \(-4\) at \(1/2\).
Hempel's equality at \(-1\) therefore gives \(4|V'(0)|=2L\), and \(V(g(u))=x(u)\) gives \(g'(0)=1/(2L)\).

### Schwarzian and comparison

Universal covering inverses differ by disk automorphisms, so the Schwarzian is single-valued.
At each vertex the two adjacent reflections generate a nontrivial translation by two in absolute value after normalizing the vertical sides.
The resulting single-valued \(\exp(i\pi w)\) is bounded by one and must extend with a zero, since a local logarithm at a nonzero limiting value would contradict that translation.
A zero of any positive order gives \(w''/w'=-1/z+O(1)\) with holomorphic remainder and hence the stated double-pole coefficient \(1/2\).
Inversion at infinity contributes the factor \(x^{-4}\) under the chain rule.
Multiplying the difference from the proposed rational Schwarzian by \(x(1-x)\) leaves an entire function tending to zero.
This uses the uniqueness argument of C345 v905 with all three coefficients obtained here from punctures.

Substitution gives \(\{g,u\}=(x^2+(1-x)^2+x(1-x)-1)/2=-x(1-x)/2\).
Differentiating \(Y=(2Lg')^{-1/2}\) gives (2) with the stated initial data.
Positivity gives convexity and \(Y\ge1\) for \(u\ge0\).
Integrating twice gives \(1+\tfrac14\log\cosh(u/2)\) as a lower bound.
Its tangent at \(\log4\) has slope \(3/40\) and intercept strictly above \(1+0.22/4-3(1.4)/40=0.95\).
The derivative of the comparison expression for the upper bound equals \((Y''-Y/16)\cosh(u/4)\le0\), proving (3).

### Omitted lift and numerical bounds

Since \(0<a^2<a<1/2\), the based lift of \(W\) starts at \(g(b)\) and misses \(g(d)>g(b)>0\).
Centering gives \(0<p<1\).
Integrating \(g'=1/(2LY^2)\) first from zero and then over \([b,d]\) bounds the denominator of \(p\) below by \(1-bd/(2L)^2>0\) and the numerator above by \((d-b)/(2Lm(b)m(d))\).
For \(B=(p-G)/(1-pG)\), the logarithm branch with \(-\log B(0)=v\) maps to the right half-plane.
The centered Schwarz estimate gives \((1-p^2)|G'(0)|/p\le2v\).
The positive series for \(\sinh v/v\) proves monotonicity on \(v>0\).
Differentiating the centered lift at zero and \(V(g(u))=x(u)\) at \(u=b\) gives the stated factor \((1-a)(1-g(b)^2)/(4g'(b))\).

I checked the finite inequalities by rational arithmetic.
By symmetry the beta integral at \(1/4,1/4\) equals twice the integral over \([0,1/2]\), where the binomial series converges uniformly and the weight \(x^{-3/4}\) is integrable.
This gives \(2^{3/4}S\) and hence \(L=S^2/(\sqrt2\,\pi)\).
The partial sum exceeds \(4.40434\), and the decreasing coefficients give an upper bound below \(4.41073\) after adding \(4a_5/(21\cdot16)\).
The stated bounds on \(\sqrt2,\pi\) suffice for \(4.35<L<4.4\).
I checked the radical enclosure by squaring and both logarithm intervals using the degree-fourteen polynomial with the geometric tail ratio \(z/16\).
The same bounds give the two tangent comparisons, \(\cosh(0.914/4)<1.02622\) and \(0.155e^{1.86}<1\).
The rational upper bound for \(p\) is below \(0.154593\), and the four terms for \(\sinh(1.86)/1.86\) exceed \(1.68455>1/0.594\).
Finally \(0.714\cdot2.2\cdot1.027^2=1.6567683132\) and \(1.657\cdot0.594=0.984258\).

### Sources and limits

I accept the KRS11 arXiv v1 statements recorded in U001 at (1.3) on page 3, the ideal triangle passage on page 5 and the equality statement following Corollary 2.7 on page 6.
All three orders are infinite, and the transformed covering is holomorphic with base value \(-1\).
I checked the scope of R2577 against the unchanged mathematical text of C965 v4 and used its source evidence together with R1504 for Hat02 §1.3, Propositions 1.33–1.34, ABR01 page 123 and Nat26 (5.12.1) and (5.4.6).
The domains of the based lifts are simply connected, their restrictions are connected, the centered maps are holomorphic disk maps and the beta parameters are positive.
I found no unresolved source dependency at these uses.
I relied on the recorded source inspections without rereading the originals or auditing their proofs.
I did not recheck the other parameter ranges in C965 v4 or the polygon estimates in C345 v905.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Six real omissions](../../claims/Yin_C_G0965_v7.md#question) | Full meromorphic quantifier, prescribed values, derivative bound and covering consequence. |
| [Finding](#finding) | [Squaring](../../claims/Yin_C_G0965_v7.md#square) | All fibers, removable poles, base point and derivative. |
| [Finding](#finding) | [Inverse covering](../../claims/Yin_C_G0965_v7.md#inverse) | Side, symmetry, equality normalization, three cusps, Schwarzian and initial value problem. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0965_v7.md#bounds) | Comparison, lifted omission, Schwarz estimate, chain rule and strict conclusion. |
| [Finding](#finding) | [Rational estimates](../../claims/Yin_C_G0965_v7.md#numbers) | All series, tails and finite inequalities. |
| [Finding](#finding) | [Earlier case](../../claims/Yin_C_G0965_v4.md#question) | Quadratic parameters and exclusion by the discriminant only. |
| [Finding](#finding) | [Beta expansion](../../claims/Yin_C_G0965_v4.md#three) | Derivation and normalization of the series for \(L\). |
| [Finding](#finding) | [Side and disk estimate](../../claims/Yin_C_G0965_v4.md#four) | Vertex order, imaginary side, symmetry and logarithmic estimate for one omitted lift. |
| [Finding](#finding) | [Schwarzian comparison](../../claims/Yin_C_G0345_v905.md#cover) | Möbius invariance and uniqueness method only. |
| [Finding](#finding) | [Ideal triangle](../literature/KRS11/Yin_U001.md#cover) | Infinite orders, reflected universal covering and inverse on a side. |
| [Finding](#finding) | [Hempel equality](../literature/KRS11/Yin_U001.md#hempel) | Covering derivative at base value \(-1\) and normalization of \(L\). |
| [Finding](#finding) | [Source inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition, inspected passages and limits. |
| [Finding](#finding) | [Classical inputs](Yin_R_G2577_v1.md#sources-and-limits) | Lifting, Schwarz lemma, beta and gamma evaluations at the indicated uses. |
| [Finding](#finding) | [Source locations](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 lifting, ABR01 holomorphic Schwarz lemma and Nat26 beta integral only. |
