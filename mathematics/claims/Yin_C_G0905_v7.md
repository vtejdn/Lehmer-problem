---
author: Yin
---

# Simultaneously large signed arc counts from primitive cycle spectra

<a id="variance"></a>
## The variance of a powered primitive orbit

Let \(N>4\) be squarefree, \(p\mid N\) prime, and \(m=N/p\).
Write \(\sigma_b\) for the counting measure on the primitive \(b\)-th roots on the circle of turns and \([p]\) for multiplication by \(p\) on angles.
For any finite list of angles with measure \(\sigma\), write \(G_\sigma\) for the mean-zero version of the function \(t\mapsto \sigma([0,t))-t\sigma(\mathbb T)\).
Norms and inner products below use Haar probability.
Then
\[
 \left\|G_{[p]_*\sigma_N-\sigma_N}\right\|_2^2
 =\frac{p^2-1}{12}\prod_{q\mid m}2(1-1/q).
 \tag{1}
\]
Indeed the full inverse image of the primitive \(m\)-th roots consists of the primitive \(N\)-th and primitive \(m\)-th roots, while the direct image of \(\sigma_N\) has weight \(p-1\) on each primitive \(m\)-th root.
The centered primitive for the inverse image is \(G_{\sigma_m}(pt)\), since a full inverse image repeats the counting pattern once in each interval of length \(1/p\).
The centered function in (1) is therefore \(pG_{\sigma_m}(t)-G_{\sigma_m}(pt)\).

For a full \(b\)-th root grid the centered primitive is \(H(bt)\) almost everywhere, where \(H(t)=1/2-\{t\}\).
The inner product of \(H(ct)\) and \(H(et)\) is \(\gcd(c,e)^2/(12ce)\).
For example their Fourier series meet at multiples of \(\operatorname{lcm}(c,e)\), with coefficients \(1/(2\pi i j)\) at nonzero harmonic \(j\) of \(H\), giving the formula by Parseval.
Möbius inversion gives \(G_{\sigma_m}=\sum_{c\mid m}\mu(m/c)H(ct)\).
Squaring and using squarefreeness, the divisor contributions factor and each \(q\mid m\) contributes \(1+1-2/q\).
Replacing \(H(et)\) by \(H(pet)\) divides each inner product by \(p\), since \(p\nmid m\).
This yields \(\langle G_{\sigma_m}(t),G_{\sigma_m}(pt)\rangle=\|G_{\sigma_m}\|_2^2/p\) and proves (1).

<a id="realization"></a>
## Irreducible Salem polynomials interlacing the primitive spectrum

Fix a prime \(\ell\ge5\) with \(\ell\nmid N\) and put \(k=\omega(N)\), the number of distinct prime divisors of \(N\).
There exists a Salem minimum \(P\) of degree \(2+\varphi(N)\) with
\[
              m(P)=k\log2+O_\ell(1).
 \tag{2}
\]
Its powers all retain degree, and if \(\tau\) is the counting measure of its projected roots then
\[
  \left|\|G_{[p]_*\tau-\tau}\|_2
        -\sqrt{\frac{p^2-1}{12}\prod_{q\mid N/p}2(1-1/q)}\right|
         \le C(p+1) \quad(p\mid N)
 \tag{3}
\]
with an absolute \(C\), simultaneously on this same polynomial.

Use the [cycle resolvent construction](Yin_C_G0904_v236.md#blocks) on the \(N\)-cycle with shift \(Z\) and standard basis vector \(e_0\).
Put \(V_0(z)=\prod_{q\mid N}(1-z^{N/q})\), \(V(z)=(1-z^2)V_0(z)\), \(v=V(Z)e_0\), and \(y_w=w+w^{-1}\).
Exactly the primitive \(N\)-th roots survive in \(V\) on this cycle, since the factor for \(q\) tests the \(q\)-coordinate and \(N>4\).
The \(2^k\) signed monomials in \(V_0\) have distinct exponent residues modulo \(N\), as is seen one prime coordinate at a time.
Thus \(\|V_0(Z)e_0\|^2=2^k\) and \(\|v\|^2\le4\cdot2^k\).
Let \(B\) be the monic trace polynomial whose reciprocal lift is \(\Phi_N\), and form
\[
 G(T)=\frac1N\sum_{\operatorname{ord}(w)=N}\frac{|V(w)|^2}{T-y_w}
      =v^{\mathsf t}(TI-Z-Z^{-1})^{-1}v.
\]
All its residues are positive, their sum is \(\|v\|^2\), and \(BG\) has integral coefficients since the integral expansion at infinity of the resolvent has only these simple poles.
At the endpoints \(|G(\pm2)|\le4\cdot2^k\), since \(|1-w^2|^2=(2-y_w)(2+y_w)\), each remaining factor \(2\mp y_w\) is at most four, and \(N^{-1}\sum_{w^N=1}|V_0(w)|^2=2^k\).

For \(a\) equal to either of the consecutive multiples \(\ell(4\cdot2^k+4),\ell(4\cdot2^k+5)\), put
\[
 Q_a(T)=B(T)(T-a-\ell G(T)),\qquad
 P_a(z)=z^{1+\deg B}Q_a(z+z^{-1}).
\]
The rational factor is strictly increasing between its poles and takes all real values on each such interval, including both outer intervals.
It is negative at \(-2\) by the endpoint bound, and negative at two by positivity of \(G(2)\).
Consequently exactly one trace \(u\) exceeds two, the other traces lie in \((-2,2)\), and the traces strictly alternate with the poles starting and ending with a root of \(Q_a\).
The identity \(u-a=\ell G(u)\) gives \(a<u\le a+4\ell 2^k/(a-2)\), proving (2) for the exterior root of either lift.

The [cyclotomic exclusion by reduction](Yin_C_G0904_v236.md#salem) here uses the prime \(\ell\).
Modulo \(\ell\) the lift equals \((z^2+1)\Phi_N(z)\), with disjoint simple roots of respective orders \(4,N\).
Any cyclotomic divisor must have either of these prime-to-\(\ell\) orders.
An additional factor \(\ell^e\), \(e\ge1\), in its conductor would give reduction multiplicity \(\varphi(\ell^e)>1\), by the cyclotomic prime-power identity.
Thus the only candidates are \(\Phi_N,\Phi_4\).
The first is excluded by the nonzero residues at every pole, and the two choices of \(a\) differ by a multiple of \(z\Phi_N\) in their lifts, so at most one has the factor \(\Phi_4\).
Select the other choice.
The unique exterior root and its reciprocal belong to the same irreducible factor by the unit constant term, and all other factors would be cyclotomic by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001).
The selected lift is consequently an irreducible Salem polynomial, and uniqueness of the exterior conjugate and equality of fiber sizes give degree preservation for all positive powers.

There are \(\deg B\) compact roots of \(Q_a\), one to the left of each successive root of \(B\) and between it and the preceding root, with the first lying above \(-2\).
Each circle half therefore has alternating compact angles of the two lists, and the exterior pair of the chosen lift projects twice to zero.
This bounds \(\big|(\tau-\sigma_N)(I)-2\,|I|\big|\) by an absolute constant on every half-open arc \(I\), since cutting at zero and at half a turn leaves at most three intervals.
For \([p]_*(\tau-\sigma_N)\), pullback gives at most \(p\) times this bound on any arc.
Subtracting the original difference removes the common uniform term.
Centering the resulting initial-arc primitive costs at most a further factor two in the uniform bound.
The triangle inequality and (1) now prove (3).

<a id="cost"></a>
## The measure cost and the scope of the examples

Fix any finite nonempty set \(S\) of primes and choose \(\ell\ge5\) outside it.
For each sufficiently large \(k\) take \(N\) with \(k\) distinct prime factors, including \(S\) and avoiding \(\ell\), and let one extra prime tend to infinity while keeping \(k\) fixed.
The additional primes can all be chosen with reciprocal sum at most \(1/4\), so the products of \(1-1/q\) in (3) are bounded below in terms of \(S\) uniformly in \(k,N\).
For sufficiently large \(k\), the norms \(\|G_{[p]_*\tau-\tau}\|_2\) in (3) are then \(\asymp_S 2^{k/2}\) for every \(p\in S\).
The root-mean-square signed count over both arc parameters is \(\sqrt2\) times this norm by the [arc variance identity](Yin_C_G0911_v16.md#counts).
In particular an arbitrary prescribed lower bound \(K\ge1\) on that count at all \(p\in S\) is achieved throughout an unbounded-degree irreducible family with \(m(P)\le 2\log(2+K)+O_S(1)\).
The measure bound here depends on the required size \(K\).

There is a corresponding lower cost for any integer-vector construction on a squarefree \(N\)-cycle supported in Fourier space only at primitive frequencies.
In CRT coordinates every fiber sum of its vector along a single prime coordinate vanishes, since that coordinate average retains only frequencies trivial in the coordinate.
For each nonzero integer vector with this property on \(k\) coordinates, at least \(2^k\) entries are nonzero.
Indeed a nonzero fiber forces at least two nonzero slices in any selected coordinate, and each nonzero slice retains the fiber-sum conditions in the other coordinates, giving the claim by induction.
Its squared norm, equal to the total mass of the cycle resolvent, is therefore at least \(2^k\).
For an arrow \(T-a-cG(T)\) with \(c\ge1\), all its roots except the upper exterior trace lying strictly above \(-2\) requires \(a+2>-cG(-2)\ge c\|v\|^2/4\).
The upper exterior trace then satisfies \(u>a>c 2^k/4-2\).
Thus along this integer-vector construction increasing \(k\) forces a logarithmic Mahler cost of at least \(k\log2-O(1)\), of the same order and leading coefficient as (2).
The examples give large simultaneous arc counts relative to the total logarithmic measure while leaving a uniform bound on any one fixed measure interval open.

## Assessment history

### Decision primitive-cycle-arcs

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:30 |
| status | proved |
| reason | The primitive cycle calculation and the integral Salem realization establish the prescribed simultaneous variance and its measure cost for the fixed prime set. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Primitive-orbit variance](#variance) | Primitive-orbit variance. |
| argument | [Salem realization](#realization) | Salem realization. |
| argument | [Measure cost](#cost) | Measure cost. |
| dependency | [Cycle resolvent](Yin_C_G0904_v236.md#blocks) | Cycle resolvent. |
| dependency | [Cyclotomic exclusion by reduction](Yin_C_G0904_v236.md#salem) | Cyclotomic exclusion by reduction. |
| dependency | [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Kronecker's theorem. |
| dependency | [Arc variance identity](Yin_C_G0911_v16.md#counts) | Arc variance identity. |
| review | [Independent review of primitive cycle variances](../audits/reviews/Yin_R_G1240_v1.md#finding) | Independent review of primitive cycle variances. |

## Current assessment

[Selected decision](#decision-primitive-cycle-arcs)
