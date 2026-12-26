---
author: Yin
---

# Changing the lattice in the comparison by volume

<a id="question"></a>
## Can a different lattice restore the missing discriminant?

I asked a strategy delegate for Sheng Yin on 26 December 2026 UTC to test the original integral order near the largest possible polynomial root discriminant, under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common question](../tasks/Yin_T_G0002_v1.md#contract) and the [current allocation](../strategies/Yin_S_G0001.md#adaptive-allocation).
The delegate identified an existing exclusion and gave an index calculation for a replacement lattice.
I checked the calculation and give the comparison below as unreviewed exploration.

Let \(\alpha\) be a nontorsion algebraic integer of degree \(d\) with monic minimal polynomial \(P\).
Use natural logarithms and write
\[
  A=\mathbb Z[\alpha],\qquad \mu=m(P),\qquad
  \rho=|\operatorname{disc}P|^{1/d},\qquad D=d/\rho .
\]
The favorable cases of the [line sum estimate](../claims/Yin_C_G0345_v786.md#discriminant) and the [common progression estimates](../claims/Yin_C_G0345_v797.md#menus) use \(\rho\ge c_0d\) for fixed \(c_0>0\).
By [C219 v10](../claims/Yin_C_G0219_v10.md#bound) already \(D\to\infty\) whenever \(\mu\to0^+\).
So this test on the original order is settled.

<a id="records"></a>
## Size of the loss on strict records

The following is a direct substitution into [Mat96, (7)](../audits/literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula), under the nontorsion and degree assumptions of the source unit.
On [strict records](../claims/Yin_C_G0933_v35.md#records) all positive powers preserve the degree.
For large \(k\) choose \(k^2\) distinct primes \(p\asymp k^2\log k\), possible by [the interval count in C219 v9](../claims/Yin_C_G0219_v9.md#selection) with sufficiently large fixed initial multiplier.
With \(S=k^2,\ f=\sum\log p,\ g=\sum p\) that inequality rearranges to
\[
 \log D\ge\frac{2k f}{k^2+S}-\log(k+S)
          -\frac{2\mu(k+S)(k+g)}{k^2+S}
 \ge(2-o(1))k\log k-O(\mu k^4\log k).
\]
Here \(f=(2+o(1))k^2\log k\) and \(g=O(k^4\log k)\).
Taking \(k=\lfloor c\mu^{-1/3}\rfloor\) for sufficiently small absolute \(c>0\) gives
\[
              \log D\gg\mu^{-1/3}\log(1/\mu).
\]
This is a loss in the comparison with the polynomial discriminant.
Passing to the field discriminant can only increase the loss, by the square of the order index.

<a id="lattice"></a>
## The charge for one multiplication

Consider any full rank lattice \(L\subset\mathbb Q(\alpha)\), with discriminant the determinant of its trace pairing in an integral lattice basis.
Set \(\rho_L=|\operatorname{disc}L|^{1/d}\) and \(L_j=\sum_{i=0}^j\alpha^i L\).
All these lattices have finite index in their successive enlargements, since they are finitely generated with the same rational span.
Write \(q=[L_1:L]\).
For every \(j\ge1\) multiplication by \(\alpha\) induces a surjection
\[
       L_j/L_{j-1}\ \longrightarrow\ L_{j+1}/L_j ,
\]
since \(\alpha L_{j-1}\subseteq L_j\) and \(L_{j+1}=L_j+\alpha L_j\).
Hence \([AL:L]=[L_{d-1}:L]\le q^{d-1}\), using the monic relation of degree \(d\).
For \(0\ne x\in L\), one has \(xA\subseteq AL\).
Passing to a sublattice multiplies the absolute discriminant by the square of the index, by changing both bases in the pairing.
Multiplication by \(x\) on the field has determinant \(N(x)=N_{\mathbb Q(\alpha)/\mathbb Q}(x)\).
Thus, as in the [power-order comparison](../claims/Yin_C_G0904_v57.md#lattice),
\[
 \rho_L=\rho |N(x)|^{2/d}
              \left(\frac{[AL:L]}{[AL:xA]}\right)^{2/d}
       \le \frac dD\,|N(x)|^{2/d}q^{2-2/d}.
\]
For \(d\ge2\) and any positive integer \(q\), equality holds for \(L=\mathbb Z+qA,\ x=1\).
In the power basis all coordinates except the first are multiples of \(q\), so \([A:L]=q^{d-1}\) and adding \(\alpha L\) frees exactly the second coordinate, giving index \(q\).

Consequently \(\rho_L\ge c_0 d\) and \(|N(x)|^{1/d}=O(1)\) on shrinking strict records require
\(\log q\gg\mu^{-1/3}\log(1/\mu)\).
An \(\alpha\)-stable lattice containing such an \(x\) cannot work.
A proposal using a large index still needs a bound on the actual cost of the missing residue classes.
The index alone is neither a lower bound for the entropy of an arbitrary law nor an upper construction on a periodic group.
