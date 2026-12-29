---
author: Yin
---

# Independent review of the first coefficient in a polynomial pencil

<a id="finding"></a>
## Finding on the entire argument

At 2026-12-29T04:26 UTC I found the full argument of [C965 v5](../../claims/Yin_C_G0965_v5.md#statement) correct for fixed \(q\ge3\), arbitrary complex pairs as stated and parameters converging to distinct finite limits.
The gap for fixed parameters follows whenever \(R<1\) and \(|v|\ge1\).
I reviewed the working text before assessment, SHA-256 `FC4284FDF65E4F5895896B6B5AEEF47931ABEF6A258C4FE3EE7E63281FF16E7E`.
I was an isolated agent for Sheng Yin and had no role in developing the proof.
I formed and reported my initial finding from that text and its mathematical inputs before consulting prior assessments, reviews or the background of the question.
I then checked the cited assessments, bindings, source evidence and comparisons.

### Normalization and radial cost

The two quadratic expressions (3) and (4) of C965 v2 split over \(\mathbb C\) into factors of the form \(A-yB\).
The strategy and Task links in the introduction give the motivation.
The proof handles the zero model directly and uses no classification of quadratic forms.

The punctures are distinct and avoid zero even if one is infinity.
The universal cover cannot be compact, and sending one puncture to infinity rules out the plane by little Picard applied to the other two omissions.
Precomposing with a disk automorphism gives \(\pi(0)=0\) and \(\pi'(0)>0\).
Lifting any competing map at zero and applying Schwarz gives the exact maximum \(R\), attained by the cover.

The normalized common divisor and each quotient pencil member have constant term one and nonnegative logarithmic measure.
Division preserves the first nonzero coefficient of \(B\), and simultaneous power substitution preserves coprimality, the coefficient and probability means while multiplying its order.
Thus the large-order reduction covers bounded orders as well.

For the three rows \((1,-y_i)\), the determinants stay bounded away from zero and all entries stay bounded.
I checked the fixed-form argument of v904 at two coordinates.
After rescaling around the selected disk its doubled mass is bounded by a constant times its own mass \(M\).
In a violating sequence the three scalar Green potentials divided by \(M\) tend to zero in local \(L^1\) by the uniform area integral of the logarithmic kernel and zero counts \(o(M)\).
Every pair gives the full normalized envelope up to \(O(1/M)\).
Hence the pairs have the same finite limiting maximum of harmonic parts.
At each point at least two harmonic parts attain it.
The three closed sets of simultaneous attainment cover the disk, so some pair agrees on an open set and thus throughout.
Its maximum is harmonic, contradicting the unit mass tested by a cutoff.
Applying this estimate on \(2D\) counts zeros on \(16D\).
The bounded difference of log norms costs \(O(1)\) against the scaled cutoff Laplacian.

The continuous envelope has \(U(0)=0\), so the centered subharmonic formula gives exactly the weight in the claim.
The Harnack factor from \(3/4\) to \(1/2\) is \(1/5\).
Combining it for two rows with the mass bound times \(\log(3/2)\) bounds \(h(0)\).
Adding \(\log(4/3)\) times the central mass bounds the full weight through \(1/2\).
A counted zero has weight at least \(0.84t\), and bounded overlap permits charging the whole cost of the corresponding disks to \(O(\mu)\).
The remaining shallow layers number \(O(1+\log K)\).
On deeper layers Harnack on \(16D\) gives factors \(15/17\) on \(D\) and \(9/7\) on \(2D\) for the lower and upper estimates respectively.
The area budget divided by \(t^2bt\), then multiplied by \(t\), gives \(O((1+H_0)/(bt))\) for the large values of \(W\).
Elsewhere \(C e^{-bt/8}>(1+|y_1|)e^{1-0.98bt}\) on taking \(K\) large, so \(U\) is harmonic there.
The geometric sum costs \(O((1+H_0)/K)\), allowing absorption with \(K\) fixed independently of the input.
Now bounded central \(W\) and exponentially small \(g_B\) give strict dominance through \(1/2\).
For fixed large \(S\), eventually \(1-e^{-S/b}\ge S/(2b)\), so only \(bt\ge S/4\) remains and the cost is \(O(1/S+\mu)\).

### Limits and transfer

Each visible zero charges at least \(1/(bL)\) and removes at most \(2L/b\) radians, even when the image winds around a circle.
Markov's inequality at the dyadic samples adds \(O(S_0^{-1/2})\) by the uniform first bound in (2).
Coprimality makes \(P_i=0\) equivalent to hitting \(1/y_i\) in spherical coordinates, including \(y_i=0\).
The separated limiting triple permits convergent normalizations and diagonal Montel extraction on compact rectangles.
At a putative hit, subtracting the moving puncture in a fixed local chart permits Hurwitz, also at infinity.
For each fixed sample \(t\), Harnack gives the factor five on the smaller disk.
On its real interval \(t/2\le s\le3t/2\), the lower bound \(C e^{-5\sqrt t}\) dominates \(|y_1g_B|\) for large \(t\).
Passing to the limit at fixed points gives (5) along the whole tail and rules out any constant except zero.

The lift from the inverse branch fixing zero agrees with that branch along the tail by uniqueness.
The upper bound (5) gives the ray hypothesis at exponent one since \(\sqrt s=o(s)\).
In v905 (6), the quadrant damping bounds \(e^{cw}F(w)\) for \(0<c<1\).
Poisson reproduction to the right of a shifted vertical line removes any ray-dependent constant before the exponent tends to one.
Thus \(|F(w)|\le e^{-\Re w}\) independently of \(S_0\).
Taylor expansion now uses just the fixed cover, so the bound holds even when \(S_0>s\).
The truncated modulus is continuous on the sphere and any violating sequence of retained angles would have a contradicting subsequential limit.

Jensen for \(z^{-b}B\) gives the claimed sign since \(b\log|z|=-s\).
The logarithms remain integrable at circle zeros.
For discarded probability \(p\) and \(D_s=R+C_1 e^{-s}+\epsilon\) with fixed \(\epsilon>0\), the eventual upper bound is
\[
             (1-p)\log D_s+p s .
\]
This handles negative \(\log D_s\) as well.
After the input upper limit, let \(S_0\) tend to infinity at fixed large \(s\), remove the slack and then send \(s\) to infinity using (2).
This gives (1), and a sequence contradicting the asserted positive gap would have \(\limsup |v|\ge1>R\).
An integral pair has \(v\) a nonzero integer.

### Source scope and limits

I accept the classical inputs at the recorded statement and applicability depth.
The covering and lift use the Geyer, Gantumur and Hat02 references in R1504, with Schwarz and shifted Poisson bounds from ABR01.
The nonnegative harmonic estimates and spherical normality use ABR01, 3.4 and Zal75, §5, p. 816 as recorded in R1505, with Ryzhik, Theorem 8.30 for local Hurwitz.
The CE11 §3 normalization gives \(\Delta/(2\pi)\), and Hay59 (1.2) allows circle zeros after removal of the initial power.
I used the existing source inspections without reauditing the original publications.
I checked only the indicated portions of earlier arguments and made no numerical estimate of \(R\), application to a particular quadratic family or Task completion judgment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0965_v5.md#origin) | Quadratic motivation and comparison of the two zero-model arguments. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v5.md#statement) | All quantifiers, extremal derivative, implication (1) and fixed-parameter gap. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0965_v5.md#cost) | Common divisors, substitutions, (2)–(4), center, layers and absorption. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0965_v5.md#limit) | Both deletions, spherical compactness, moving punctures, constants and (5). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0965_v5.md#transfer) | Lift, uniformity, truncation, Jensen and order of limits. |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G0965_v2.md#statement) | Forms (3)–(4) for context only. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0345_v906.md#area) | Zero model, cutoff, center and layer argument. |
| [Finding](#finding) | [Rescaling comparison](../../claims/Yin_C_G0345_v1018.md#limit) | Moving omissions, discarded sets and ray estimate only. |
| [Finding](#finding) | [Local forms](../../claims/Yin_C_G0345_v904.md#area) | Estimate (A) at two coordinates, uniformity and Riesz normalization. |
| [Finding](#finding) | [Means](../../claims/Yin_C_G0345_v904.md#height) | Subharmonic formula (6) at the origin. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0345_v905.md#decay) | Bound (6) for the bounded analytic lift at exponent one. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability mean in one variable. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, zero costs, multiplicities and boundary zeros. |
| [Finding](#finding) | [R1503](Yin_R_G1503_v1.md#finding) | Prior coverage of v904 (A) and the centered formula. |
| [Finding](#finding) | [R1504](Yin_R_G1504_v1.md#finding) | Prior coverage of the ray bound and uniform constant. |
| [Finding](#finding) | [Covering sources](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Uniformization, Picard, lifting, Schwarz and Poisson reproduction. |
| [Finding](#finding) | [R1505](Yin_R_G1505_v1.md#finding) | Local mass, radial comparison and classical sources including CE11, ABR01, Montel and Hurwitz. |
| [Finding](#finding) | [R2433](Yin_R_G2433_v1.md#finding) | Prior coverage of the rescaling comparison only. |
