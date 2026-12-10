---
author: Yin
---

# Review of an integral family with a fourth-order limiting pole

At 2026-12-10T14:07 UTC the reviewer examined all three sections submitted for \(G0914\), physical version 11.
The reviewer had independently examined the earlier order restriction and endpoint models in physical version 9 and took no part in developing this new family.
The submitted proof and scope were supplied without an author explanation or prior conclusion about this construction.

<a id="finding"></a>
## Complete root counts, Salem inputs and the fourth-order limit

For each fixed integer \(a\ge7\), the construction works for all sufficiently large positive even \(N\).
It realizes a pole of order four in a limit of endpoint comparisons with genuine Salem inputs and fully cyclotomic outputs.

The reciprocal of \(q=1+(3-2a)z-3z^2+z^3\) is \(2z^2(z-a)-(z-1)^3\), giving (1) on expanding the definition of \(F_N\).
The odd-degree reciprocal \(q+z^Nq^*\) is divisible by \(z+1\) in \(\mathbb Z[z]\).
After removing \(z+1\) its quotient is reciprocal, and multiplying by \(z-1\) gives the monic antireciprocal \(Q_N\) of degree \(d=N+3\).
The exponents in \(P_N\) give the same degree and reciprocal orientation.
The product for \(F_N\) supplies the full cyclotomic factorization, with order five at one.
In the disk
\[
 U_N-U=\frac{z^N(p+z^2p^*)}{(1-z)^4(1-z^N)} .
\]
This proves convergence on compact subdisks and exact vanishing order \(N\) at zero.
Since \(p(1)=1-a\ne0\), the limiting pole has order four.

The winding number of \(p(e^{it})\) is one, and its argument derivative is bounded on the circle for fixed \(a\).
The cosine phase is strictly increasing for sufficiently large \(N\), with increment \((d-2)\pi\).
It counts \(d-2=N+1\) simple circle roots, including \(-1\) and excluding \(+1\) since \(P_N(1)=2(1-a)\).
The value \(P_N(a)=1-a^2<0\) supplies a real root larger than \(a\) and reciprocity supplies its inverse.
These exhaust degree \(d\), so the outside and inside roots are simple.

On the upper semicircle the numerator \((z-1)^3(z^N-1)\) in \(2-G\) has phase \(e^{idt/2}\) and signed amplitude \(16\sin^3(t/2)\sin(Nt/2)\).
At a cosine zero \(L=(j+1/2)\pi\), the sine factor is \((-1)^j\cos(\varphi-3t/2)\).
The latter cosine is negative since \(\cos(3t/2)/\cos(t/2)\le1<a\).
The derivative of \(\cos L\) is \((-1)^{j+1}L'\) there.
Multiplying the residue in \(t\) by \(dy/dt=-2\sin t\) gives exactly the stated positive residue, with coefficient \(-16\) before the negative cosine.
This also verifies that none of the \(N/2\) nonreal pairs is a removable pole.
At \(r_P\) the derivative of the monic polynomial is positive at its largest simple root, while \(F_N(r_P)>0\) and \(dy/dz>0\), yielding the negative exterior residue.

At \(-1\), \(P_N'(-1)=(a+1)N+a+3\) and \(F_N'(-1)=-16N\), giving \(G(0)=2-8N/((a+1)N+a+3)>0\).
In the quotient \(Q_N/(z-1)\) divided by \(P_N/(z+1)\), this value implies \(Q_N(-1)\ne0\).
At \(+1\), \(G(4)=2\) and \(P_N(1)\ne0\).
From zero to the left side of the first compact pole the endpoint values have opposite signs.
Across each gap between compact poles the signs also change, from positive infinity to negative infinity.
There are consequently \(N/2\) distinct compact zeros in those intervals.
Above the exterior pole the limit is negative infinity from the right and \(G(\infty)=1\), giving one more distinct zero.
The numerator and denominator after reciprocal reduction each have \(y\)-degree \(N/2+1\), since removing the two opposite endpoint factors leaves monic reciprocal polynomials of \(z\)-degree \(N+2\).
Thus the zeros counted are all simple and exhaust the numerator.
Together with \(Q_N\)'s simple zero at \(+1\), the resulting circle roots alternate with those of \(P_N\) on both semicircles, and the lifted exterior root exceeds \(r_P\).
This count excludes common zeros, further real pairs, nonreal exterior roots and extra multiplicities.

The sign at \(a\) and eventual positivity at each fixed \(a+\epsilon\) show that \(r_P\) tends to \(a\) from above.
On \(|z|=1\) the absolute size of the isolated linear coefficient of \(q\) is \(2a-3>5\), which exceeds the sum of the other three coefficient magnitudes.
Rouché's theorem gives one open-disk zero and no circle zero.
The reversed monic cubic \(q^*\) is irreducible since \(q(1)=2-2a\) and \(q(-1)=2a-6\) are nonzero and its only possible rational roots are \(\pm1\).
The polynomial \(q\) itself is irreducible by the same test.
The sign \(q^*(a)=-(a-1)^3<0\) places its sole exterior root \(\beta\) above \(a\), giving a Pisot number.
The signs of \(q+z^Nq^*\) at fixed points on either side of this simple root with \(z>1\) give \(r_Q\to\beta\) by uniqueness of the exterior root of \(Q_N\).

Subtracting the equations for a hypothetical common exterior root at two different \(N\)'s forces both \(p,p^*\), or respectively \(q,q^*\), to vanish there.
The first two polynomials have distinct roots and the latter pair are distinct irreducible cubics.
Thus within either family the exterior roots are pairwise distinct.
Their houses are bounded since the exterior roots converge and all other roots have modulus at most one.
The usual coefficient bound leaves only finitely many monic integral minimal polynomials of bounded degree and bounded house.
This gives divergence of both degrees along the entire sequence.
The constant coefficient of each minimum is a unit because it divides the unit constant coefficient of the complete polynomial in \(\mathbb Z[z]\).
The modulus product forces the reciprocal interior root to be a conjugate, and degree greater than two then supplies circle conjugates, proving the Salem assertion for both inputs.
Realization along comparisons with a cyclotomic output leaves the corresponding existence question for genuine Salem outputs tending to one open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Integral endpoint family](../../claims/Yin_C_G0914_v11.md#fourth) | Both polynomial identities, monicity, opposite reciprocity, full cyclotomic factorization, locally uniform limit and exact prefix length. |
| [Finding](#finding) | [Alternation and exterior order](../../claims/Yin_C_G0914_v11.md#alternation) | Phase count, positive compact and negative exterior residues, both endpoints, upper-semicircle zero count, trace degrees, simple roots and coprimality. |
| [Finding](#finding) | [Limits and Salem degrees](../../claims/Yin_C_G0914_v11.md#salem-inputs) | Cubic reversal and Pisot limit, nonrepetition, divergence of both degrees and the conjugate count for the Salem inputs. |
| [Finding](#finding) | [Earlier conditional contact order](../../claims/Yin_C_G0914_v9.md#contact) | Interpretation of four as an allowed order for bounded-input limits of genuine outputs. |
