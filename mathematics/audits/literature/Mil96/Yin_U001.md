---
author: Yin
---

# Ordinary ideal classes and unramified quadratic characters

<a id="mil96-u001"></a>
## The Artin map at modulus one

For a finite abelian extension \(E/K\) of number fields, the Artin map sends each unramified prime \(\mathfrak p\) to its arithmetic Frobenius and extends multiplicatively to ideals prime to the ramified primes.
Its action on residue fields is exponentiation by the size of the residue field of \(\mathfrak p\).
When \(E/K\) is unramified at every finite prime and every real place stays real, this map factors through the ordinary ideal class group of \(K\).
Indeed \(E\) then lies in the Hilbert class field, the class field of modulus one, and restriction of Frobenius gives its ideal character.
In particular every principal ideal has trivial image.

For \(E=K(\sqrt{\eta})\) and an odd prime where \(\eta\) is a unit, the character is the quadratic character of its residue.
This follows by applying Frobenius to \(\sqrt{\eta}\) and dividing by \(\sqrt{\eta}\).
The global statement requires separate checks of ramification, including finite primes over two, and of the real places.
Whether a particular pole ideal has nontrivial image requires evaluating its local factors.

The inspected edition is J. S. Milne, *Class Field Theory*, version 4.03.
Chapter V, §3 defines the prime and ideal Artin maps on printed page 156, states Theorems 3.5 and 3.6 on page 158, and identifies the ordinary Hilbert class field in Example 3.9 on page 159.
These passages establish the stated source interface, including the convention at real places.
The proof of global reciprocity in Chapter VII lies outside this inspection. [Edition notes](readme.md) · [Chapter V, §3 in the author PDF](../../../literature/pdf/Mil96--v4.03.pdf#page=165)

<a id="principalization"></a>
## Principalization after a finite extension

On 1 January 2027 UTC I checked the elementary construction in [Chapter V, §3, Remark 3.20, printed p. 163, PDF p. 172](../../../literature/pdf/Mil96--v4.03.pdf#page=172) of the same version 4.03 for Sheng Yin.
For an ideal of a number field \(K\) whose ordinary class has finite order \(h\), write \(I^h=(a)\) and adjoin an \(h\)-th root \(b\) of \(a\).
In the resulting extension \(L\) the ideals \(I\mathcal O_L\) and \((b)\) have the same \(h\)-th power.
They agree by [unique factorization of fractional ideals](../Sut21d/readme.md#edition).
This checks the construction for one ideal.
The source applies it to generators of cyclic summands of the class group and observes that the field need not be Galois.
Only the existence of a finite extension for a single ideal is used here.
I do not rely on the degree divisibility in that remark or on the Hilbert class field principal ideal theorem.

For the finiteness input I checked [Sutherland, Lecture 14, Lemma 14.17 and its first proof on p. 7](../../../literature/pdf/Sut18.pdf#page=7) and [Corollary 14.18 on p. 8](../../../literature/pdf/Sut18.pdf#page=8).
An integral ideal of index \(m\) contains \(m\mathcal O_K\), so there are only finitely many of any bounded norm.
The corollary uses the bound for a representative in each class from the [preceding theorem](../Sut18/readme.md#discriminant).
The single ideal construction also works whenever the finiteness of the sequence of classes of its powers is proved directly.
