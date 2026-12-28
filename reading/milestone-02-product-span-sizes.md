# The sizes needed for the cusp peaks and sparse theta sum

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix any admissible data in [milestone 02](milestone-02-field-places-levels.md)
and a lift $`1\le j\le m`$. The two cusp estimates give lower bounds for
lattice lengths. The sparse-sum argument needs their product, then needs the
finite level to separate the nonzero displacements in the real Fock
coordinates. Both comparisons feed the product-span proof and hence the
nonzero comparison in Theorem C. The [source map](milestone-02-product-span-sizes-map.md)
identifies the admission hypotheses and their uses.

## Bounds supplied by admissible data

Write $`y=\log x`$, $`u=\log x_1`$, $`L=\log b`$ and $`C_0`$ for the
fixed parameter bound. The quadratic field is $`\mathbb Q(\sqrt{-d})`$,
and $`E`$ is its compositum with the field of the $`q_1`$-th roots of unity.
Let $`f`$ be the number of infinite places of $`E`$. Write $`N_c=q_1d`$
for the cyclotomic conductor. The auxiliary prime $`N`$ of milestone 02
plays no part in this calculation.

| Input | Consequence used below |
| --- | --- |
| $`d,q_0\le C_0`$, $`10^{12}C_0\le\log L`$, $`100\log L\le y`$, $`10^6y\le u`$, $`10^6u\le L`$, and $`d>64`$ | $`y\ge 10^{14}C_0`$, $`d,q_0\le y<x`$, and $`b\ge x^{10^{12}}`$. In particular $`x>303750`$ and $`b>40000`$. |
| $`m^2\in[x,4x]`$, $`x^5\le r\le3x^5`$, $`t=5r`$ | $`3m\le6\sqrt x\le x^2\le b`$, $`3m\le r`$, and $`t\le15x^5\le x^6`$. The carrier has rank $`3m`$, and the padded space has rank $`r+3m\le2r\le t`$. |
| $`2^s=m^{22}`$, $`s\le32y`$, $`l_0\le81s`$, $`q_1=3l_0\,2^s q_0`$, and $`f=\varphi(q_0)\,3l_0\,2^s`$ | $`1\le f\le q_1\le x^{12}`$, as shown below. |
| $`p_i\in[b^{10},b^{11}]`$, $`M=p_0p_1=\varpi\bar\varpi`$ | $`b^{20}\le M\le b^{22}`$ and $`\lvert\Phi_\tau(\varpi^2)\rvert=M`$ for every chosen embedding. |

For the third row, $`f\le q_1`$ follows from $`\varphi(q_0)\le q_0`$.
For $`q_1`$, insert the four upper bounds $`l_0\le81s`$, $`s\le32y`$,
$`m^{22}\le (4x)^{11}`$ and $`q_0\le y`$. This gives

```math
q_1\le (243\cdot32\cdot4^{11})y^2x^{11}
  < 2^{35}y^2 x^{11}\le x^{12}.
```

The last step uses $`x=e^y\ge y^4/24`$ and $`y^2\ge24\cdot2^{35}`$.
These arguments use inequalities imposed on the data. They apply to
every admitted choice of the scales and both level primes.

## The two lattice minima

The transvection estimate gives $`\lambda\ge(AA')^{-1/2}`$ at a strict
half peak of the form in question. It requires a skew integral level
generator whose imaginary parts are positive and at most $`A'`$;
the holomorphic weight has entries of absolute value at most $`A`$
and has the required gap. Here $`\lambda`$ is the first minimum capped
at one. The transvection estimate, existence and types of the two forms,
and the weight assertion for the conjugate good form are the named
inputs from the [peak chapter](milestone-18-peak-product-span.md).

| Form at the peak | Actual level used | Weight bound and imaginary size | Lower bound for $`\lambda`$ |
| --- | --- | --- | --- |
| Carrier on the space $`S`$ of signature $`(2m,m)`$ | $`\sqrt{-d}`$, allowed by all-level invariance | $`3m\le5b`$ and $`\sqrt d\le\sqrt b`$ | $`(5b\sqrt b)^{-1/2}`$ |
| Conjugate good form on $`W_j`$ | $`M\sqrt{-d}=\varpi(\bar\varpi\sqrt{-d})`$, allowed by level $`\varpi`$ | $`5b`$ and $`M\sqrt d\le b^{22}b^{1/2}\le b^{23}`$ | $`(5b\,b^{23})^{-1/2}`$ |

The skewness and sign follow from the chosen embedding of
$`\sqrt{-d}`$ at each place and $`M>0`$. The padded space
$`\widetilde W_j`$ adds definite blocks of ranks $`j`$ and $`3m-j`$
at the identity. Each block has capped minimum one by the identity-lattice
bound. The direct-sum bound then gives
$`\lambda(\widetilde W_j,(g,1))\ge\lambda(W_j,g)`$.
Multiplication of the two bounds yields

```math
\lambda(S,g_1)\lambda(\widetilde W_j,(g,1))
\ge \frac{b^{-51/4}}{5}
= b^{-13}\frac{b^{1/4}}5\ge b^{-13}.
```

The last comparison is exact at $`b=625`$. The second bound used twice
would give only $`b^{-24}/5`$ and would miss $`b^{-13}`$ at every
$`b\ge625`$.

## Separation in Fock coordinates

Let $`S_1,S_2`$ be the two moved spaces. Their ranks $`n,n'`$ are
positive and at most $`t`$. Write $`\alpha_{\rm W}`$ for the finite
Weil idele. A displacement surviving the finite character mean has
finite coordinate $`z=\varpi^2 z_0`$ with $`z_0`$ integral. Multiplication
by $`c=q_1/\varpi^2`$ gives $`c\alpha_{\rm W}z=q_1\alpha_{\rm W}z_0`$,
which is integral by the Weil-data input. Thus $`c`$ times the
displacement lies in the moved homomorphism lattice. At each complex
embedding the modulus of $`c`$ is $`q_1/M`$, since
$`\lvert\Phi_\tau(\varpi)\rvert^2=M`$.

The short-basis estimate gives

```math
\lambda(\operatorname{Hom}(S_1,S_2))\ge
\frac{\lambda(S_1)\lambda(S_2)}{6N_c(fn)^2n'n}
\ge\frac{b^{-13}}{C_E},\qquad C_E=6N_c(ft)^2t^2 .
```

Here $`N_c=q_1d`$ is nonzero and belongs to the different ideal. Indeed
the relative generator divides $`q_1`$, the quadratic generator
divides $`d`$, and their product generates the absolute different.
A nonzero homomorphism takes at least one short basis vector of $`S_1`$
to a nonzero lattice vector of $`S_2`$. Comparing the image length
with $`\lambda(S_2)`$ gives the factor $`n'n`$ for the matrix norm and
the factor $`6N_c(fn)^2`$ for the basis. The [source map](milestone-02-product-span-sizes-map.md)
names the short-basis, integral normalization and separation inputs.

The conversion to Fock coordinates uses
$`\operatorname{Im}\Phi_\tau(\mathfrak j)=1/\sqrt d`$. For separation
$`b^6`$ it suffices, at every place, to show

```math
b^6\frac{q_1}{M}\le
\sqrt{2\pi}\,d^{-1/4}\,\frac{b^{-13}}{6q_1d f^2 t^4}.
```

Multiplying by the positive denominators reduces this to

```math
6q_1^2d^{5/4}f^2t^4\le\sqrt{2\pi}\,M b^{-19}.
```

The bounds $`q_1^2,f^2\le x^{24}`$, $`d^{5/4}\le x^2`$, and
$`t^4\le15^4 x^{20}`$ put the left side at most $`303750 x^{70}`$.
Since $`303750<x`$, the
left side is below $`x^{71}\le b`$. On the right,
$`M\ge b^{20}`$ gives $`M b^{-19}\ge b`$, and $`\sqrt{2\pi}>1`$.
This proves the comparison uniformly, including when the level is
at its lower admitted bound. Applying the same lattice estimate to
the difference of two distinct displacements gives pairwise separation.

| Earlier bound | Where the bound is spent |
| --- | --- |
| $`M\le b^{22}`$ | Imaginary size of the level for the conjugate good form. |
| $`b\ge625`$ and ranks at most $`t`$ | Product of minima at least $`b^{-13}`$; both ranks enter the homomorphism bound. |
| $`M\ge b^{20}`$, $`N_c=q_1d`$, and the archimedean Weil scale | Both the distance of a nonzero displacement from zero and the distance between distinct displacements are at least $`b^6`$. |
| $`n_*=2ft^3`$, $`n,n'\le t`$, polynomial degree $`e\le b^{3/2}`$ | The complex dimension $`fn'n\le ft^2<2n_*`$, and the sparse tail absorbs the polynomial and dimension factors. |

For the last row, write $`q=2n_*`$. Since $`t\le x^6`$, $`f\le x^{12}`$
and $`x>4`$, we have $`4n_*\le8x^{30}\le x^{32}\le b`$.
Thus $`100(e+2q)\le200 b^{3/2}\le b^2`$. Dividing by
$`(b^6)^2`$ gives the factor $`b^{-10}`$ in the source, which is
raised to $`q=2n_*`$. The analytic sparse-sum lemma supplies the
normalized residue datum and its estimate for both real shifts.
The two real growth factors and the Fock coefficient are carried by
that lemma. The subsequent carrier integral spends $`b^{n_*}`$ of
the gain, leaving $`b^{-19n_*}`$ before isolation.

The integer [controls](../calculations/reading/check_milestone_02_product_span_sizes.py) include the
exact $`b=625`$ boundary, the two directions of the estimate on $`M`$, and
the sparse-tail exponent. They check the inequalities on finite examples.
The uniform argument uses the admitted inequalities above and the named
geometric and analytic inputs. This chapter covers one milestone 02 consumer.
