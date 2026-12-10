---
author: Yin
---

# Review of endpoint poles for bounded type IV inputs

At 2026-12-10T13:39 UTC the reviewer examined the two sections submitted for \(G0914\), physical version 9, and the specific interlacing and disk-limit results used in their proofs.
The reviewer took no part in developing this endpoint argument and received the text and scope without a substantive development discussion or a prior conclusion about it.

<a id="finding"></a>
## Contact order, the intermediate zero and the two integral models

The pole orders follow for every bounded-input limit specified in the statement.
The two finite models realize the extreme orders three and five at a collapsed endpoint.

### Signed residues and passage to the limit

The type IV trace function has one negative residue \(-C_i\) at \(v_i>4\) and positive residues at each nonzero compact pole.
Writing \(t_i=1/r_{P,i}\), the derivative of \(y=2+z+z^{-1}\) at \(t_i\) is \(1-t_i^{-2}<0\).
In \(G_i=2-1/((1-z)U_i)\), the residue in the \(y\) coordinate is therefore \(-(1-t_i^{-2})/((1-t_i)U_i'(t_i))\).
The disk-limit result gives \(t_i\to t\in(0,1)\), locally uniform convergence on a neighborhood of \(t\), and a simple zero of \(U\) at \(t\).
Cauchy's derivative formula gives \(U_i'(t_i)\to U'(t)\ne0\), so \(C_i\) tends to a finite strictly positive number.

The simple and unique crossing \(y_i\in(4,v_i)\) has positive derivative since \(G_i-2\) has positive sign all the way from the right of the crossing to the exterior pole.
In the first derivative each compact term is negative and the exterior contribution is \(C_i/(v_i-y)^2\).
In the second derivative the compact terms are positive and the exterior contribution is \(2C_i/(v_i-y)^3\).
For \(4<y<4+\varepsilon\) with \(4+2\varepsilon<v\), \(v_i-y\) is eventually bounded on both sides by positive constants.
Thus \(G_i'\le M\) and \(G_i''\ge c>0\) hold uniformly for the chosen sequence and interval.
Integration to the right of \(y_i\) gives the quadratic lower bound \(\tfrac12c(y-y_i)^2\) and the linear upper bound \(M(y-y_i)\) on \(G_i-2\).
For each fixed \(y\) in that interval, \(y_i<y\) eventually and its inverse image on the interior real branch lies strictly between \(t\) and \(1\).
Here \(U\ne0\), so locally uniform disk convergence suffices to pass both inequalities to the limit.

Using \(y-4=(1-z)^2/z\), the positive rational function \(-1/((1-z)U)\) thus has a zero at one of order at least two and at most four.
Its order is integral, so the pole order of \(U\) belongs to \(\{3,4,5\}\), and \(U\) is negative immediately to the left of one.
The identities for \(V\) and \(W\) have numerators \(2(1-z)U-1\) and \((1-z)^2U+z\), respectively, and common denominator \(1+z\).
If \(m\ge3\) the leading pole in each numerator survives, with orders \(m-1\) and \(m-2\).

Reversal in degree \(\deg P_i\) takes \(P_i-D_i\) to \(P_i-zD_i\) since \(D_i\) is reciprocal of degree \(\deg P_i-1\).
Its sole open-disk zero is the simple reciprocal of the unique exterior root \(\theta_i\) of \(P_i-D_i\).
The additional factor \(z-1\) in \(W_i\) is a boundary factor and \(1/\theta_i\ne1/\tau_i\) by exterior ordering.
On a subsequence \(\theta_i\to\theta\), the plastic lower bound keeps \(\theta>1\), and the first input-radius comparison gives \(r-\theta>0\).
The pole \(1/\tau_i\) leaves each compact subdisk, \(W_i\to W\) locally there, and \(W(0)=1\).
On a small circle about \(1/\theta\) avoiding zeros of \(W\), the argument principle gives precisely one zero counting multiplicity.
Any additional zero would force zeros of \(W_i\) on another disjoint disk.
For the excluded polynomial example the claimed numerator is \((1-z)^2+z^2+z^3(1-z)>0\) on \((0,1)\).

### Endpoint examples

In degree three the circle roots are precisely \(-1\) for \(P\) and \(+1\) for \(Q\).
The quadratic factors have distinct simple positive pairs since \(b=2a-2>a\ge3\), with \(r_Q>r_P\).
Expanding gives \(F=(z+1)(z-1)^3\) and \(P-Q/(z-1)=z(z-1)(z-a+1)\).
For \(\theta=a-1>1\), \(\theta+\theta^{-1}<a\) gives \(\theta<r_P\).
The factor \(z^2-az+1\) has value \(2-a\ne0\) at one, proving that \(U\) has pole order three.
One obtains \(G-2=(y-4)/(a+2-y)\), with positive first-order contact from the right and exterior residue \(-(b-a)\).

In degree five, \(2+z+z^{-1}\) decreases strictly from four to zero on the upper semicircle.
The order \(4>2>4-2\sqrt2>0\) gives the alternating labels \(Q,P,Q,P\), including both endpoints.
Conjugation gives alternation on the other semicircle.
The two exterior traces satisfy \(4<6<4+2\sqrt2\), so both exterior pairs are simple positive pairs in the indicated order.
These lists exhaust the degree and show coprimality.
The lifts \(z^2A(y),z^2B(y)\) are monic integral reciprocal quartics with constant term one.
Since \(B=A-4\), the partial fraction residues are \(+1\) at two and \(-1\) at six.
Also \(G-2=-(y-4)^2/A(y)\) and \(A(4)=-4\), giving positive second-order contact.
Using \(2A-B=(y-4)^2\) gives \(F=(z+1)(z-1)^5\), while \(P(1)=-8\) makes this pole order five for \(U\).
Direct expansion gives \((P-Q/(z-1))/z=(z-1)h(z)\) for \(h=z^3-3z^2-z-1\).
Its discriminant is \(-176\), \(h(3)=-4\), \(h(4)=11\), and neither rational candidate \(1,-1\) is a root.
The other two roots are complex conjugates of modulus \(\theta^{-1/2}\) by the constant term, and \(h(2+\sqrt3)=2(2+\sqrt3)-2>0\) places \(\theta<r_P\).
In each example reversal gives the simple zero \(1/\theta\) of \(W\) and its denominator has no open-disk zero.
The examples concern the endpoint itself and leave both a genuine near-one Salem sequence and realization of its possible limiting orders open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Endpoint contact](../../claims/Yin_C_G0914_v9.md#contact) | Residue limit and signs, uniform derivative bounds, fixed-point limit, rational pole orders, sign of \(U\), intermediate disk zero and excluded candidate. |
| [Finding](#finding) | [Integral endpoint models](../../claims/Yin_C_G0914_v9.md#models) | Interlacing, exterior ordering, factorizations, intermediate roots, and exact contact and pole orders for both examples. |
| [Finding](#finding) | [Signed trace expansion](../../claims/Yin_C_G0904_v189.md#poles) | Signs in the finite expansion and the unique simple real crossing between four and the exterior pole. |
| [Finding](#finding) | [Full Pisot factorization](../../claims/Yin_C_G0904_v189.md#pisot) | Unique exterior zero of \(P-D\), reversal, ordering and plastic lower bound. |
| [Finding](#finding) | [Radius comparison](../../claims/Yin_C_G0914_v8.md#radii) | Positive limiting separation of \(r_{P,i}\) from \(\theta_i\). |
| [Finding](#finding) | [Bounded-input limits](../../claims/Yin_C_G0914_v8.md#limits) | Rationality, normalization, locally uniform disk convergence and the simple open-disk zero of \(U\) as inputs. |
