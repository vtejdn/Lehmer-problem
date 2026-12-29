---
author: Yin
---

# Independent review of the derivative bound for four symmetric omissions

## Finding

At 2026-12-29T04:53 UTC I completed an independent review for Sheng Yin of the full statement and proof of C965 v10, SHA-256 `4C152DBB476C7C7DEEF5A70B09DC376AC0B854400F706DC7BFB0943F2084BDE4`.
I worked as an isolated agent outside proof development.
I formed and reported my initial findings from the candidate and the relevant mathematical arguments of C965 v7 and v4 before reading assessments, prior reviews or source inspection conclusions.

The argument proves \(|f'(0)|<8/5<(1+\sqrt5)/2\) for every meromorphic map on the open unit disk with \(f(0)=0\) omitting \(\pm1/\alpha,\pm1/\beta\) under the stated hypotheses.
For \(\alpha>\beta>0\) and \(r=(\alpha-\beta)/(\alpha+\beta)\), this covers all of \(1/5\le r\le1/\sqrt{13}\) with \(\alpha\ge(1+1/r)/2\) and all of \(1/\sqrt3\le r\le\sqrt5/3\) with \(\alpha\ge1+\sqrt2\).
A universal disk covering of the sphere with these four punctures based at zero satisfies these same hypotheses.
For the quadratic parameters \(r^2=j^2/(j^2+4c)\), the three examples with \(j=1\) give \(1/13,1/17,1/21\) and attain the lower threshold for \(\alpha\) in A.
The examples with \(j=2\) give \(1/2,1/3\) and \(\alpha=1+\sqrt{1+c}\) in B.
The two additional pairs give \(r=1/5,\sqrt5/3\), respectively, with sufficient \(\alpha\) in each case.

### Covering and the two omitted lifts

The Möbius map defining \(W\) has the four distinct images \(0,\infty,1,r^2\) in the stated order.
At poles the coordinate \(1/f\) gives the removable value \(r\).
Thus \(X=W/(W-1)\) is holomorphic into the twice punctured plane, takes value \(r/(1+r)\) at zero and omits the negative value \(r^2/(r^2-1)\).
The reflection \(z\mapsto\bar z/(\bar z-1)\) fixes zero and exchanges one and infinity.
With the chosen vertex order this fixes the vertex at infinity and exchanges the two finite vertices of the triangle, giving \(w\mapsto1-\bar w\) by uniqueness.
Applying this symmetry at \(r^2=x(d)\) gives \(1+is\).
The identity \(P(-\bar w)=\overline{P(w)}\) follows from reality on the imaginary axis and extends throughout the half-plane.
Hence both \(1+is\) and \(-1+is\) are omitted by the based lift of \(X\).

The two half-plane coordinates differ by a disk automorphism, whose derivative in modulus is the ratio of the target and source factors \(1-|z|^2\).
In the coordinate based at \(i\), local inversion and \(X'(0)=2\alpha x(b)(1-x(b))f'(0)\) give derivative modulus \(2\alpha g'(b)|f'(0)|\).
The value is \(g(b)\), so (2) follows with \(g'(b)>0\).
This also covers \(f'(0)=0\).

### The logarithm and the second estimate

Direct substitution gives \(C(-1+is)=1/(1-is)\) and the quotient in (3), with strictly positive real part.
The factors \(p/Z(0)\) and \(1/(1-is)\) have moduli one and \(e^{-h}\), respectively.
The zero-free disk map \(pZ/Z(0)\) therefore omits \(e^{-h-i\theta}\).
Its negative logarithm with initial value \(v>0\) exists on the simply connected disk and omits \(h+i\theta\) in the right half-plane.
This point differs from \(v\) since \(it\ne-1+is\), giving \(0<q<1\) after centering.
Differentiation gives \(|G'(0)|=|Z'(0)|/(2pv)\).
For a disk map fixing zero and omitting any point of modulus \(q\), moving that point to zero and taking the negative logarithm gives the Schwarz bound \((1-q^2)|G'(0)|/q\le2\log(1/q)\).
Together with \(2pv/(1-p^2)=v/\sinh v\), this proves (4).

### Uniform estimates

I checked the inverse branch, oddness and normalization used from C965 v7.
The cusp terms each have Schwarzian coefficient \(1/2\), and the chain rule gives \(\{g,u\}=-1/(8\cosh^2(u/2))\).
Hence \(Y''=Y/(16\cosh^2(u/2))\) with \(Y(0)=1\) and \(Y'(0)=0\).
The resulting comparison with \(1\), the tangent of \(1+\tfrac14\log\cosh(u/2)\) at \(\log4\), and \(\cosh(u/4)\) holds on all of \(u\ge0\).
The integrals of \(1/\cosh^2(u/4)\) and \(1/m(u)^2\) from zero are \(4\tanh(u/4)\) and \(u/(0.95m(u))\), respectively.
The increasing bounds for \(g\) give the stated rectangles via \(T=(1+g)/(1-g)\), including the negative part of the interval for \(d\) by \(T(-u)=1/T(u)\).
In A the logarithmic derivative of \(1+0.8\sinh^2(b/4)\) is less than \(\tfrac12\tanh(b/4)\), proving the required decrease after division by \(1+e^b\).
I obtained upper bounds \(2.07670\) and \(1.85738\) for \(U\) in A and B.

I checked the numerical comparisons by rational arithmetic using the displayed exponential polynomial and tail of ratio \(z/18\), with reciprocals for negative exponents.
I also checked \(4.35<L<4.4\) by the beta series through degree four and the stated tail in C965 v7.
The maximum corner values of \(p^2\) are \(881/7349\) and \(634/3125\).
For a proposed upper bound \(P_0<1\), separate convexity of the cleared difference with quadratic coefficients \(1-P_0^2\) extends the corner check to each rectangle.
The sign of the derivative of \(p^2\) in \(s\) is the sign of \(s^2-1-t^2\), giving \(v\le\operatorname{arsinh}t\) in A.
In B the numerator of \(p^2\) is at least one.
These comparisons and the monotonicity of \(\log(1+s^2)\) give the stated intervals for \(v,h\).

On both rectangles \(1+s^2-t^2>0\), and the ratio \((1+s^2-t^2)/(1+s^2+t^2)\) increases with \(s\) and decreases with \(t\).
The maximum tangents are \(94913/102875\) and \(46787/109875\), giving the two angle bounds.
Writing \(q^2=1-4vh/((v+h)^2+\theta^2)\) proves both monotonicities since \(0<h<v\).
After substituting the lower \(h\) and upper angle, the larger endpoint values of \(q^2\) are \(33073/149497\) and \(22525/69397\).
These are strictly below \(0.471^2\) and \(0.570^2\), and the cleared differences are convex in \(v\).
The exponential bounds give the stated lower bounds for \(\log(1/q)\).
The positive series for \(\sinh z/z\) gives monotonicity and its first four terms suffice for all four upper bounds on \(F\).
The products of the rational upper bounds are exactly \(1.59139552\) and \(1.597368\).

### Sources and limits

The mathematical texts preceding the assessment histories of C965 v7 and v4 reproduce the respective SHA-256 values recorded by R2580 and R2577 with one final newline.
I checked the applicable arguments against those findings and their bindings.
I accept the KRS11 arXiv v1 triangle covering on page 5 for three infinite orders and the equality after Corollary 2.7 on page 6 for the covering based at \(-1\) used in v7.
The disk is simply connected, the lifts are holomorphic by local inversion and the centered Schwarz estimates apply to holomorphic disk maps.
For these steps I relied on the recorded checks of Hat02 §1.3, Propositions 1.33–1.34, and ABR01 page 123.
For the positive beta parameters of v4 I relied on the checks of Nat26 (5.12.1) and (5.4.6).
I found no unresolved source dependency at these uses.
I did not reread the external originals, audit their proofs or recheck unrelated parameter cases in v4 and v7.
This review makes no deduction of the omissions from Mahler measure and no finding on Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two ranges](../../claims/Yin_C_G0965_v10.md#statement) | All meromorphic maps, both closed parameter ranges, strict constants, covering consequence and examples. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G0965_v10.md#triangle) | Möbius maps, poles, vertex correspondence, both reflected lifts and derivative normalization. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_G0965_v10.md#log) | Complex quotient, argument, branch, omitted point, centering and both derivative factors. |
| [Finding](#finding) | [Uniform bounds](../../claims/Yin_C_G0965_v10.md#bounds) | Comparison, endpoints, rectangles, monotonicity, convexity, rational tails and final inequalities. |
| [Finding](#finding) | [Inverse branch](../../claims/Yin_C_G0965_v7.md#inverse) | Side, oddness, covering derivative and differential equation for \(Y\). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0965_v7.md#bounds) | Global bounds for \(Y\) on the nonnegative axis and bounds for \(L\). |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0965_v7.md#numbers) | Beta series tail for \(L\) and tangent comparisons. |
| [Finding](#finding) | [Beta series](../../claims/Yin_C_G0965_v4.md#three) | Normalization and positive coefficients for \(L\). |
| [Finding](#finding) | [Punctured disk](../../claims/Yin_C_G0965_v4.md#four) | Triangle orientation, side correspondence and derivative estimate for one nonzero omission. |
| [Finding](#finding) | [Triangle covering](../literature/KRS11/Yin_U001.md#cover) | Reflected covering and inverse on open sides with all three orders infinite. |
| [Finding](#finding) | [Equality](../literature/KRS11/Yin_U001.md#hempel) | Covering derivative at \(-1\) in v7. |
| [Finding](#finding) | [Source inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition, recorded statements and inspection limits. |
| [Finding](#finding) | [Review of v7](Yin_R_G2580_v1.md#finding) | Fixed text, inverse branch, normalization, comparison and constants. |
| [Finding](#finding) | [Sources for v7](Yin_R_G2580_v1.md#sources-and-limits) | Applicability of the covering, lifting and Schwarz lemma evidence. |
| [Finding](#finding) | [Review of v4](Yin_R_G2577_v1.md#finding) | Fixed text, beta series, triangle orientation and punctured disk estimate. |
| [Finding](#finding) | [Sources for v4](Yin_R_G2577_v1.md#sources-and-limits) | Recorded KRS11, lifting, Schwarz lemma, beta and gamma checks. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Source locations for lifting, the holomorphic Schwarz lemma and the beta integral. |
