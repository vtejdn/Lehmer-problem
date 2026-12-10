---
author: Yin
---

# Review of the two dyadic trace comparisons for the negative plastic completions

At 2026-12-10T16:46 UTC the reviewer independently examined all four sections of registered G0917 physical version 11 and the three fixed interfaces cited there.
The reviewer had reviewed the definition and general inequalities in version 10 and developed a separate rational-index test for arbitrary trace pairs.
The reviewer did not develop the plastic completion calculation or receive its development discussion.

<a id="finding"></a>
## Zero defect at the first step and linear growth at the second

The first defect vanishes for every stated even \(N\), and the second is of order \(N\) on \(N=60j+8\) as \(j\to\infty\).
The fixed torsion table removes just the root \(1\) at the permitted indices, where the derivative of the numerator is \(7-N\).
The exterior root increases to \(\theta\) by the cited root-distribution argument, and the progression satisfies all four excluded-class conditions.
In any fiber over the powered positive exterior root, equality of moduli forces the preimage to be the unique exterior conjugate.
Transitivity gives the same one-element fiber size at all conjugates.
This verifies full degree for every positive power and the positive limiting logarithmic measure.

I recomputed the square identity using the even degree of \(B\), the two denominators \(w-1,-w-1\) and \(z=w^2\).
The outer product gives \(z^3-2z^2+z-1\), and the middle sum gives \(2(z-1)(z^2+1)\).
After centering, the middle term is \(4t\cos u\) and the imaginary part of the outer term carries the phase \((k-3/2)u\).
Expanding \(A_t(z)A_t(z^{-1})-t^2x^2(2-x)\) gives exactly the displayed amplitude margin.
At \(x=-2,2\) the margins are \(8t+1,1\), respectively.
The two endpoint derivatives restrict an interior minimum to \(-3/2<x<\sqrt2-1\), where \(x^2+x-1<0\).
The discriminant there is \(4(x-2)^2(x+1)^2(x^2+x-1)\), and the exceptional specialization \(x=-1\) gives \((3t-1)^2\).
Together with \(E(1,x)=(x-1)^2\) and \(E(0,x)>0\), this gives precisely the two stated zeros.
The subtracted amplitude is positive at both, so the cubic never vanishes on the circle.

There are two disk roots throughout the homotopy, and the real endpoints of \(-A_t\) on the upper semicircle are positive.
Conjugation symmetry in the argument principle gives the argument increment \(2\pi\) on that semicircle.
The first hits of the successive half-integer levels for the resulting phase are strictly ordered even if the phase fails to be monotone.
Away from the two exceptional parameters they give alternating strict signs and hence \(k\) distinct interior compact traces.
Direct division or endpoint differentiation gives \(B(1)=7-2k\), and evaluation gives \(B(-1)=1\).
Thus \(S_t(2)=7-2k<0\) and monicity supplies the remaining exterior trace.
Real-rootedness is closed under the two exceptional parameter limits.

The endpoint trace roots are simple and disjoint because the power degrees stay full and the two exterior roots differ.
At an internal multiple root the level function \(-S_0/(S_1-S_0)\) is analytic with a first nonconstant term of the root multiplicity \(h\).
For even \(h\) one side of the level has no nearby real preimage, and for odd \(h\ge3\) nearby levels have only one.
Persistence of \(h\) complex roots with multiplicities would contradict real-rootedness.
Each ordered root path therefore has a disjoint closed image interval, since the affine equation permits at most one parameter for any real value and at that parameter the roots are distinct.
This proves the asserted pairing starting from the smallest trace.

For the next step the phase equation is \(U(u)=(N-3)u/(2\pi)+\phi(u)\in\mathbb Z\), with endpoints \(0,k+1/2\).
The derivative of the fixed continuous argument is bounded, giving strict monotonicity for all sufficiently large \(N\).
The folds at \(m=2,4\) give the indicated end intervals and, at four, the additional middle interval about \(\pi/2\).
At the chosen cuts none of their boundaries contributes a root.
The two exterior traces form a final mixed pair, and reversing a list of \(2k\) compact traces preserves its disjoint pairs.
Substituting \(X=l+y\) in the interval counts gives the common integer part \(4l\), with the quarter offsets from \((N-3)/4\) and the endpoint offsets from \((N-3)/2=k-3/2\).
The real and imaginary parts of \(1+e^{iu}-e^{3iu}\) give the stated four strict angle ranges at odd multiples of \(\pi/8\), with the last argument continued past \(\pi\).
These ranges reproduce the floor vectors \((0,-1,-1,0,0,0)\) and \((1,-2,0,1,-1,-1)\) for one sufficiently small fixed positive \(\eta\).
All inequalities persist on a common interval \(I\), independently of large \(N\).
At successive specified cuts only the second-power count increases, by two, after a combined count \(8l+6\).
These two entries are one same-label pair and the pairs for distinct \(l\) are disjoint.
The admissible integer range for \(l\) has length \(|I|(N-3)/(8\pi)-1/2\), giving the stated lower bound with subtraction of two.
The upper bound \(k+1\) completes the asymptotic on the specified progression.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Irreducible inputs](../../claims/Yin_C_G0917_v11.md#family) | Congruence classes, degree, unique exterior conjugate, full-degree powers and limiting measure. |
| [Finding](#finding) | [Squared trace pencil](../../claims/Yin_C_G0917_v11.md#pencil) | Coefficient products, centered phase, discriminant and endpoint tests, root count including exceptional parameters. |
| [Finding](#finding) | [Paired endpoints](../../claims/Yin_C_G0917_v11.md#pairing) | Simplicity throughout the open segment, disjoint root paths and pairing orientation. |
| [Finding](#finding) | [Next squaring](../../claims/Yin_C_G0917_v11.md#fourth) | Folded angle counts, progression offsets, continuous argument, two strict floor vectors, parity and positive linear count. |
| [Finding](#finding) | [Negative completion roots](../../claims/Yin_C_G0345_v131.md#minus) | Single exterior root and its convergence from below to the plastic number. |
| [Finding](#finding) | [Cyclotomic factor table](../../claims/Yin_C_G0345_v131.md#torsion) | Removal of the simple root at one and the four excluded residue classes. |
| [Finding](#finding) | [Ordering convention](../../claims/Yin_C_G0917_v10.md#ordering) | Disjoint pairing from the smallest real trace and the value of \(D\) for totally real endpoints. |
