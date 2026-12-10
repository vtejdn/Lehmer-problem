---
author: Yin
---

# Exact signed encoding by quartics at a prescribed denominator prime

<a id="criterion"></a>
## A finite local test for the seed

Fix a prime \(p\) and a monic irreducible reciprocal integer unit \(L\) of degree \(d=2g>2\) and positive logarithmic Mahler measure.
Write \(T=2+z+z^{-1}\) and \(L(z)=z^g S(T)\), with \(S\in\mathbb Z[T]\) monic of degree \(g\).
The [trace representation](Yin_C_G0916_v10.md#primes) gives \(m_T(S)=m(L)\), where \(m_T(C)=m(C(T(z)))\).
The polynomial \(S\) is irreducible, as an integral factorization would pull back to one of \(L\), and it has no torsion trace among its roots.
In particular \(S(4)\ne0\), and all roots of \(S\) are irrational and simple in characteristic zero.

For precision \(e\ge1\) put \(q=p^e\) and consider the single signed observation
\[
       P(z)=z^2a(T)/q,\qquad X=z^{-2}P=a(T)/q,\qquad
       a(T)=qT^2+uT+v,\quad u,v\in\mathbb Z,\quad p\nmid u .
\]
Write \(r_e=-v/u\bmod q\).
The deficit of a nonzero affine test \(U+VX\) with \(U,V\in\mathbb Z[T]\), \(V\ne0\), is \(m_T(C)\) for \(C=qU+aV\).
Indeed the unrestricted minimum of the logarithmic integral is \(-\log q\) by the [reduced denominator formula](Yin_C_G0922_v2.md#cost).
For a monic polynomial \(C\) of degree \(D\), an affine representation exists exactly when \(C(r_e)=0\bmod q\).
This follows by monic division since \(a=u(T-r_e)\bmod q\).
In that case \(D\ge1\), the unique residue of \(V\) has degree \(D-1\) and leading coefficient \(u^{-1}\bmod q\), and it has an integral lift of that degree.
For any lift, \(\deg (aV)\ge D+1\) and \(U=(C-aV)/q\), so the minimum of \(\max(\deg U,\deg V)+2\) is exactly \(D+3\).
The same statements hold up to an overall sign.

The seed \(S\) is itself representable for unbounded \(e\) if and only if \(S\) has a root in \(\mathbb Z_p\).
Necessity follows by taking a convergent subsequence of representatives of \(r_e\) in the compact set \(\mathbb Z_p\) and passing to the limit in \(S(r_e)=0\bmod p^e\).
Sufficiency holds even when every root of \(S\bmod p\) is multiple, and every sufficiently large \(e\) then has the quartic described below.
This criterion has a single finite test.
With \(b_0=v_p(\operatorname{disc}S)\), a root in \(\mathbb Z_p\) exists exactly when \(S\) has a root modulo \(p^{2b_0+1}\).
Indeed integer polynomial multiples of \(S\) and \(S'\) sum to their resultant, which equals the discriminant up to sign by monicity.
Thus \(v_p S(t)>2b_0\) implies \(v_p S'(t)\le b_0\), and the Newton form of Hensel's lemma, \(v_p S(t)>2v_p S'(t)\), gives a root.
For this form of the lemma, the Newton correction has valuation \(v_p S(t)-v_p S'(t)>v_p S'(t)\), so Taylor expansion preserves the derivative valuation and at least doubles the excess \(v_p S(t)-2v_p S'(t)\) after a correction.
The iterates converge in \(\mathbb Z_p\).

<a id="quartic"></a>
## Quartic inputs of optimal real precision at every sufficient depth

Fix a local root \(\sigma\in\mathbb Z_p\) and put \(h=v_p(\sigma-4)<\infty\).
Take \(\ell=2\) for odd \(p\), and \(\ell=3\) for \(p=2\), and put \(c=\ell p^h\).
For each \(e>h\) impose
\[
      (\sigma-4)u=c\bmod q,\qquad u=-8q\bmod\ell,\qquad
      -15q/2\le u\le-9q/2,\qquad v=-16q-4u-c .
\]
The first congruence gives a unit class modulo \(p^{e-h}\), and the combined class has step \(\ell p^{e-h}\le3q\).
The closed interval therefore contains a representative.
Now \(r_e=\sigma\bmod q\), \(a(4)=-c\), \(v\ge2q-c>0\) for large \(e\), and \(q/2\le 8q+u\le7q/2\).
Consequently \(a\) has one simple root in \((0,4)\) and another at \(4+\delta\), with \(q\delta^2+(8q+u)\delta=c\).
In particular \(\delta\asymp_{p,\sigma}q^{-1}\), and the exterior radius \(e^\mu\) satisfies \(2(\cosh\mu-1)=\delta\).
This gives \(m(P)=\mu\asymp_{p,\sigma}q^{-1/2}\).
For any quartic of this real root pattern with the same denominator, \(1\le |a(4)|=q(4-x)\delta<4q\delta\), where \(x\in(0,4)\) is its other trace root.
It follows that \(\mu\ge\operatorname{arcosh}(1+1/(8q))\), proving optimality of the exponent.

The numerator \(z^2a(T)\) has leading coefficient \(q\) and next coefficient \(4q+u\) prime to \(p\), so its content is one and the denominator is exact.
Modulo \(\ell\) it equals \(qz^2(T-4)^2=q(z-1)^4\), and its value at one is \(-c\) of exact \(\ell\)-adic valuation one.
Translation by one is Eisenstein at \(\ell\).
The input is therefore irreducible, with one simple positive exterior root, its inverse and two simple circle roots.
The exterior root is alone in its power fiber for every positive power, and transitivity of the conjugates gives the same singleton fiber for every root.
The affine identity for \(S\) now has the same degrees \(g-1,g+1\) for \(V,U\) at every sufficiently large \(e\).
Every prescribed positive upper bound on \(m(P)\) holds eventually.
This retains degree four in the input even as the seed degree varies, subject to the local criterion, whereas the [fixed-prime encoding for arbitrary seeds](Yin_C_G0916_v11.md#fixed-prime) allows the input degree to grow.

<a id="cutoff"></a>
## The first degree admitting a zero deficit

For any \(r_e\) define \(h_e(r_e)\) to be the smallest trace degree of a monic integer polynomial \(K\) with \(m_T(K)=0\) and \(K(r_e)=0\bmod q\).
Every zero-measure integer numerator is monic up to sign by Kronecker's theorem on its centered pullback, so \(h_e+3\) is precisely the first possible angular charge for an affine test of zero deficit.
A monic numerator of degree strictly below \(h_e\) is therefore separated from zero measure.

For \(r_e=\sigma\bmod q\) as above one has
\[
          \frac{\log q}{d\log 2+m(L)}\ \le\ h_e(r_e)\ \ll_p e .
\]
For the lower bound, \(K(\sigma)\in q\mathbb Z_p\) and every root of the monic \(S\) is \(p\)-adically integral.
Consequently the nonzero integer \(\operatorname{Res}(S,K)\) is divisible by \(q\).
The resultant is nonzero since \(S\) has no torsion trace and the zeros of \(z^D K(T(z))\), \(D=\deg K\), are all torsion.
The centered trace pullback and \(\prod_{L(\alpha)=0}\alpha=1\) give \(\operatorname{Res}(L,z^D K(T))=\operatorname{Res}(S,K)^2\).
In particular the absolute value of this resultant is at least \(q^2\).
Each of its \(2D\) factors per root \(\alpha\) is bounded by \(2\max(1,|\alpha|)\), giving the displayed lower bound.

For the upper bound choose a monic zero-measure trace \(J\) with \(J(r_e)=0\bmod p\) and \(\deg J\le c_p=\max(1,(p+1)/2)\).
If the residue is \(0\) or \(4\), take \(T\) or \(T-4\), respectively.
Otherwise either root \(w\) of \(w+w^{-1}=r_e-2\bmod p\) has order \(N>2\) dividing \(p-1\) or \(p+1\).
The [trace of \(\Phi_N\)](Yin_C_G0922_v5.md#midpoint) then gives \(J\) of degree \(\varphi(N)/2\).
In all cases \(J^e\) is feasible.
In particular, in the positive branch the fixed charge \(g+3\) of the seed lies below every prescribed positive fraction of the first zero charge for all large \(e\).

<a id="obstruction"></a>
## All cyclotomic corrections and all dilations when the local root is absent

Suppose now that \(S\) has no root in \(\mathbb Z_p\).
The finite integer \(b=\max_{t\in\mathbb Z_p}v_p S(t)\) is at most \(2b_0\) by the finite test above and can be computed from its residues.
Allow any \(e\), any quartic residue \(r_e\), any dilation \(M\ge1\), either sign in \(L(\pm z^M)\), and any monic cyclotomic correction.
If the corrected pullback is a cleared trace numerator of degree \(D\), then
\[
                        D\ \ge\ h_e(r_e)+gM-c_p b .
\]
Indeed the centered dilated seed is, up to sign, \(S_M(T)=S(2\pm D_M(T-2))\) of degree \(gM\), where \(D_M(w+w^{-1})=w^M+w^{-M}\).
The remaining cyclotomic product is reciprocal of even degree with constant one because the whole pullback and the dilated seed have these properties after normalizing signs.
Centering therefore gives an integral trace polynomial \(K\) of degree \(D-gM\), monic up to sign, with \(m_T(K)=0\).
For any integral representative \(t\) of \(r_e\), \(v_p S_M(t)\le b\).
The cleared identity gives \(v_p K(t)\ge e-b\).
The monic trace \(J\) chosen from the residue of \(t\bmod p\) in the previous section makes \(KJ^b\) a zero-measure trace divisible by \(p^e\) upon evaluation at \(t\), after normalization of sign.
Its degree gives the inequality.
Thus if \(h_e\to\infty\), no such one-seed realization can occupy a fixed fraction strictly below the zero threshold, even when \(M\), the cyclotomic factors and their multiplicities vary with \(e\).
Together with the construction this characterizes the seeds admitting such a relative saving at the prescribed prime along a sequence of increasing zero thresholds.

For example [Lehmer's degree-ten seed](Yin_C_G0922_v4.md#example) has \(S=T^5-9T^4+27T^3-31T^2+12T-1\).
Here \(S(0)=S(1)=-1\), so at \(p=2\) one has \(b=0\) and the cyclotomic correction by itself already clears whenever the corrected seed clears.
At \(p=3\) one has \(S(2)=3\) and \(S'(2)=4\), giving a simple local root.
For this same seed every sufficiently large exponent at three thus gives a quartic with exact signed deficit \(m(L)\), \(\deg U=6\), \(\deg V=4\) and charge eight.
The local criterion concerns fixed seeds and fixed primes and does not assert that their restricted infimum is the absolute Lehmer infimum.

## Assessment history

### Decision local-quartic-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:49 |
| status | proved |
| reason | Local trace roots characterize the fixed-prime quartic realizations with a strict saving in the cyclotomic threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite local criterion](#criterion) | Finite local criterion. |
| argument | [Quartic realization](#quartic) | Quartic realization. |
| argument | [Zero threshold](#cutoff) | Zero threshold. |
| argument | [One-seed obstruction](#obstruction) | One-seed obstruction. |
| dependency | [Integral trace representation](Yin_C_G0916_v10.md#primes) | Integral trace representation. |
| dependency | [Reduced denominator cost](Yin_C_G0922_v2.md#cost) | Reduced denominator cost. |
| dependency | [Growing-degree fixed-prime family](Yin_C_G0916_v11.md#fixed-prime) | Growing-degree fixed-prime family. |
| dependency | [Cyclotomic trace](Yin_C_G0922_v5.md#midpoint) | Cyclotomic trace. |
| dependency | [Lehmer trace](Yin_C_G0922_v4.md#example) | Lehmer trace. |
| review | [Independent review of the fixed-prime quartic criterion](../audits/reviews/Yin_R_G1218_v1.md#finding) | Independent review of the fixed-prime quartic criterion. |

## Current assessment

[Selected decision](#decision-local-quartic-criterion)
