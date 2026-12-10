---
author: Yin
---

# Review of the bounded-norm inverse test at one conductor

At 2026-12-10T22:49 UTC I checked all six sections of the final G0147 version 61 candidate.
I received the finished text, its scope and its directly cited materials, without a development summary, a previous verdict or discussion of its proof.
I did not develop its inverse theorem, Gaussian factor and coefficient bounds, or multiplier estimates.
I had separately investigated lower bounds for the same dyadic rate and used the earlier single-conductor comparison in other work.
Here I checked the candidate's Gaussian inner-function argument and the rest of its proof from the fixed inputs.

<a id="finding"></a>
## The inverse uses both caps, and exact minimizers have quadratic logarithmic norm cost

I checked \(W\in\mathbb Z[i][X]\) by writing it as \(F+(1+i)(G-F)/2\), and obtained \(T=W\overline W=(F^2+G^2)/2\) with no unit-circle zero by the common real phase.
In the integral power basis the discrete Parseval identity gives the mean of \(|wv|^2\) as \(\|wv\|_2^2\), with the phase identity valid for either image of \(i\).
This agrees with the determinant minimum before either cap is imposed.

If \(P\mid W\) is monic Gaussian irreducible, its coefficient ideal and its two endpoint ideals are the unit ideal.
Reciprocating \(W\) leaves \(W\) fixed, whereas conjugating interchanges it with the coprime factor \(\overline W\).
Thus \(P^\dagger\) cannot be associated to \(P\), and the equal-endpoint and equal-ideal row of Schinzel's result gives \(m(P)\ge\log((1+\sqrt{17})/4)\) after averaging the two identical exterior products.
The distinct conjugate factors \(P,\bar P\) have monic rational product and both divide every rational polynomial annihilating a root of \(P\); this gives the rational factor floor with the extra factor two, including when several such factors occur with multiplicity.
For the improved whole-pencil floor the ordinary reciprocity of \(W\) gives \(|W|=|\overline W|\) on the circle, so the same zero-free outer denominator works for both functions.
Their values at zero are both \(c=\exp(-m(W))\), and \(W-\overline W=i(G-F)\) has a first nonzero coefficient of modulus at least \(2^k\).
In the quotient by \(\overline W\), whose constant coefficient is one, this first coefficient survives exactly.
Averaging the \(j\) rotations of a disk map before passing to \(z^j\) gives \(|f_j|\le1-c^2\) by Schwarz–Pick; this also holds for the second map.
It follows that \(2^kc\le2(1-c^2)\), equivalently \(\sinh m(W)\ge2^{k-2}\), with the stated golden-ratio floor at \(k=1\).

For the inverse implication, integral coordinates of \(wv\) have total absolute value at most their squared Euclidean norm.
Folding by \(X^{n/2}=i\) and rotating after its widest gap produces a nonzero Gaussian representative of degree at most \(m-m/s\) and unchanged folded length, where \(m=n/2\).
The congruence modulo \(X^m-i\) lifts with an integral Gaussian quotient by monicity.
At a root \(\alpha\) of \(W\), a first nonzero local coefficient of \(Y\) below the required multiplicity would be an integral nonzero multiple of \(\alpha^m-i\).
Its log norm costs at most \((1-1/s)meh+e\log L_0+e\nu\log(2m)\) by the binomial coefficient derivative bound at all embeddings, with \(e\nu\le2d\).
The reverse norm bound follows by extracting expanding moduli at every embedding, subtracting only the sum of the reciprocal-distance logarithms.
For its uniform form the squarefree rational reciprocal divisor \(J\) of \(T\) pairs each exterior \(\beta\) with \(1/\bar\beta\).
In the two Vandermonde rows the difference divided by their root difference has Euclidean norm at most \(t^{3/2}|\beta|^{t-1}\), and the retained interior row has norm at most \(\sqrt t\).
The integer discriminant bounds their total determinant below by one, giving the claimed \(O(t(\log(2t)+m(J)))\) logarithmic distance cost, including both members of each pair.
Each conjugate is counted at most twice in \(\mathbb Q(i,\alpha)\), and \(m(J)\le m(T)=O_{M,B}(1)\) follows from the one-order comparison and the cost cap.
Since \(eh\) exceeds the fixed rational factor floor and \(s\le L_0\), the resulting savings \(meh/s\) dominates both \(O(d\log(3d))\) and the derivative error at the stated threshold.
The argument works at every still larger \(m\) by monotonicity, covering an arbitrary diverging prefactor.
Monic division gives \(W\mid Y\) with all multiplicities, so conjugation supplies the integral multiple \(Y\bar Y\) of length at most \(L_0^2\).

In the other direction a shortest-degree multiple of length at most \(L\) has both endpoints nonzero and a gap of width at least \(b/(L-1)\); if it exists here its length is at least two.
At the Taylor multiplicity of each root the Euler derivatives of both halves of the relation have lengths at most \(Lb^j\).
If the high half is nonzero at that root, the exterior embeddings save a factor \(|\gamma|^g\), whereas all other embeddings cost at most \(Lb^j\).
If no high half survives at any required derivative, the nonempty low half is itself a shorter multiple by the triangular derivative identities at nonzero roots.
Using \((j+1)\deg P_\alpha\le2d\) in the surviving case proves \(b=O_L(d\log(3d))\); the chosen high order hence avoids a zero of this multiple.
At that order \(v=(H/W)(\zeta)\) is integral, its normalized norm is between one and \(L\), and Parseval bounds the cost by \(\sqrt2 L\).
For fixed input the same two norm arguments give their individual eventually-all-orders versions.

For the distortion estimate I obtained \(\operatorname{Tr}(x)/n=B_n(v)^2\kappa(v)/2\) and \(|Nx|^{1/n}=S^{2/n}\kappa(v)\).
The first is an integer since only the constant power-basis coordinate contributes to the trace divided by \(n\).
Unless the archimedean moduli are equal, the norm of \(x-\operatorname{Tr}(x)/n\) is a nonzero integer, so the absolute mean deviation is at least one.
The two-class entropy estimate gives twice the square of total variation, hence \(2\log(B_n(v)/C)\ge1/(2t^2)\), with the displayed constant after substituting \(t\).
Primitivity removes every balanced odd valuation by unramifiedness, and at two leaves an exponent below \(n\).
For a signed cyclotomic product, after cancellations its odd divisors arise only from indices \(q\ell^j\); the derivative quotient at order \(q\) contributes exactly one uniform \(\ell\)-valuation.
An odd prime of \(w\) exists by the earlier nontrivial asymmetric ideal, and \(T\bmod\ell\) vanishes at some but not all primitive roots since it has degree \(2d<n\).
This prevents equality for balanced multipliers and establishes the claimed strict distortion.

Finally an exact minimizer requires \(w\bar wH_v\) to be an ordinary positive integer, forcing its primitive direction to equal \(D_0/(w\bar w)\).
If this element were integrally divisible by a larger integer, multiplying its quotient by \(w\bar w\) would give a smaller positive rational integer in the contracted ideal.
At each odd prime the number of primitive residue roots of \(T\) equals the sum of residue degrees of the prime ideals on which \(w\bar w\) vanishes and is at most \(2d\).
Their individual exponents are at most \(v_\ell(D_0)\), proving \(2\log S_{\rm odd}\le2d\log D_0\).
For primitive \(V\), reduction does not kill \(V\), so the remaining \(n-2d\) distinct primitive roots give the stated lower degree bounds using \(VV^*\), or \(V\) in the reciprocal case.
At fixed \(F\), \(\log S/n\to L_F>0\) and the dyadic exponent stays fixed; thus \(D_0\ge S_{\rm odd}^{1/d}\) and \(D_0\le S^2\) give \(\log\kappa(v)=\Theta_F(n)\).
For integral \(v\), \(D_n(v)^2\ge\kappa(v)\), while \(S/w\) is integral and attains the exact minimum with normalized norm \(S^{1-1/n}\).
This establishes the two-sided \(\Theta_F(n^2)\) log norm cost and distinguishes it from mere bounded cost at a fixed input.
I found no mathematical gap in the six sections and the indicated fixed and uniform ranges.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single order](../../claims/Yin_C_G0147_v61.md#inverse) | Integral pencil normalization, both caps and constants, uniform \(d\log d\) order and fixed-input all-large-order scope. |
| [Finding](#finding) | [Factor and pencil floors](../../claims/Yin_C_G0147_v61.md#factors) | CM hypotheses, rational conjugate pairing, outer polynomial, common initial coefficient and inverse hyperbolic sine floor. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0147_v61.md#lifting) | Circular gap, full Gaussian congruence, discriminant rows, repeated-root derivative norm and uniform saving. |
| [Finding](#finding) | [Shortening](../../claims/Yin_C_G0147_v61.md#short) | Minimal-degree relation, surviving derivative, uniform degree, nonvanishing evaluation and the two forward caps. |
| [Finding](#finding) | [Distortion](../../claims/Yin_C_G0147_v61.md#distortion) | Trace normalization, entropy constant, primitivity, signed cyclotomic values and strict loss. |
| [Finding](#finding) | [Exact norm cost](../../claims/Yin_C_G0147_v61.md#exact) | Contracted ideal generator, residue degrees, multiplier degree, fixed-input quadratic norm cost and attaining direction. |
| [Finding](#finding) | [Gaussian coefficient comparison](../../claims/Yin_C_G0147_v56.md#gram) | Frobenius integrality, same phase, determinant and signed Haar comparison. |
| [Finding](#finding) | [Negacyclic minimization](../../claims/Yin_C_G0147_v56.md#multiplier) | Full power-basis Parseval and the uncapped minimum. |
| [Finding](#finding) | [Odd ideal](../../claims/Yin_C_G0147_v56.md#ideals) | Existence of a contributing odd prime for \(n>4d\). |
| [Finding](#finding) | [Cyclotomic multiplier](../../claims/Yin_C_G0147_v57.md#multiplier) | Nonvanishing and bounded cost for sparse complete parents. |
| [Finding](#finding) | [Dyadic valuation](../../claims/Yin_C_G0147_v58.md#budget) | Fixed exponent in the whole norm and oddness of the asymmetric factor. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0147_v58.md#limit) | \(m(W)=L_F\) and positive limiting exponential norm growth at each fixed input. |
| [Finding](#finding) | [Minimum-length relation](../../claims/Yin_C_G0345_v204.md#statement) | Meaning of a nonzero integer multiple with bounded coefficient length. |
| [Finding](#finding) | [Consecutive gap](../../claims/Yin_C_G0345_v204.md#orders) | Norm argument for separated pieces, extended here to all factors and multiplicities. |
| [Finding](#finding) | [Schinzel's CM estimate](../literature/Sch73/Yin_U001.md#theorem-2) | Conjugate reciprocal, equal absolute endpoints and matching unit content ideals, including the embedding normalization. |
| [Finding](#finding) | [Bounded holomorphic products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | First discrepant coefficient method; the rotation-average coefficient estimate is verified directly here. |
