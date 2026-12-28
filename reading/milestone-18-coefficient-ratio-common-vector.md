# The coefficient ratio and a common Schwartz vector

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Let $`E/F`$ be the CM extension with the fixed Weil data. Fix the infinite weight $`\mu`$. A character below is a split tame character $`\mathfrak c`$ of this weight, with norm-one adelic character $`\nu`$, finite reading set $`S`$, and semilocal character $`\chi`$. The reading set and finite section can vary with $`\mathfrak c`$. Write $`[U(D)]=U(D)(F)\backslash U(D)(\mathbb A_F)`$, with the quotient measure of the theta integral, and let $`H`$ be a hyperbolic plane. A real Fock vector is Schwartz when all its weighted Fock norm moments are finite.

For an even-rank space $`D`$ of rank $`2d`$, write $`I_D(v;\mathfrak c)(g)`$ for the theta integral of $`(D,D)`$ over its target group, with real vector $`v`$, finite datum $`\chi(\det X)^{-1}`$ on $`\mathrm{GL}_{2d}(\mathcal O_S)`$ extended by zero, and the prescribed vacuum elsewhere. Here $`\mathcal O_S`$ is the product of the local integer rings at the reading places. Define

```math
r_D(v;\mathfrak c)=\frac{|I_D(v;\mathfrak c)(1)|^2}{L_{*,\mathfrak c}(d)},\qquad
L_{*,\mathfrak c}(d)=\prod_{w\in S}q_w^{d^2}\prod_{j=1}^d|L^S(j,\nu)|^2.
```

Here $`L^S`$ uses the base change of $`\nu`$ with the factors at $`S\cup\overline S`$ omitted. The pinned nonvanishing input at the positive integers makes the product positive. The conventions are $`L_{*,\mathfrak c}(0)=1`$ and $`L_{*,\mathfrak c}(-d)=1/L_{*,\mathfrak c}(d)`$. Thus $`r_D`$ is a nonnegative real number even when the integral vanishes.

We prove two assertions. For positive definite $`J`$ of rank $`2k`$, the square $`r_{H\oplus J}(v;\mathfrak c)^2`$ is independent of the character for **each fixed** Schwartz $`v`$. For $`W`$ of rank $`2k+2q`$ with $`q`$ negative signs in its given signature, and $`k\le\mu(w)`$ at every infinite place, **one** Schwartz vector for $`(H\oplus W,H\oplus W)`$ has a single positive ratio for all the characters. The adapted frames and common real Fock coordinates used in this assertion are those of the fixed Weil data.

## Inputs

| Input | What is used here |
| --- | --- |
| Exchange on standard rows, followed by the matched-function extension and adjoint identification | For $`\mathrm{rk}(W)=\mathrm{rk}(V)+\mathrm{rk}(U)=2k`$ and $`n_-(W)=n_-(V)+n_-(U)`$, fix $`v`$ for $`(H\oplus W,H\oplus W)`$ and an input for $`(U,W)`$. The exchange gives a real size constant $`A`$ and a Schwartz output for $`(W,V)`$, fixed before the character, with the two identities below. This is the intermediate exchange with input ratio $`r`$, whose derivation uses the preceding standard-data descent and matching bridge. |
| Definite quotient integration | Absolute integrability for the common Schwartz theta kernel and the same Haar on each copy of $`[U(J)]`$. The definite quotient is compact, and the formal argument also gives the Fubini identity by taking both rapid test functions to be $`1`$. The zero-rank quotient has finite positive mass. |
| Equal-rank constancy and fixed-character positive mass | Audit row 11 gives constancy in the adelic point on an even-rank adapted pair with a plane. Row 18 gives a nonzero value for some vector at a specified character on the standard $`H\oplus J`$ when $`k\le\mu`$. |
| Cone image and positive one-plane formula | For adapted splittings of both spaces, the image theorem supplies a Schwartz section with a positive scalar $`B(z)`$ independent of $`\mathfrak c`$. The plane formula supplies the coefficient modulus at $`z=d+1`$ when the lower pair has rank $`(2d,2d)`$. |
| Equal-sign comparison | In the fixed real coordinates, change of spaces transports the theta value by a source translate and a unit phase. Adapted plane addition can be realized in any indexing with the required rank and sign counts. |

The [source map](milestone-18-coefficient-ratio-common-vector-map.md) gives the exact inputs and ranges. The intermediate exchange takes the ratio as an input and supplies the coefficient law even when that ratio is zero. The common-vector result proved here is used later to make this input uniformly positive.

## The two orientations

Put $`Z=0`$, $`Y=H\oplus J`$, $`r=r_Y(v;\mathfrak c)`$, and fix the Schwartz vector $`v`$. Let $`m_0=\operatorname{vol}[U(Z)]>0`$ and $`m_J=\operatorname{vol}[U(J)]>0`$. In the order $`(W,V,U)`$, the exchange relates the target integral on $`(W,V)`$ to the source integral on $`(U,W)`$. Write $`\gamma=\nu^{-1}\upsilon^k`$, where $`\upsilon`$ is the fixed splitting character on norm-one ideles. For a pair with characters $`(\alpha,\beta)`$, at the point $`(g,h)`$ in source and target order the twist is $`\alpha(\det h)\beta(\det g)^{-1}`$.

The intermediate exchange writes the left side with characters $`(\gamma,1)`$. On the standard-data side of the proof it is obtained by multiplying the $`(\gamma,\gamma)`$ integral by $`\gamma(\det g)`$. Adjoint coordinates on the opposite space transpose the datum at the conjugate readings and identify the rational quotients with their transported measure. After the same determinant multiplication they give a unit scalar times the source integral with characters $`(\gamma,\gamma)`$. Write that scalar as $`\eta_{\mathfrak c}`$, with $`|\eta_{\mathfrak c}|=1`$. It is the product of the unit scalars from the kernel and datum identifications. The coefficient in the intermediate exchange already includes it. Multiplication by $`\eta_{\mathfrak c}`$ leaves the squared coefficient modulus unchanged.

| Triple $`(W,V,U)`$ | $`(\mathrm{rk}(W),\mathrm{rk}(V),\mathrm{rk}(U))`$ and exponent $`\mathrm{rk}(V)-k`$ | Fixed in advance | Finite partners at $`S`$ and their zero-space values | Coefficient law |
| --- | --- | --- | --- | --- |
| $`(J,J,Z)`$ | $`(2k,2k,0)`$, $`+k`$ | Start with the vacuum on $`(Z,J)`$. Obtain a real scalar $`A_+`$ and a Schwartz $`y`$ on $`(J,J)`$. | The fixed row block is empty. The variable square row is the determinant-character section. The empty column of shape $`2k\times 0`$ has determinant test $`\det I_0=1`$, so its datum is $`1`$. | $`A_+\vert c_+\vert ^2=L_{*,\mathfrak c}(k)r`$. |
| $`(J,Z,J)`$ | $`(2k,0,2k)`$, $`-k`$ | Use the same $`v`$ and the resulting $`y`$ on $`(J,J)`$. Obtain a real scalar $`A_-`$ and a Schwartz $`x`$ on $`(J,Z)`$. | The fixed row block is $`I_{2k}`$; it is matched to the determinant-character datum on square columns. The empty variable row of shape $`0\times 2k`$ completes the identity and has datum $`1`$. | $`A_-\vert c_-\vert ^2=L_{*,\mathfrak c}(-k)r`$. |

All three negative counts are zero in each triple. Both standard partners come from integral fixed blocks. The square character section is locally constant on compact open integral units, and the space of empty matrices is a singleton. The finite data on the two copies of $`(J,J)`$ agree, including the vacuum away from the reading places. In rank zero the determinant of the empty identity remains $`1`$.

For this character, let $`f`$ be the full datum with real part $`y`$ and this square section, and set $`K(g,h)=\theta_{J,J;\gamma,\gamma}(f)(g,h)`$. Let $`\xi`$ denote the theta functional of the zero-dimensional Hom space on the real output $`x`$ applied to its vacuum. This scalar is fixed before the character. The finite datum on that Hom space is evaluated at its sole point and contributes $`1`$.

In the first orientation the kernel on $`(Z,J)`$ at the vacuum equals $`\gamma(\det g)`$ on its zero-source quotient. It integrates to $`\gamma(\det g)m_0`$. The $`(\gamma,1)`$ term on the other side is $`\gamma(\det g)\int K(g,h)\,dh`$. Cancelling the two identical nonzero phases gives

```math
\int_{[U(J)]}K(g,h)\,dh=c_+m_0\quad\text{for every }g.
```

In the second orientation the zero-**target** kernel has $`\beta=1`$ and value $`\xi`$. Its integral is $`m_0\xi`$. The coefficient multiplies the source integral of precisely the same kernel $`K`$, with the variable in its first slot:

```math
m_0\xi=c_-\int_{[U(J)]}K(h,g)\,dh\quad\text{for every }g.
```

No symmetry of $`K`$ is needed. Integrating the second equality in its free point and using Fubini and the first equality gives

```math
m_Jm_0\xi
=c_-\iint K(h,g)\,dh\,dg
=c_-\iint K(h,g)\,dg\,dh
=m_Jc_-c_+m_0 .
```

The common positive masses cancel, yielding $`\xi=c_-c_+`$ for the coefficients with their adjoint phases included. If one keeps an adjoint phase outside a raw coefficient, the corresponding product may have a different phase and still has modulus $`|\xi|`$. Taking moduli and multiplying the two size identities gives

```math
r^2=(L_{*,\mathfrak c}(k)r)(L_{*,\mathfrak c}(-k)r)
=A_+A_-|c_+c_-|^2=A_+A_-|\xi|^2 .
```

This is the square of a ratio whose numerator was already a squared absolute value. The right side is fixed by $`v`$, the spaces and the weight. The argument divides only by the positive masses and the determinant phase. It applies also when $`r=0`$, one of the coefficients is zero, or one real size scalar is zero. For example, at $`k=0`$ the two $`L_*`$ factors are both $`1`$, and all the integrals in the comparison are on singleton quotients with their assigned Haar masses.

## Choosing the vector

For the standard definite $`J`$, the positive-mass descent supplies $`\forall\mathfrak c\,\exists v_{\mathfrak c}`$ with $`r_Y(v_{\mathfrak c};\mathfrak c)>0`$. If the family is nonempty, choose one reference character $`\mathfrak c_0`$, and take the witness $`v_0`$ for that character. Freeze $`v_0`$. The two-orientation argument applies to this same vector at every character, so

```math
r_Y(v_0;\mathfrak c)^2=r_Y(v_0;\mathfrak c_0)^2>0.
```

Nonnegativity gives $`r_Y(v_0;\mathfrak c)=r_Y(v_0;\mathfrak c_0)>0`$ everywhere. The existential choice may use the reference member of the family. The resulting single vector is fixed before any subsequent character in the universal claim is supplied. For an empty family the comparison is vacuous. The Schwartz vacuum and scalar $`1`$ give the existential statement; there is no reference character in this branch.

## Adding a plane and transporting by signs

Let the lower space $`D`$ have rank $`2d`$, and let $`D'`$ of rank $`2d+2`$ have an adapted splitting over $`D`$ with one plane, used on both sides. Here adapted means orthonormal frames at infinity and integral frames at finite places. Fix a Schwartz $`u`$ on $`(D,D)`$. The cone image theorem gives a scalar $`B(d+1)>0`$ before the character and a Schwartz section upstairs whose cone integral on standard data evaluates to $`B(d+1)`$ times the prescribed lower integral. Apply the theorem to $`B(d+1)^{-1}u`$. Multiplication by this scalar preserves all Schwartz moments. The resulting vector $`u'`$, chosen once, satisfies

```math
I_D(\operatorname{cone}_{d+1}(u');\mathfrak c)(1)=I_D(u;\mathfrak c)(1)
\qquad\text{for every }\mathfrak c .
```

The fixed row block is empty throughout this cone identity. With the natural empty-sum indexing, the remaining square row datum is exactly the determinant-character section. On the upper space the theta integral is constant by audit row 11. Its normalized radical average at the Levi point $`(1,1)`$ is its value at $`1`$, because the averaging measure has mass one. The positive plane formula uses lower exponent $`\mathrm{rk}(D)-\mathrm{rk}(D)/2=d`$ and cone exponent $`d+1`$. It gives

```math
I_{D'}(u';\mathfrak c)(1)=\kappa_{\mathfrak c}I_D(u;\mathfrak c)(1),
\qquad |\kappa_{\mathfrak c}|=aL^\sharp_{\mathfrak c}(d+1),\quad a>0
```

with $`a`$ independent of the character. In detail,
$`L^\sharp_{\mathfrak c}(d+1)=|L^S(d+1,\nu)|\prod_{w\in S}q_w^{d+1/2}>0`$.
The exponent increment $`(d+1)^2-d^2=2d+1`$ supplies exactly the square of the finite factor in $`L^\sharp`$; the additional Euler value supplies its other square. Hence

```math
L_{*,\mathfrak c}(d+1)=L^\sharp_{\mathfrak c}(d+1)^2 L_{*,\mathfrak c}(d),
\qquad
r_{D'}(u';\mathfrak c)=a^2r_D(u;\mathfrak c).
```

There are two powers of $`L^\sharp`$ in the numerator and two in the denominator. We cancel the positive $`L^\sharp`$ factors even when the lower integral is zero. With an unscaled cone section as in Liu's calculation the fixed multiplier is $`a^2 B(d+1)^2`$. The displayed ratio uses the inverse-scaled lower input.

For the sign comparison, let $`D_1`$ have the same signs as $`D'`$ in the same real coordinates. The change-of-space input gives a translate $`g_0`$ chosen before the character and a unit scalar $`\lambda_{\mathfrak c}`$ such that
$`I_{D_1}(u';\mathfrak c)(1)=\lambda_{\mathfrak c}I_{D'}(u';\mathfrak c)(g_0)`$.
Only the comparator $`D'`$ needs the adapted plane for constancy at $`g_0`$. The two ranks and denominators agree, so the ratio transfers with the same vector in the identified real Fock space. If the sign lists have different index labels, fix the sign-preserving relabeling before applying the comparison.

| Case | Signs and ranks | Transfer of the witness and its scalar |
| --- | --- | --- |
| $`q=0`$ | $`W`$ has $`(2k,0)`$ signs. The comparator $`H\oplus J`$ has $`(2k+1,1)`$ and its displayed plane is adapted. | Use the standard definite base above and the same-sign identity. |
| $`q\ge1`$ | Set $`W_0=H^{q-1}\oplus J`$. Then $`H\oplus W_0`$ has rank $`2(k+q)`$ and $`q`$ negative signs. An adapted added plane yields rank $`2(k+q+1)`$ with $`q+1`$ negative signs, matching $`H\oplus W`$. | Apply the induction hypothesis with the same $`k`$ and $`\mu`$. Choose the upper vector once from the normalized cone image, multiply the positive lower constant by $`a^2`$, and transport the resulting ratio to $`H\oplus W`$. |
| Empty character family | Applies at any rank covered by the statement. | Choose the vacuum and scalar $`1`$ directly. |

Thus the vector and scalar are common to the entire character family at each stage. The phase of the theta integral may still depend on the character.

## Finite controls

The exact-arithmetic controls use illustrative numbers for the identities above. They do not evaluate adelic kernels or Hecke functions.

| Branch or interface | Clean control | Changed calculation that must fail |
| --- | --- | --- |
| Rank and orientation | $`k=2`$ gives exponents $`+2,-2`$ for the two triples. | Using $`+2`$ in both orientations loses the reciprocal. |
| Phase and zero-space section | With determinant phase $`i`$, $`m_0=3`$ and $`c_+=2`$, the first unconverted integral is $`6i`$. The empty section has value $`1`$. | Forgetting the determinant multiplier or replacing the empty value by zero alters the identity. |
| Fubini and both masses | Use the nonsymmetric kernel matrix with rows $`(1,4),(2,3)`$ on two equally weighted points. Its row integrals are $`5,5`$ and its column integrals are $`3,7`$. With $`m_J=2,m_0=5,c_+=1,c_-=0,\xi=0`$, both integrated identities hold. With rows $`(1,4),(4,1)`$, take $`c_-=2,\xi=2`$ and get $`20=20`$. | Imposing kernel symmetry in the zero-coefficient branch, using a unit mass on just one outer integral, or dropping one factor of $`m_0`$ is invalid. |
| Adjoint modulus | Raw coefficient $`2+i`$ times $`i`$ becomes $`-1+2i`$; both squared norms are $`5`$. | A multiplier of modulus $`2`$ changes the squared norm to $`20`$. |
| Square of the ratio | With $`\vert I\vert ^2=24`$, $`L_*(k+1)=6`$ and reciprocal factors $`5,1/5`$, the ratio is $`4`$ and the product is $`16`$. | Reporting the product as $`4`$, or using $`5,5`$, fails. |
| Nonempty and empty families | Nonnegative ratios with the same square $`16`$ all equal $`4`$. An empty family accepts the vacuum and scalar $`1`$. | Pointwise nonzero witnesses alone allow a two-by-two identity table with no common row. A reference character cannot be picked from an empty family. |
| Cone scaling and plane norm | Take $`B=3/2`$, $`L^\sharp=5`$, $`a=2`$, $`I_D(1)=3`$, $`L_*(d)=9`$. The normalized upper value is $`30`$, with denominator $`225`$, giving ratio $`4`$. At lower value zero, the upper value stays zero. | Skipping the inverse scale gives $`9`$ for the ratio. Using an unsquared factor in the denominator gives $`20`$. |
| Equal signs and induction | A phase $`i`$ leaves the squared modulus of $`3+4i`$ equal to $`25`$. At $`k=2,q=3`$, the lower space in the step has rank $`10`$, three negatives, and after addition rank $`12`$, four negatives. | A nonunit phase or increasing the negative count by two breaks the comparison. |

The later grid construction and peak and product-span estimates require their own arguments. The present result supplies the uniform positive coefficient-ratio input.
