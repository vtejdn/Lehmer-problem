---
author: Yin
---

# Review of the higher-delay representation for a squared Pisot seed

On 11 December 2026 at 00:29–00:31 UTC a reviewing agent for Yin inspected the four sections prepared for G0147 v81.
The agent previously reviewed the positive trace measure used from G0147 v78, took no part in developing this representation, and received the fixed argument and its direct mathematical inputs without its development discussion, author explanations or prior findings about the representation.
The inspected wording includes both nonreciprocity hypotheses on the mass-one transfer and the comparison of the two minimum polynomials at their common exterior output.

<a id="finding"></a>
## The unique pole yields a Pisot minimum and preserves the complete measure

### The square equation and its converse

For the matching delay-one square in the nonlinear nonreciprocal setting, the finite trace equation applies to a positive real exterior zero, including a reciprocal quadratic output.
Writing \(y_0^2=2+\tau+\tau^{-1}\), it gives \(y_0=2J(y_0)\) at a regular point above the positive support.
Mass zero is impossible there, and the \(j\ge2\) estimate gives a fixed positive lower bound for \(\tau+\tau^{-1}-2\).
On the mass-one branch \(J\) is the Cauchy transform of the symmetrization of a positive probability, with at most one pole above 2 and its negative reflected partner.
Real exterior trace poles have positive residues.

For the converse at a nonpole zero \(y>2\) of \(y-2J(y)\), choose \(0<z<1\) with \(y=z+z^{-1}\).
Multiplication of the rational folding identity by \(D(z)D(-z)(1-z^2)\) gives the displayed formula since \(D(z)=\sigma h^*(z)(1+zS(z))\).
The product on the right extends to zero at this \(z\), even if a factor used in deriving the identity has a pole there.
In particular no division by \(h^*(z)\) or \(D(z)D(-z)\) is needed in this direction.
With \(d=\deg h\), degree preservation gives \(H(z^2)=(-1)^d h(z)h(-z)\), \(H^*(z^2)=h^*(z)h^*(-z)\), and \(\operatorname{sgn} H(0)=(-1)^d\).
Thus the vanishing brace is exactly the square bracket at \(z^2\), up to sign.
Its reciprocity up to sign yields a positive exterior root at \(z^{-2}\).
Distinct real \(y>2\) give distinct positive exterior roots.
Conversely, the forward equation at the given exterior root comes from the regular point supplied by G0147 v80.
These two uses suffice without treating poles of the trace expression as its zeros.

### The poles and the integral reciprocal representation

Substituting \(y=z+1/z\) in the original trace transform produces an integral rational expression with denominator of constant term one after normalization.
The two terms used for its odd part are exchanged by \(z\mapsto-z\), so every odd coefficient of their difference is even and each even coefficient cancels.
Division by \(2z\) produces an integer polynomial in \(w=z^2\).
The leading moment one gives \(a=P/Q\) with \(P(0)=Q(0)=1\).
The relation \(a(1/w)=wa(w)\) then gives the stated reciprocity of \(B\).
At \(w_0=1/\tau\), \(1-w_0a(w_0)=(1-w_0)/2>0\), so \(B(w_0)=1/w_0\) is a finite nonzero value.
The denominator of \(B=(P-Q)/(Q-wP)\) equals one at zero, whereas the numerator vanishes there.
This gives a finite order \(p\ge1\).

At a nonzero disk pole of \(a\), division of numerator and denominator by \(a\) extends \(B\) with finite value \(-1/w\).
At a regular point, simultaneous cancellation at \(wa=1\) requires \(a=1\) and hence \(w=1\), outside the open disk.
Writing \(W=1/z\), the remaining pole condition is \(W=J(W+1/W)\) with \(|W|>1\).
For nonreal \(W\) the imaginary part of \(W+1/W\) is \((1-|W|^{-2})\operatorname{Im}W\), and the imaginary part of its Cauchy transform has opposite sign by positivity of the measure.
Thus \(W\) is real, and odd symmetry identifies its two signs in \(w\).
On \(y>2\), \(W(y)>1\) increases and \(J'(y)<0\) away from its poles.
If there is no positive exterior trace pole, \(J(2+)>J(y_0)=y_0/2>1\), giving exactly one crossing.
If there is a pole \(b>2\), its positive residue gives one crossing above \(b\).
In that case \(J(2+)>1\) would also force zeros of \(y-2J(y)\) in both complementary intervals, contrary to the exterior-root count by the converse just checked.
Hence \(J(2+)\le1\) and there is no crossing below the pole, even at equality at the endpoint.
At the crossing the derivative of \(W-J\) is strictly positive, \(1-wa=(W-J)/W\), and \(dy/dw\ne0\).
The resulting disk pole is simple, positive and unique.

### The new seed, the delay and the uniform gap

Dividing the integral numerator by \(w^p\) preserves integrality, and a primitive common divisor with the integral denominator must have constant term \(\pm1\).
The reduced expression \(S_1=A_1/Q_1=B/w^p\) can therefore retain \(Q_1(0)=1\).
Reciprocity and the finite nonzero value at zero give a finite nonzero value at infinity, hence equal degrees.
Reversal in \(A_1 A_1^*=Q_1 Q_1^*\) and coprimality give \(A_1=\varepsilon Q_1^*\) with \(\varepsilon^2=1\).
A circle zero of the real polynomial \(Q_1\) would give a common root with \(Q_1^*\) by complex conjugation.
Thus \(Q_1^*\) is monic integral with one simple exterior root, positive, and all its other roots strictly inside.
Its constant term is nonzero.
A proper monic integral factor omitting the exterior root would have constant coefficient of absolute value strictly between zero and one, proving irreducibility.
The conclusion also permits degree one.

At \(w_0\) the finite boundary-equation value of \(B\), coprimality and \(w_0\ne0\) give \(P_1^*(w_0)\ne0\) in the formula \(w_0^p\varepsilon P_1(w_0)/P_1^*(w_0)=1/w_0\).
This gives the claimed bracket with delay \(p+1\ge2\) and reciprocal root \(\tau\).
The new minimum differs from \(H\), since otherwise the delay-one and higher-delay equations at \(\tau\), divided by the nonzero \(H(\tau)\), would give \(\tau^{p+1}=\pm\tau\).
On the circle \(P_1\) is nonvanishing, so for \(v>1\) the leading summand \(v w^{p+1}P_1\) strictly dominates the reversal.
Rouché gives exactly one exterior root counting multiplicity, and local stability of zeros on compact exterior disks gives at most one at \(v=1\).
The exhibited \(\tau\) is therefore simple and is the complete multiplicative Mahler measure of this monic bracket.
The absolute higher-delay estimate applies regardless of the sign, delay, degree or norm of the new seed.

For the uniform conclusion the higher-power result covers \(k\ge3\), and the all-seed bound covers \(m\ge2\).
At delay one the opposite sign for a nonreciprocal square has measure larger than the seed and hence at least the square of the least Pisot number.
An integer squared seed gives either \(X^2-1\) or \(X^2-2\delta^2X+1\), and a reciprocal squared seed factors out of its bracket with a linear cyclotomic cofactor.
These cases and the positive lower bound on the \(j\ge2\) branch leave precisely the mass-one square treated above, giving a common absolute gap on the stated class.
The constructed representation concerns a nonreciprocal square and its nonlinear nonreciprocal Pisot base.
Even if the mass is read formally for a nonreciprocal nonlinear base with reciprocal square, its degree would be two and its minimum \(X^2-aX-1\) for an integer \(a\ge1\), for which \(j=2a\).
Thus that degeneracy supplies no additional mass-one case.

### The cubic example

Translation gives discriminant \(-23\) and neither possible integer root annihilates \(h\).
The real root exceeds two and the product of the complex conjugates is \(1/\delta\).
Expansion of \(-h(z)h(-z)\) gives \(H(z^2)\) as stated.
The trace transform is \(z/(z-1)^2=1/(y-2)\), so \(J(y)=y/(y^2-4)\) and \(a(w)=(1+w)/(1-w)^2\).
It follows that \(B(w)=w(3-w)/(1-3w)\), giving \(p=1\), \(P_1=X-3\) and \(\varepsilon=-1\).
The two complete brackets factor as \((X^2-1)(X^2-4X+1)\) and \((X+1)(X^2-4X+1)\), with sole exterior root \(2+\sqrt3\).
The example verifies the transfer for a quadratic output as well as the sign of the higher-delay associate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Pole count and higher delay](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complete-polynomial gap](../../claims/Yin_C_G0147_v81.md#gap) | All Pisot bases, \(k\ge2\), both signs, all positive delays and reduction to the squared mass-one branch. |
| [Finding](#finding) | [Interior pole](../../claims/Yin_C_G0147_v81.md#pole) | Integral even variable, direct and converse trace equations, removable poles, both real intervals and the unique simple crossing. |
| [Finding](#finding) | [Pisot minimum and higher delay](../../claims/Yin_C_G0147_v81.md#delay) | Exact order at zero, cancellation, reversal, coprimality and irreducibility, distinct seed, sign, multiplicity and equality of the complete measures. |
| [Finding](#finding) | [Explicit example](../../claims/Yin_C_G0147_v81.md#example) | Cubic base, squared minimum, trace and rational functions, integer induced seed and both complete factorizations. |
| [Finding](#finding) | [Prior completion and signs](../../claims/Yin_C_G0147_v76.md#completion) | Higher-power gap, delay-one signs, exterior-root count and reciprocal and integer exceptions. |
| [Finding](#finding) | [Uniform higher-delay bound](../../claims/Yin_C_G0345_v30.md#statement) | Multiplicative measure of the full associate for every Pisot minimum, every delay at least two and both signs. |
| [Finding](#finding) | [Positive trace](../../claims/Yin_C_G0147_v78.md#positive) | Positive finite trace measure, integer expansions and at most one positive pole above two. |
| [Finding](#finding) | [Square equation](../../claims/Yin_C_G0147_v80.md#equation) | Positive exterior outputs of any degree, symmetrized trace identity, reciprocal branches and denominator issues. |
| [Finding](#finding) | [Higher-mass bound](../../claims/Yin_C_G0147_v80.md#gap) | Explicit lower bound for \(t=\tau+\tau^{-1}-2\) at masses two and higher. |
