# The marked Hecke operator and its elementary divisors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, revision 3, 1 December 2026, Toronto. This revision awaits exact-text re-reading.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. No human mathematician has reviewed it.

A Hecke operator sums contributions from neighbouring lattices. At an exceptional prime, the proof changes basis at both ends of each contribution and exposes exactly which coordinates acquire factors of the prime. That is what lets a theorem about matrices bound the cost of using this operator.

## Statement

Keep the admissible data and the notation of the [exceptional-prime estimate](exceptional-prime-divisibility.md). In particular $`m`$ is the number of lifts, $`f`$ is the number of infinite places, $`a`$ is the long row length, $`D_X`$ is the dimension of the full source, and $`r`$ is the least integer with $`m\le p^r`$. Let $`p<x_1`$ be exceptional and let $`\ell`$ belong to a mark above $`p`$ at the fixed $`p`$-adic embedding. Write $`M`$ for the module of integral source forms and $`A_\ell=a\,\#\{\tau\in\Phi_a:w_\tau=\ell\}`$. Put $`Y_\ell=p^{A_\ell}T_\ell`$, where $`T_\ell`$ is the Hecke action of the double coset of the diagonal matrix with $`r`$ entries $`p`$ followed by $`k-r`$ entries 1. Here $`k`$ is the source rank. A mark is a set of primes above $`p`$ disjoint from its conjugate, each induced by a place in $`\Phi_a`$. The marked prime $`\ell`$ differs from $`\bar\ell`$, and $`p`$ is a uniformizer there because it divides neither the cyclotomic conductor nor the quadratic discriminant. The source level contains the maximal compact subgroup at $`\ell`$, since $`p`$ is prime to $`MN`$. [Marked prime and full local level](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L433-L460)

**Proposition.** $`Y_\ell M\subset M`$. For every integer $`j\ge0`$ there is an integer $`c\ge0`$ such that $`Y_\ell M+p^jM`$ has determinant cost at most $`c`$ from $`M`$, and

```math
c\le D_X\left(\frac{12 A_\ell}{mp}+\frac{j}{m^2f}\right).
```

The cost is the finite-family condition in Definition 1 of the exceptional-prime note. In a general valuation domain the argument uses this condition directly. A length of a quotient is an additional interpretation over a discrete valuation ring. [Marked operator and the applied estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L332-L416) · [Colength and quotient length](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L1158-L1244)

## The matrix of one edge

Put $`d=\operatorname{diag}(p I_r,I_{k-r})`$. Write $`W=\mathcal O_{E,\ell}`$ for the valuation ring in the number field $`E`$ and $`\widehat W=\mathcal O_{E_\ell}`$ for the integers of the completion. Set $`K_\ell=\mathrm{GL}_k(\widehat W)`$. Let $`J_W\subset\mathrm{GL}_k(W)`$ and $`J_\ell\subset K_\ell`$ be the parahorics whose upper right block vanishes modulo $`p`$. For $`b\in K_\ell`$, $`d^{-1}bd`$ is in $`K_\ell`$ precisely when $`b\in J_\ell`$. The conjugation divides the upper right block by $`p`$, multiplies the lower left block by $`p`$, and fixes the diagonal blocks. Once all entries are integral, the unit determinant makes the matrix invertible over $`\widehat W`$.

The residue field $`\kappa`$ is the same for both rings. Reduction maps $`\mathrm{GL}_k(W)`$ and $`K_\ell`$ onto $`\mathrm{GL}_k(\kappa)`$: lift the entries of an invertible residue matrix, and its determinant is a unit. The two parahorics are the inverse images of the same block subgroup of $`\mathrm{GL}_k(\kappa)`$. Thus inclusion gives a bijection of coset sets $`\mathrm{GL}_k(W)/J_W\to K_\ell/J_\ell`$, where the subgroup occurs on the right. To lift a completed-local coset, lift a matrix representing its residue coset over $`W`$. If two field matrices give the same completed-local coset, their quotient belongs to $`J_W`$ by the same residue criterion.

Take a representative of $`x`$ integral above $`p`$, using weak approximation, and denote its $`\ell`$-component by $`g_\ell\in K_\ell`$. For $`z=u d v`$ with $`u,v\in K_\ell`$, choose a field matrix $`\beta\in\mathrm{GL}_k(W)`$ lifting the coset $`(g_\ell u)J_\ell`$. Then $`\beta^{-1}g_\ell u\in J_\ell`$. If $`z_\beta=g_\ell^{-1}\beta d`$, then $`z_\beta^{-1}z=d^{-1}(\beta^{-1}g_\ell u)d\,v\in K_\ell`$, so $`z_\beta K_\ell=zK_\ell`$. Conversely $`z_\beta K_\ell=z_{\beta'}K_\ell`$ gives $`d^{-1}\beta^{-1}\beta'd\in K_\ell`$, hence $`\beta^{-1}\beta'\in J_W`$. The incoming edges are therefore indexed by $`\beta J_W`$. The translated representative has $`\ell`$-component $`\beta d`$; unitarity determines the conjugate component. The pinned proof obtains the field matrix by weak approximation; the residue-field argument gives the lift for this same coset comparison. [Local coset comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L205-L279) · [Integral representatives and rational part](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L330-L358) The free level gives evaluation at integral representatives as coordinates on all source forms, with no stabilizer relation on a value. Writing a translate using its origin representative gives a rational unitary matrix $`\gamma`$. At $`\ell`$ its inverse in the chosen bases has the form

```math
\gamma^{-1}=g\,d^{-1}h ,
```

where $`g`$ is the change of basis at the origin and $`h`$ at the terminus. The inverse of the terminus basis change represents the indexed coset in the edge coordinates. The origin and the class of $`(g^{\mathsf T})^{-1}`$ in the quotient by the parahoric also determine the edge. Here the basis changes are over $`W`$. Equality of $`(g^{\mathsf T})^{-1}J_W`$ and $`(g'^{\mathsf T})^{-1}J_W`$ is equivalent to $`g^{\mathsf T}(g'^{\mathsf T})^{-1}\in J_W`$. Inverting the cosets gives $`J_Wg^{\mathsf T}=J_Wg'^{\mathsf T}`$, the convention in Liu's comparison. In the proof, the quotient of the rational parts of the two edges takes one terminus representative to the other modulo the level. Away from $`\ell,\bar\ell`$ this follows by cancellation of the common origin. At $`\ell`$ it follows from conjugating the origin basis changes by $`d`$, using the assumed parahoric relation. Maximality of the local level puts that integral change into the level. The termini therefore agree, and freeness forces the rational quotient to be the identity. The relation for the remaining basis changes then says the parahoric cosets at the terminus agree. [Origin and coset determine the edge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L398-L446) [Liu, Proposition 19.10(a)–(b)](https://hexagonmath.org/pdf/2611.01236v1#page=131) · [Formal edge coordinates and the free-level check](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L782-L825) · [Surjectivity in quotient coordinates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L1148-L1156) · [Coordinate data for each edge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L339-L363)

The places in $`\Phi_a`$ inducing $`\ell`$ or $`\bar\ell`$ come in a cycle. Label the $`L`$ positions by $`s\bmod L`$, starting the alternating parity so that an even position induces $`\ell`$. On the valuation ring at $`\ell`$ use $`\iota_s=\Phi_{\tau_s}`$ at an even position and $`\iota_s=\Phi_{\tau_s}\circ\mathrm{conj}`$ at an odd one. In these formulas the embeddings are viewed at the fixed coefficient place. The matrix on variables associated to $`g`$ is $`g_s=\iota_s(g)`$ in an even position and $`g_s=\iota_s(g^{-1})^{\mathsf T}`$ in an odd one. The same rule gives $`h_s`$. The Hermitian form is the standard one. At the place $`\tau`$ the rational matrix acts through $`\Phi_\tau(\bar\gamma)`$. Its transpose is passed to the symmetric power, with an extra factor $`p`$ at even positions. The two calculations explain that choice.

- At an even position, unitarity gives $`\bar\gamma^{\mathsf T}=\gamma^{-1}`$. Thus the transpose of the conjugate matrix, multiplied by $`p`$, gives $`g_s(p d^{-1})h_s`$. The diagonal $`p d^{-1}`$ has entries 1 on the first $`r`$ coordinates and $`p`$ on the rest.
- At an odd position, $`\gamma=h^{-1}d g^{-1}`$. Transposition reverses this order. Applying $`\iota_s`$ gives $`g_s d h_s`$. The diagonal $`d`$ has entries $`p`$ on the first $`r`$ coordinates and 1 on the rest.

Each position contributes an $`a`$-th symmetric power. On a monomial the diagonal contributes one factor $`p`$ for every occurrence of a variable from the indicated block, counted with multiplicity. Thus over all positions the middle matrix is a diagonal $`D`$ with entries $`p^{\operatorname{depth}(\alpha)}`$, where $`\operatorname{depth}(\alpha)`$ is that sum of exponents. Multiplication by $`p`$ at a single even position becomes multiplication by $`p^a`$ on its degree-$`a`$ polynomials, so the total multiplier is $`p^{aL/2}=p^{A_\ell}`$. [The two matrix identities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L500-L562) · [Symmetric powers and tensor product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L563-L644)

The coordinates outside the cycle contribute a separate factor $`U_e`$ at each edge $`e`$. The source weight is one row of length $`a`$ at an $`a`$-place and zero elsewhere, without a determinant twist. At a place of weight zero the Schur matrix is the $`1\times1`$ identity. This also handles places inducing $`\ell`$ or $`\bar\ell`$ that lie outside $`\Phi_a`$, where integrality of the rational matrix itself need not hold. At an $`a`$-place outside the cycle the conjugate of its induced prime differs from both $`\ell`$ and $`\bar\ell`$. There the rational matrix and its inverse are integral, so their Schur matrices are integral. [Source weight](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L48-L71) · [Degree zero and off-cycle factor](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L646-L689) Let $`\rho`$ be the tensor product of the symmetric-power actions in the cycle and write $`F(x)`$ for the coefficient vector of a source form at the representative of $`x`$. The edge contributes

```math
\bigl((\rho(g)D\rho(h))^{\mathsf T}\otimes U_e\bigr)F(\operatorname{origin}e).
```

The one-row Weyl basis is indexed by degree-$`a`$ monomials. In polynomial coordinates the corresponding vectors are represented with the multinomial factors $`a!/\prod_j\alpha_j!`$. In the displayed operator the indices are reversed from the ordinary monomial symmetric-power matrix. Specifically, Weyl entry $`i,j`$ is the symmetric-power entry at the indices corresponding to $`j,i`$, with the matrix on variables already transposed. This is the last transpose. [One-row basis identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L585-L602) · [Polynomial and coefficient conventions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L740-L752) Summing over the incoming edges gives an operator $`A`$. If $`\mathrm{ev}^{-1}`$ extends a family of coefficients from the free representatives, then $`Y_\ell\mathrm{ev}^{-1}=\mathrm{ev}^{-1}A`$. This compares terms individually, including the multipliers, so no additional scalar is introduced by the edge count. [Local factor, families of forms and comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L646-L752) · [Comparison at the free representatives](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L787-L866) · [Precise edge sum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L731-L765) · [Liu, Proposition 19.10(c)](https://hexagonmath.org/pdf/2611.01236v1#page=132)

## Why Liu’s elementary-divisor theorem applies

We use Vincent Liu’s *The Rhythm of Primes*, Theorem 21.14 including its proof, for the determinant cost of this edge operator. The theorem bounds the cost of $`YM+p^jM`$ by $`(3c_{\rm div}+\theta j)|X||I|`$, with

```math
c_{\rm div}=La\left(P^{-2r}+\frac{r^2}{kP}\right).
```

Here $`L`$ is the number of letters, $`P`$ is the power of $`p`$ in one Frobenius step, $`X`$ is the set of classes and $`I`$ is the set of full coefficient indices at a representative. In Liu’s §21 the letters are counted by $`N`$ and the degree is called $`n`$. In §19.4 the number of letters is $`N'`$. The $`N`$ used as a level prime elsewhere in these drafts has a different role. The following comparisons are for this marked Hecke application.

| Requirement of Definitions 21.1, 21.13 and Theorem 21.14 | Where it holds here |
| --- | --- |
| Local ring $`W`$ with finite residue field, and a characteristic-zero valuation domain $`O`$ where $`p`$ is a nonunit | Take the valuation ring of $`\ell`$ for $`W`$ and the coefficient valuation ring for $`O`$. Positivity of the $`p`$-adic valuation of $`p`$ gives the nonunit condition. |
| A cyclic list of embeddings with alternating parity, a square root of $`p`$ in $`O`$, and $`\iota_{s+1}\equiv\iota_s^P\bmod p`$ | This is the cycle constructed on the exceptional orbit. Its step is the action of $`-p^{o_0}`$, where $`o_0`$ is the odd order at the initial modulus. The step exchanges the two induced primes; conjugating on one parity gives $`P=p^{o_0}`$. The algebraically closed coefficient field supplies a square root with valuation $`1/2`$, hence in $`O`$. The residue degree is $`o_0L`$, giving $`q=P^L`$, and $`P\ge p\ge13`$. |
| Coefficients indexed by degree-$`a`$ monomials in each letter and a free factor outside the cycle | The Weyl basis splits as this product by the one-row weight at each cycle place. The free factor has basis $`H`$, the product of the Weyl basis indices of the weights at the other places. |
| Edge coordinates with the prescribed two blocks, representatives at the termini and the determining coset at the origins | The two basis changes and the integral transition $`U_e`$ above supply those data. The origin-coset map is injective by freeness and is surjective because its finite source and target have equal cardinality. |
| Linear extension $`F\mapsto\mathrm{ev}^{-1}(F)`$ and the intertwining identity | The image is exactly $`M`$. The identity was obtained from the two matrix calculations. The same representative coordinates over $`\mathbb C`$ give $`\vert X\vert \vert I\vert =D_X`$. |
| $`0<r,\ 2r\le k,\ 0<\theta\le1,\ a^4\le q,\ (Lk\log q/\theta)^5P^{3r}\le a`$ | Take $`r=\lceil\log_p m\rceil`$ and $`\theta=1/(m^2f)`$. The size check is below. |

Sources for the comparison: [Liu, Theorem 19.9 and its parameter check](https://hexagonmath.org/pdf/2611.01236v1#page=131) · [Definition 21.1](https://hexagonmath.org/pdf/2611.01236v1#page=142) · [Definition 21.13 and Theorem 21.14 with proof](https://hexagonmath.org/pdf/2611.01236v1#page=152) · [Formal definition of the cycle](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L71-L101) · [Specialization to the exceptional orbit](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L350-L416)

For the size check, $`1\le o_0\le r`$ and $`L\le f`$. Write $`m=2^u`$ and let $`o=o_0L`$ be the order of the class of $`-p`$ modulo the full cyclotomic modulus. The modulus is divisible by $`2^{22u+1}`$, so $`v_2((-p)^o-1)\ge22u+1`$. Both $`v_2(p-1)`$ and $`v_2(p+1)`$ are less than $`u`$ by exceptionality. If $`o`$ is odd, factoring the difference of powers gives $`v_2((-p)^o-1)=v_2(p+1)`$, a contradiction. If $`o=2^t v`$ with $`v`$ odd, factoring out the odd power leaves the same valuation. The first squaring contributes $`v_2(p-1)+v_2(p+1)`$. Each further squaring adds one, since the square of an odd number is $`1\bmod8`$. Thus $`22u+1\le v_2(p-1)+v_2(p+1)+t-1`$, which forces $`t\ge u`$. Hence $`m\mid o_0L`$ and $`m\le o_0L`$. [Liu, Lemma 19.6(a)](https://hexagonmath.org/pdf/2611.01236v1#page=127) · [Order divisibility](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L140-L170) Admissibility gives $`2r\le k`$, $`a^4\le \exp(5\log b)`$ and $`5\log b\le m`$, hence $`a^4\le e^m\le3^m\le p^{o_0L}=q`$. Also $`p<x_1`$ gives $`\log q\le o_0L\log x_1`$. If $`r_0`$ denotes the upper bound for $`r`$ in the data, then $`P^{3r}\le x_1^{3r_0^2}\le\sqrt b`$. The remaining numerical condition from the data is $`(Lk(o_0 L\log x_1)/\theta)^5\sqrt b\le a`$. Multiplying the displayed bounds checks the final large-degree inequality. This uses the size conditions for the constructed data. It does not establish those conditions for an arbitrary Frobenius cycle. [Size check in full](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L48-L98) · [Cutoff and degree scales](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L80-L95)

It remains to simplify the theorem’s cost. Since $`r\ge1`$ and $`P\ge p`$, $`P^{2r}\ge p^rp^r\ge mp`$. Since $`mr^2\le k`$ in the admissible data, $`r^2/(kP)\le1/(mp)`$. Therefore

```math
3c_{\rm div}\le \frac{6La}{mp}
 =\frac{12A_\ell}{mp}.
```

Substitute $`|X||I|=D_X`$ and $`\theta=1/(m^2f)`$. Theorem 21.14 gives both stability of $`M`$ and the stated integer cost. Its proof is cited in full. The small calculation below checks the matrix mechanism only. [Constant simplification](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L99-L135)

## A calculation by hand

Use two variables and two positions, one even and one odd, with $`p=5`$, $`a=1`$, $`r=1`$ and the identity as the terminus basis change. Take

```math
G=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 (G^{-1})^{\mathsf T}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
```

Ignore field embeddings in this model and take the other factor to be 1. The middle diagonals are $`\operatorname{diag}(1,5)`$ and $`\operatorname{diag}(5,1)`$; their tensor product is $`\operatorname{diag}(5,1,25,5)`$. In the order $`11,12,21,22`$, the edge coefficient matrix is

```math
D\bigl(G^{\mathsf T}\otimes G^{-1}\bigr)
   =\begin{pmatrix}
       5&-5&0&0\\0&1&0&0\\25&-25&25&-25\\0&5&0&5
     \end{pmatrix}.
```

The second column is $`(-5,1,-25,5)^{\mathsf T}`$. Omitting the factor $`5`$ at the even position divides the whole matrix by 5 and sends that basis vector to a vector with second coordinate $`1/5`$. Stability of the integral lattice fails. With the factor present, the matrix differs from $`D`$ by an invertible integral change of source coordinates. Adding $`25\mathbb Z_5^4`$ leaves image index $`5^{1+0+2+1}=5^4=625`$. The degree here deliberately falls below the large-degree hypothesis, so the example does not test the size bound of Theorem 21.14.
