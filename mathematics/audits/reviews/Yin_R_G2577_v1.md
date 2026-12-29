---
author: Yin
---

# Independent review of the derivative bound for the quadratic forms

## Finding

At 2026-12-29T04:24 UTC I completed an independent check for Sheng Yin of the entire statement and proof of C965 v4, SHA-256 `2699BAB5019030AB5AB1AF5588C911469CE61BB7B1B99BF6AB9E7FA82789FAA6`.
I worked as an isolated agent outside proof development.
I formed and reported initial findings from the fixed text, the comparison formulas and the two KRS11 statements before reading previous inspection conclusions or review evidence.

The proof establishes \(|f'(0)|<99/100\) for every function meromorphic on the open unit disk with \(f(0)=0\) under the stated omissions and all positive integral \(h,c,j\) with \(j>h\) and \(h^2-4c\) positive and nonsquare.
The reduced lists of omissions suffice in both cases.
For the comparison with C965 v2, the positive coefficients \(h,j\) give the pairs of factors \(A+\alpha B,A+\beta B\) and \(A+\gamma B,A-\delta B\), respectively.
Changing a coefficient's sign reverses both corresponding signs and preserves the symmetric lists.
This comparison uses only the displayed forms.
The existence of a suitable map from a small Mahler measure remains open here, and this review makes no Task completion finding.

### Three omitted values

Since \(\gamma-\delta=j\) and \(\gamma\delta=c\), the three distinct omitted values have images \(0,1,\infty\) in the claimed order.
The local coordinate \(1/f\) at any pole gives the removable value \(\rho\in(0,1)\).
Differentiation at zero gives \(W'(0)=-2\rho\gamma f'(0)\).
Both \(W\) and the later covering \(V\) are holomorphic into the twice punctured plane and start at \(-\rho\), so Hempel's logarithmic term is \(\log R\) for each.

For the beta integral with both parameters \(1/4\), the binomial series converges uniformly on \([0,1/2]\) and its multiplier \(x^{-3/4}\) is integrable.
Doubling the half integral gives \(2^{3/4}S\) with the stated coefficients.
Since \(a_{n+1}/a_n=(n+3/4)/(n+1)<1\), the tail of \(S\) from \(n=2\) is at most \((4/9)(21/32)(1/2)=7/48\), whence \(L<4.45^2/(1.41\cdot3.14)<9/2\).
Thus the derivative is bounded above by \((2R+7)/(j(1+R))\le9/(2j)\), which suffices from \(j=5\) onward.

### The remaining case

The discriminant condition forces \(h\ge3\), and at \(j=4\) only \(h=3,c=1\) survive.
Substituting \(-1/\alpha\) into the transformation gives \(y=2-4/\sqrt5\in(1/5,1/2)\).
The vertex order \(\infty,0,1\) is cyclically correct for the chosen triangle.
The two stated reflections of its interior interchange respectively \(\infty,1\) and \(\infty,0\), fixing the remaining vertex in each case.
Uniqueness of the normalized triangle map therefore gives the stated symmetry identities.
Their fixed points on the respective vertical sides are \(1+i,i\), and each side runs monotonically upward toward the vertex over zero.

In the right half-plane \(u^2\) avoids the nonpositive real axis, so both comparison maps avoid \(0,1,\infty\).
Their lifts exist by simple connectivity, are holomorphic by local inversion and agree with the indicated side branches along the connected positive ray.
In disk coordinates \((u-1)/(u+1)\) and \((w-a-i)/(w-a+i)\) for \(a=1,0\), Schwarz's lemma gives exactly the two height inequalities.
The bounds \(\rho>1/4\) and \(y>1/5\) then give \(1\le t,s<2\).

The based lift of \(W\) through \(V\) exists on the whole disk and misses \(p\) since \(V(p)=y\).
The bound \(|p|^2\le1/5\) reduces to \(1+s^2+t^2-3st\le0\).
The polynomial is convex in each variable and has corner values \(0,0,0,-3\) on \([1,2]^2\).
Distinct vertical sides give \(p\ne0\).
The zero-free disk map \(B\) has a logarithm on the disk, and centering the right half-plane at \(-\log B(0)\) gives the derivative factor \(1/(2\log(1/|p|))\).
Since \(|B'(0)|=(1-|p|^2)|g'(0)|\), the resulting bound is \(x/\sinh x\), decreasing by the positive series for \(\sinh x/x\).
At \(x=\tfrac12\log5\) it gives \(\sqrt5\log5/4\).
Combining the chain rule with \(\log R<1/8\) gives the claimed strict estimate.
The degree-seven exponential sum at \(1.61\) is \(2520732605842991421/504000000000000000>5\), and the last rational upper bound is \(315721/320000<99/100\).

### Sources and limits

I checked the rendered KRS11 arXiv v1 pages 3, 5 and 6 against the source unit, including (1.3), the ideal triangle covering before Theorem 2.6 and the display after Corollary 2.7 with all three orders infinite.
I used R1504 for source locations and checked Hat02 §1.3, Propositions 1.33–1.34, on the simply connected domains and connected restrictions, and ABR01 p. 123 on the centered holomorphic disk maps.
I verified the positive beta parameters and normalization against Nat26 [5.12.1](https://dlmf.nist.gov/5.12.E1) and [5.4.6](https://dlmf.nist.gov/5.4.E6).
I accept these external statements at those uses and found no unresolved source dependency.
I did not audit the original proofs, the general multiplicity estimates or the classification in C965 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Derivative bound](../../claims/Yin_C_G0965_v4.md#question) | All parameters, meromorphic maps, full and reduced omissions, and strict constant. |
| [Finding](#finding) | [Three omissions](../../claims/Yin_C_G0965_v4.md#three) | Entire transformation, Hempel estimate, series bound and range from five onward. |
| [Finding](#finding) | [Fourth omission](../../claims/Yin_C_G0965_v4.md#four) | Entire small case, including symmetries, lifts, Schwarz estimates and arithmetic. |
| [Finding](#finding) | [Quadratic forms](../../claims/Yin_C_G0965_v2.md#statement) | Comparison with (3) and (4) only. |
| [Finding](#finding) | [Triangle covering](../literature/KRS11/Yin_U001.md#cover) | Ideal case, orientation, sides and local inverses. |
| [Finding](#finding) | [Hempel estimate](../literature/KRS11/Yin_U001.md#hempel) | Omitted values, normalization and both applications. |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition, scope and limits of the source check. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Source evidence for lifting, the holomorphic Schwarz lemma and the beta integral only. |
