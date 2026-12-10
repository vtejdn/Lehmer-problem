---
author: Yin
---

# Review of the Lehmer infimum for a signed quartic observation

At 2026-12-10T14:54 UTC the reviewer examined the first three sections submitted for \(G0922\), physical version 4, and the fixed interfaces for the quartic and denominator constructions.
At 2026-12-10T14:55 UTC the reviewer separately recomputed the fourth section's explicit example.
The mathematical text of the registered version was compared with the four reviewed sections and agreed in full.
The reviewer developed the earlier rational denominator-cost theorem in physical version 2, and did not develop this signed or higher-power encoding.
The submitted proof was supplied without a development discussion or an earlier finding about this encoding.

<a id="finding"></a>
## Positivity, the individual signed realizations and the bounds at every power

The signed affine infimum equals the absolute Lehmer infimum for each prescribed \(\eta>0\) and \(0<\theta\le1\).
For general fixed \(s\ge1\) the two bounds have coefficients \(1\) and \(2s-\lceil\theta s\rceil\).

On the unit circle \(z^{-2}P(z)=a(T)/p\) is real by reciprocity, hence its square is the squared boundary modulus.
The reduction of \(a\) is a nonzero linear polynomial, so \(a^s/p^s\) has exact reduced denominator \(p^s\).
The unrestricted result for one affine observation gives minimum \(-s\log p\).
Since this minimum is negative, a test attaining it must have nonzero coefficient of the observation.
For the angularly restricted test, the nonzero integer polynomial \(C=p^s U+a^sV\) has degree \(D\le\max(\deg U,\deg V)+2s\).
The initial and final coefficients of \(z^DC(T(z))\) are its nonzero leading coefficient in \(T\), and its logarithmic measure is the stated deficit.
Zero measure would therefore give a signed monic cyclotomic product whose reduction modulo \(p\) is nonzero.
At \(w\) of order \(N>2\), the reduced numerator contains \(\bar a(T)^s\) and has multiplicity at least \(s\).
Multiplying by \(z^D\) does not change this order at the nonzero residue.
A cyclotomic polynomial with a root of order \(N\) in characteristic \(p\) must have conductor \(p^h N\), and its reduction has the same multiplicity at each of the \(\varphi(N)\) residues of order \(N\).
Thus zero measure would require \(2D\ge s\varphi(N)\), whereas the strict budget gives \(2D<\theta s\varphi(N)\le s\varphi(N)\).
This also proves that every attained restricted deficit is positive when \(\Lambda=0\).

For the reciprocal irreducible seed of degree \(2g>2\), the monic trace polynomial \(S\) satisfies \(z^g S(T(z))=L(z)\), so \(m_T(S)=m(L)\).
The fixed prime argument uses nonconstant trace values and removes only finitely many primes for each bounded order, since \(L\) has no torsion roots.
It gives supporting primes \(p\) and \(\varphi(N)\) arbitrarily large on the same choices.
For the explicit lift, \(r\ne4\) and \((r-4)u\equiv2\bmod p\) has a nonzero solution that can simultaneously be chosen \(0\bmod4\) in \((-8p,-4p)\).
Then \(a(4)=-2\), \(v>0\), and the other trace zero \(4+\delta\) has \(p\delta^2+(8p+u)\delta=2\).
This gives \(0<m(P)\le(2/p)^{1/4}\), and the shift-Eisenstein test and the unique exterior root give irreducibility and full degree under every power.
Accordingly the large-prime angular constraint can be imposed together with the prescribed upper bound on the quartic measure.

Since \(\bar a\) is a nonzero scalar multiple of \(T-r\), division of \(\bar S\) followed by an integral lift gives \(S=aW+pE\), with \(\deg W\le g-1\) and \(\deg E\le g+1\).
Also \(\bar S\ne0\) ensures \(W\ne0\).
For \(s=1\) the test \(E+WX\) therefore has cleared numerator exactly \(S\), and its degrees stay bounded as \(\varphi(N)\) grows.
This realizes the measure of each stated seed individually.

For general \(s\), \(j=\lceil\theta s\rceil-1\) satisfies \(0\le j\le s-1\) and \(j<\theta s\), also when \(\theta s\) is an integer.
The trace of \(\Phi_N\) gives the monic polynomial \(J_N\) of degree \(\varphi(N)/2\) with \(m_T(J_N)=0\) and \(\bar J_N(r)=0\).
Apply the same division to each of \(2s-1-j\) copies of \(S\) and \(j\) copies of \(J_N\).
In the expansion of their product, a term with fewer than \(s\) factors \(a\) has at least \(s\) factors \(p\).
This partitions the terms into \(p^sU+a^sV\), with \(V\ne0\) since the whole product has nonzero reduction.
The summands in each individual representation \(F=aW_F+pE_F\) have degree at most \(\deg F+1\), giving the claimed bound on \(U,V\) after collection.
After adding \(2s\) the bound is at most
\[
      j\varphi(N)/2+(2s-1-j)g+4s-1 .
\]
The strict inequality \(j<\theta s\) leaves room for the fixed terms at every sufficiently large supporting prime.
The measure of the product is exactly \((2s-\lceil\theta s\rceil)m(L)\).

The strict nonreciprocal measure bound, the smaller reciprocal example, and the degree and endpoint reductions in the fixed source put the absolute infimum in the stated reciprocal class.
Taking infima gives the upper bound for every \(s\) and equality for \(s=1\).
If an integer polynomial attains the absolute positive infimum, additivity and nonnegativity of logarithmic measure force a positive-measure irreducible factor with the same measure.
Integer content, nonunit endpoints, degrees at most two and nonreciprocal minima all have strictly larger lower bounds than the available reciprocal benchmark.
Hence such a factor is an eligible signed seed, and the converse follows at once by clearing an attaining signed test.
The argument establishes equivalence of the two attainment questions and leaves open whether the absolute infimum is positive or attained.

For the example at \(p=167\), direct integer multiplication of the displayed \(a,V,U\) gives the coefficients of \(aV+167U\), in increasing order, as \((-1,12,-31,27,-9,1,0)\).
Using \(T=(z+1)^2/z\), the coefficients of the pullback \(z^5S(T)\) were independently recomputed by binomial expansion as \((1,1,0,-1,-1,-1,-1,-1,0,1,1)\).
These give the stated degree-ten polynomial exactly.
Modulo \(167\), the inverse of \(70\) is \(136\), giving trace \(41\), while its square is \(57\) and its 83rd power is \(-1\).
Since \(166=2\cdot83\) with \(83\) prime, this proves order \(166\) and \(\varphi(166)=82\).
The residues are \(S(41)=0\), \((41-4)u=2\), \(u=149\) and \(v+41u=0\) modulo \(167\).
One has \(u\equiv0\bmod4\), \(-8p<u<-4p\), \(a(4)=-2\), and the quartic numerator is \(167z^4-352z^3+368z^2-352z+167\).
Thus the fixed lift applies, including the two-adic irreducibility test.
The observed \(T\)-degree is six, giving the strict inequality \(8<41/5\).
After clearing the deficit is \(m(L)\), for any measure ceiling exceeding this particular quartic's measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed affine spectrum](../../claims/Yin_C_G0922_v4.md#spectrum) | Observation, unrestricted cost versus deficit, \(s,\eta,\theta\) quantifiers, equality of infima and scope. |
| [Finding](#finding) | [Positive cleared measure](../../claims/Yin_C_G0922_v4.md#positive) | Trace degree, cyclotomic multiplicity, strict angular budget and positivity. |
| [Finding](#finding) | [Product construction](../../claims/Yin_C_G0922_v4.md#product) | Exact signed seed, higher-power terms, trace factors, degree slack, constants and attainment equivalence. |
| [Finding](#finding) | [Prime 167 example](../../claims/Yin_C_G0922_v4.md#example) | Exact coefficient identity and trace pullback, modular inverse and order, lift conditions, quartic numerator, degree budget and realized individual measure. |
| [Finding](#finding) | [Unrestricted affine cost](../../claims/Yin_C_G0922_v2.md#cost) | Reduced constant denominator \(p^s\) and the affine minimum. |
| [Finding](#finding) | [Quartic input class](../../claims/Yin_C_G0916_v10.md#encoding) | Exact prime denominator, signed trace normalization, root pattern and full powers. |
| [Finding](#finding) | [Reduction at primitive residues](../../claims/Yin_C_G0916_v10.md#positivity) | Cyclotomic factor orders and equal multiplicities at all primitive residues. |
| [Finding](#finding) | [Supporting primes](../../claims/Yin_C_G0916_v10.md#primes) | Trace roots for arbitrarily large primes and exclusion of bounded orders. |
| [Finding](#finding) | [Explicit endpoint lift](../../claims/Yin_C_G0916_v10.md#endpoint) | Simultaneous real root conditions, irreducibility and quantitative quartic measure. |
| [Finding](#finding) | [Reciprocal infimum and trace factor](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | Exact seed class, strict nonreciprocal exclusion, and the degree, measure and residue of \(J_N\). |
