---
author: Yin
---

<a id="ms12b-u002"></a>
# The four types of interlacing representations of Salem numbers

The relevant passages are §§2.2–2.5, 3.1–3.2, 5.1, 7.2 and 9.3 of McKee and Smyth.
I checked the definitions and hypotheses in the [published article](https://doi.org/10.4153/CJM-2011-051-2) against the [retained arXiv v2 edition](readme.md).
The published Theorems 7.3 and 9.2 occur on pages 363 and 365, respectively, and the preprint gives them on pages 16–17 and 18.

For the four types in Theorem 7.3 the coprime integer polynomials \(P,Q\) are **both monic**.
They have the same degree and opposite reciprocity signs.
In CC their simple circle roots alternate.
In CS the denominator \(P\) has a positive reciprocal pair off the circle, while the antireciprocal \(Q\) has both real endpoints as roots.
The circle roots alternate away from \(1\), where \(Q\) may have multiplicity three.
In SS each input has a simple real root greater than one and its inverse, and the remaining simple roots alternate on the whole circle.
In SS type 1 the larger expanding root belongs to \(P\), and in type 2 it belongs to \(Q\).
Theorem 7.3 requires the nonzero solutions of \(Q/((z-1)P)=2/(z+1)\) to consist of the Salem number, its conjugates and possible roots of unity.
It assigns at least one type to every Salem number.
Theorem 9.2 treats a smallest Salem number under the assumption that it exists.
The closing observation in §9.3 of the published version specifically refers to equation (7.3).
Neither classical statement supplies a degree-uniform lower bound above one for the first three types.

In the real coordinate \(x=\sqrt z+1/\sqrt z\), the odd quotient \(h(x)=\sqrt z\,Q(z)/((z-1)P(z))\) has simple real poles.
For SS type 2, §2.5 and the proof of Lemma 2.1(b) locate the negative residues precisely at the two poles outside \([-2,2]\), with positive residues at all the compact poles. [Retained edition, pp. 5–6](../../../literature/pdf/MS12b.pdf#page=5)
For clarity, passing to \(y=x^2\) in \(xh(x)\) pairs the equal residues \(\lambda\) at \(\pm b\), \(b>0\).
Their contribution is \(2\lambda y/(y-b^2)\), with residue \(2b^2\lambda\) in \(y\).
A pole of \(h\) at zero contributes only its residue as a constant.
Thus there is just one exterior pole with negative residue after this change of variable.
Proposition 9.1 uses the signs of a Pisot polynomial and its reciprocal to locate a real conjugate in \((1/\tau,1)\) for the plus equation (7.1) when \(\tau\) is below the plastic number. [Retained edition, p. 18](../../../literature/pdf/MS12b.pdf#page=18)

The one-pair constructions in Theorems 3.1, 5.1 and 5.2 instead use \(Q/((z-1)P)=1+1/z\) and require only \(P\) to be monic.
For CC the real quotient must have right limit greater than \(2\) at \(2\), and for CS there is no additional endpoint test.
Theorem 5.2 uses the right limit of \(Q/((z-1)P)\) at \(1\) less than \(2\), permitting equality in SS type 1.
Theorem 3.2 uses two CC pairs, both denominators monic, with the respective endpoint tests of parts (i) and (ii).
In the variable \(x=\sqrt z+1/\sqrt z\), §2.5 expresses each CC quotient as \(r_i=q_i/p_i\) with positive simple-pole residues.
The product equations become \((x-r_1)(x-r_2)=1\) and \(r_1r_2=1\), respectively.
The paper's conclusions in these constructions include a reciprocal quadratic Pisot output as an alternative to a Salem output.
For a Pisot minimal polynomial \(f\), Theorem 6.3 gives interlacing for the consecutive quotients \((z-1)P_k/P_{k+1}\) at every \(k\ge1\), with \(P_k=(z^k f-f^*)/(z-1)\).
In the proof, \(f^*(\theta)>0\) at the Pisot root gives an exterior root of each \(P_k\) above \(\theta\), with the compact roots accounted for by the winding count. [Preprint, p. 14](../../../literature/pdf/MS12b.pdf#page=14)
In the all-circle case a double zero of the denominator at one can require cancellation of \(z-1\) in the quotient. [Preprint, p. 15](../../../literature/pdf/MS12b.pdf#page=15)
This inspection checks the stated inputs and their transformations, without a new proof audit of Boyd's theorem or the coverage argument.
