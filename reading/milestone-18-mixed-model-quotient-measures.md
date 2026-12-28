# The mixed model and quotient measures

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix the same Weil data throughout the exchange. This chapter computes the common
interface between the top Fourier coefficient, the constant term that removes one
plane, and the matched functions used in the grid. The top coefficient calculation
takes the real period identity as a hypothesis. Its construction and the Fourier
tests that extend the identity beyond the test pairs are separate steps.

## Field, frames and measures

Let $`E/F`$ be the CM extension, with conjugation denoted by a bar. A star on
a matrix is its conjugate transpose. Write $`\mathbb A=\mathbb A_E`$ and let
$`\widehat{\mathcal O}`$ be the integral finite adeles. Work with the fixed Weil
data: a primitive $`5040`$-th root of unity in $`E`$, a purely imaginary $`j`$
with $`\operatorname{Im}\tau(j)>0`$ in the CM type and $`(1-j^{-1})/2`$ integral,
the splitting character $`\upsilon`$, and a finite idele $`\alpha_f`$ such that
$`j\alpha_f\bar\alpha_f`$ has the inverse different at the finite places. Set

```math
(\alpha_0)_f=\alpha_f,\qquad
  (\alpha_0)_\tau=(2\pi\operatorname{Im}\tau(j))^{-1/2}.
```

Thus the normalized finite vacuum is supported on the self-dual integral
lattice for the pairing $`\psi_f(j\alpha_f\bar\alpha_f ut)`$.
Write $`\upsilon_1=\upsilon|_{U(1)(\mathbb A_F)}`$.
For a norm-one character $`\eta`$ put

```math
\operatorname{rt}(\eta,d)=\eta\upsilon_1^{\lfloor d/2\rfloor},
  \qquad \chi_{\eta,d}(u)=\eta(u/\bar u)\,\upsilon(u)^{-d}.
```

The adjoint used later in the grid also uses the fixed finite integral unit
of norm minus one in the adjoint coordinates. The calculation here uses the
same field and additive character on both sides. [Weil data][weil] ·
[Adjoint coordinates][adjoint]

Take $`D`$ an adapted splitting of $`X`$ over $`W_1`$, with isotropic frame
$`k_D`$ of $`b`$ columns and complement inclusion $`i_D`$ of $`n`$ columns,
where $`n=\operatorname{rk}W_1`$. The dual isotropic block is $`\ell_D`$.
In the adapted bases the two outer blocks are isotropic, pair to the identity,
and are orthogonal to the middle block. The middle block has the form of
$`W_1`$. The rational frame is defined over $`E`$. The fixed point $`x_T`$ of
each hermitian space $`T`$ carries the rational form $`J_T`$ to the standard
form $`J_T^{\mathrm{st}}`$: sign diagonal at infinity, identity at the finite
places. The finite coordinates of the adapted frame are integral in both the
frame and its inverse. For a chosen reading $`\pi`$ at $`S`$ they are denoted
$`(K,I,L)`$; the dual blocks recover the three coordinates. The conjugate
reading $`\pi^\star=\pi\circ\overline{(\cdot)}`$ uses the corresponding
conjugate frame. The real mixed model uses the real slice in the same adapted
coordinates. [Real and finite slicing][slicing] · [Liu 31.9 and 31.12][liu-frames]

| Integral | Measure and its use |
| --- | --- |
| $`U(T)(\mathbb A_F)`$ and $`[U(T)]=U(T)(F)\backslash U(T)(\mathbb A_F)`$ | The fixed two-sided group Haar and its quotient by rational counting measure. The latter has finite mass. The same group Haar is used on the quotient by a rational frame stabilizer. |
| $`U(V_0)(\mathbb A_F)\times[U(W_1)]`$ and its outer coset space | The product of the $`U(V_0)`$ group Haar and the quotient Haar on $`[U(W_1)]`$. The outer measure is induced by the product of **group** Haar measures on the embedded block subgroup and the original group Haar. |
| Central Fourier mean and line radical | The additive rational quotients supply probability measures. The half-trace formula uses $`z`$ in $`n(c,z)`$; the line parameter $`t`$ has $`z=2t`$ and gives $`\psi(\operatorname{tr}(t\,x^*J_Tx))`$. The line integral is the product probability mean on its two additive parameters. |
| Fourier transform in the vacuum and the line calculation | Additive Haar self-dual for the corresponding Weil pairing. The Fourier transform of the indicator of a self-dual lattice is the same indicator, with unit mass in its normalized coordinate. Group Haar on an adelic unitary quotient is a separate measure. |

For the line formula on the larger target, the [normalized line constant
term](normalized-line-constant-term.md) disintegrates along the target
radical with density $`|a|^{r+1}`$, where $`r`$ is the lower target rank
and that Levi acts by $`a^{-1}`$ on the line. The vector block contributes
$`|a|^r`$ and the Hermitian scalar block contributes $`|a|`$. The fixed
change-of-measure constant there comes from that disintegration. The block
quotient used for the top coefficient below has its own induced measure.
[Probability coordinates][line-mean] · [Block quotient][stages] ·
[Target Iwasawa disintegration][iwasawa]

## The term indexed by a rational frame

Let $`T`$ have rank $`a`$, and let the split tame character $`\nu`$ have
semilocal character $`\chi`$ on units at the split places $`S`$, disjoint
from $`\bar S`$. Extend $`\chi^{-1}`$ by zero off the units. Take a
Schwartz–Bruhat test at the chosen reading, of the form

```math
\Phi(u)=\varepsilon\,{\bf 1}_{O}(u)\,
             \chi^{-1}\!\left(\det(u(K\mid I)N)\right),
```

where $`O`$ is the semilocal ring of integers, the indicator is entrywise,
and $`N`$ is fixed with the size making the determinant square. Use the
vacuum elsewhere and an all-moments real Schwartz vector $`v`$.
For $`p=n(c,z)m(q,g)`$ and $`x\in\operatorname{Mat}_{a,b}(E)`$, set

```math
x'=x_T^{-1}x,\qquad x'q=\alpha_0Y,\qquad y=(h^{-1}Y)_f
 \quad (h\in U(T)(\mathbb A_F)).
```

The upper characters are $`\beta'=\beta\upsilon_1^b,\gamma`$.
Write $`\mathcal T_{F,(g,h),\xi}(w)`$ for the theta functional on the
datum with real part $`w`$ and finite part $`F`$, acted on by the lower
Weil representation with characters $`(\beta,\gamma)`$ and then the
Heisenberg translation by $`\xi`$. The term of $`x`$ is

```math
\psi\!\left(\tfrac12\operatorname{tr}(z\,x^*J_Tx)\right)
 \chi_{\gamma,a}(\det q)^{-1}|\det q|_{\mathbb A}^{a/2}
 \kappa_T{\bf 1}_{\mathrm{int}}(y)\,
 \mathcal T_{F_y,(g,h),\,x'c^*J_{W_1}^{\mathrm{st}}}
       \bigl(\mathrm{slice}_{h^{-1}Y}v\bigr).                 \tag{1}
```

Here $`\kappa_T\ne0`$ is the adapted vacuum slice constant of
$`\operatorname{Hom}(X,T)`$, and $`F_y`$ is vacuum off the selected reading.
At that reading it takes the value
$`\varepsilon{\bf 1}_{O}(u_2)\chi^{-1}(\det((\pi y\mid u_2)N))`$.

To obtain (1), split the group action as $`(n(c,z),1)(m(q,g),h)`$.
Taking the slice at $`x'`$ after the radical action gives the half-trace
and translates the smaller model by $`x'c^*J_{W_1}^{\mathrm{st}}`$. Since
$`x_T^*J_Tx_T=J_T^{\mathrm{st}}`$, the Gram matrix in the central character
is $`x^*J_Tx`$. The Levi replaces the slice coordinate by $`h^{-1}x'q`$
and multiplies by the inverse space character and the indicated
half-density. The twist $`\upsilon_1^b`$ is removed at this step. Now
$`h^{-1}x'q=\alpha_0h^{-1}Y`$. In the finite slice in dual coordinates,
a matrix has the form $`(\pi y)K^{\rm dual}+sL^{\rm dual}+u_2I^{\rm dual}`$.
Multiplication by $`(K\mid I)`$ gives $`(\pi y\mid u_2)`$.
Orthogonality in the $`s`$ variables with the self-dual measure gives
the integral-vacuum cut, leaving the real slice shown in (1). This
derivation also applies to $`\pi^\star`$. For column data, transpose the
test before applying the row-coordinate formula. [Radical and Levi slice laws][slice-laws] ·
[Adapted finite slice][finite-slice] · [Unfolded formula][term]

In a scalar control of rank $`a=3`$, take a one-column test with Gram $`3`$,
central scalar $`z=2`$, determinant idele modulus $`4`$, and slice
coordinate $`x'q=6`$ with $`\alpha_0=2`$ in that component. The central
argument is $`3`$, the Levi modulus is $`4^{3/2}=8`$, and the new
coordinate before $`h^{-1}`$ is $`3`$. This arithmetic checks three
independent factors of (1).

### Absolute integration

Let $`C_p`$ be the finite matrix of the moved frame $`(k_D\mid i_D)`$
at $`p`$ in standard coordinates. In the reading, $`C_p=(K\mid I)A_p^{-1}`$
with $`A_p`$ invertible block triangular. On the support of $`\Phi`$, put
$`M=u(K\mid I)N`$. Then $`(uC_p)(A_p N M^{-1})=1`$. Thus the nonzero
datum has the right-invertibility needed by the height estimate for the
mixed model. It follows from a unit determinant in the specified test
rather than from compact support alone.

Here is the majorant argument. For fixed $`p`$, the unspecialized bound for
the absolute sum of slices at a test function $`f`$ is
$`C\|f\|\operatorname{ht}(h)^B`$, with $`B\ge0`$.
On any finite set of rational frames sum the slice functionals with phases
that turn each value at the fixed datum into its absolute value.
The resulting functional has that same height bound on arbitrary $`f`$,
independent of the finite set. When $`\operatorname{ht}(h)>2`$, a nonzero
isotropic target column has size at most $`2/\operatorname{ht}(h)`$.
The source columns become bounded after clearing one fixed denominator.
Translation invariance of the slice functionals in the corresponding
isotropic direction and the displayed right inverse give the nonzero
pairing on the support required by the kernel decay estimate. Use decay
parameter $`0`$ and the moment of order $`B`$ of $`v`$. The estimate bounds
every finite phased subtotal by the same constant $`K_p`$, given by a
fixed comparison constant times that finite moment, including the bounded
height case. Taking the supremum over finite subsets gives
$`\sum_x |T_x(p,h)|\le K_p`$. It descends as an absolute sum to the
finite-mass quotient, since a rational target action permutes the frames.
This proves the absolute integrability needed for the orbit unfolding.
The underlying decay estimate is used at its stated hypotheses. Its bound
is uniform in $`h`$ for the fixed source point and datum. The line
constant-term Fubini argument below uses a compact set of source lifts.
[Height and short pair][majorant] · [Decay estimate][decay] · [Standard datum test][integrability]

## The two quotients of the top coefficient

Take $`V=V_0\oplus W_1`$, with $`\operatorname{rk}V_0=b`$,
$`\operatorname{rk}X=n+2b=m`$, and $`n`$ even. The test has invertible
Gram matrix $`J_{V_0}`$, $`q=\alpha_0 x_{V_0}Y`$, and $`Y_f k_0`$
unitary for some $`k_0\in\mathrm{GL}_b(\widehat{\mathcal O})`$.
The central mean at that Fourier index selects exactly the rational
frames of Gram $`J_{V_0}`$. Rational Witt extension gives one orbit on
each side because the selected frame spans a nondegenerate space. On
the large side take $`x_0=(1;0)`$. Fixing its columns leaves precisely
$`U(W_1)(F)`$. On the small side take $`x_0=1`$, whose stabilizer is
trivial. The orbit disintegration replaces the sum over those orbits
by

```math
A_{\rm L}=\int_{U(W_1)(F)\backslash U(V)(\mathbb A_F)}T_{\rm L}(h)\,dh,
 \qquad
 A_{\rm S}=\int_{U(V_0)(\mathbb A_F)}T_{\rm S}(y)\,dy .
```

This follows by writing rational orbit representatives as cosets of
the stabilizer, applying rational covariance and unfolding the absolutely
integrable sum. The small integral here is over the group. The starting
theta integral was over its rational quotient. [Rational orbit unfolding][orbit]

For the second disintegration let $`G=U(V)(\mathbb A_F)`$,
$`L=U(V_0)(\mathbb A_F)`$, $`H=U(W_1)(\mathbb A_F)`$, and
$`\Lambda=U(W_1)(F)`$. The measures in the table give

```math
\int_{\Lambda\backslash G} T_{\rm L}(h)\,dh
  =\int_{(L\times H)\backslash G}
     \int_L\int_{\Lambda\backslash H}
      T_{\rm L}((y\oplus y')h)\,dy'\,dy\,d\dot h .
                                                               \tag{2}
```

The block subgroup is closed and unimodular. The inner value is left
block invariant by right changes of variables in both inner measures.
One can therefore use a block translate to compute it pointwise without
choosing translations measurably. At $`h=(h_\infty,u)`$ the inner value
is zero unless a finite block translate of $`u`$ is in the standard
lattice stabilizer. Indeed an integral frame in the support becomes
orthonormal upon multiplying by $`k_0`$. Its left inverse is its
adjoint, hence it is primitive over $`\widehat{\mathcal O}`$.
Integral Witt for the identity form moves it to the leading standard
columns. The remaining factor fixes those columns and is block
diagonal. This uses the primitive-root field hypothesis and the
self-dual test; no assertion about an arbitrary integral frame enters.
For a supported class we may take finite part $`1`$ after translation
and use the supplied real block translate from the period identity.
[Integral Witt][integral-witt] · [Finite support][blocks] · [Integration in stages][stages]

Here are the factors of the supported inner integral. Put $`B=y^{-1}Y`$,
$`\mathbf x=B_f`$, $`d_0=\det(\alpha_0 x_{V_0})`$, and let $`\zeta`$
be $`\det B`$ at infinity and $`1`$ at the finite places. The common
integrality condition is that $`\mathbf x`$ has integral entries.
When it fails both terms vanish. When it holds, $`\mathbf x k_0`$ is
unitary and integral and its inverse is integral, so $`\det\mathbf x`$
is a unit everywhere finite.
The real period hypothesis supplies a real block translate at each
$`h_\infty`$, chosen before $`B`$, the lower character, the test and
the two points on the smaller pair. It identifies the integral over
$`[U(W_1)]`$ of the lower theta functional using the determinant test on
the $`W_1`$ factor with the small functional at that same $`B`$, times
$`\rho(h_\infty) I_0/(\nu^{\rm bc}(\zeta)|\zeta|^{n/2})`$.
The comparison is an equality obtained by multiplying the common
terms on both sides. It also applies if the smaller theta functional
vanishes at the point or $`I_0=0`$.

| Factor | Calculation in the supported class |
| --- | --- |
| Central phase and Heisenberg translation | The Gram is $`J_{V_0}`$ in both terms. The large translation is the small translation padded by zero in the $`W_1`$ rows, as required in the real period identity. |
| Levi characters | The large $`\gamma`$ is $`\operatorname{rt}(\nu^{-1},m)`$, with target rank $`n+b`$, and the small $`\gamma`$ is $`\upsilon_1^b`$, with target rank $`b`$. Since $`\upsilon(u/\bar u)=\upsilon(u)^2`$, their space characters are $`(\nu^{\rm bc})^{-1}\upsilon^b`$ and $`\upsilon^b`$. The comparison of the inverse factors contributes $`\nu^{\rm bc}(\det q)`$. |
| Finite characters and readings | The large slice has $`\varepsilon\,\chi^{-1}(\det\mathbf x)`$ times the lower row tensor, whose square factor is $`\chi^{-1}\circ\det`$ on integral units. The small slice has $`\chi^{-1}(\overline{\det\mathbf x})`$ times the vacuum. Since $`\nu^{\rm bc}(u)=\chi(u)\chi(\bar u)^{-1}`$ on finite units, the finite term in $`\nu^{\rm bc}(\det q)`$ after the period comparison changes exactly the large-side character value to the small-side value. |
| Phase from the lower twists | The small lower character on the determinant of $`y`$ is $`\operatorname{rt}(\nu,n)`$; the large lower character uses $`\operatorname{rt}(\nu^{-1},n)`$. Their factor is $`\nu(\det y)^2`$, and $`\nu^{\rm bc}(\det y)=\nu(\det y)^2`$ because $`\det y`$ is norm one. This cancels the same factor in $`\nu^{\rm bc}(\det q\,\zeta^{-1})`$, using $`\det q\,\zeta^{-1}=d_0\det y\det\mathbf x`$. |
| Modulus and vacuum | The large minus small exponent is $`n/2`$. Since $`\vert \det y\vert =\vert \det\mathbf x\vert =1`$, $`\vert \zeta\vert =\vert \det Y\vert `$. The modulus therefore leaves $`\vert d_0\vert ^{n/2}`$. Together with the adapted vacuum constants it gives $`\kappa_0=(\kappa_V/\kappa_{V_0})\vert d_0\vert ^{n/2}`$. |

The row in the finite comparison uses $`\varepsilon`$ of unit modulus for
the dual-block standard datum. The collation of these factors gives
an inner value of $`\rho'(h)\kappa_0\varepsilon\nu^{\rm bc}(d_0)I_0 A_{\rm S}`$,
where $`\rho'`$ is $`\rho`$ times the finite block-support indicator.
Compare (2) at the same weight and Haar for every tame character.
If the constant multiplying $`\rho'`$ is nonzero, the integrability
of the inner value proves integrability of $`\rho'`$ on the quotient.
The weight is nonnegative and nonzero near the identity, so its
quotient integral $`R`$ is strictly positive by full support. If all
such constants vanish, (2) already gives zero; the proportionality
holds with a fixed nonzero $`R`$ as in the unfolding lemma. Hence

```math
A_{\rm L}=C A_{\rm S},\qquad
   C=R\kappa_0\varepsilon\nu^{\rm bc}(d_0)I_0,\qquad
   |C|=|R\kappa_0|\,|I_0|.
```

The Haar choices and $`\rho`$ enter $`R`$; the argument needs its fixed
nonzero value. It does not need its numerical evaluation. In
particular, a compactly supported function of frame coordinates
by itself would give no license to assert a finite integral on the
whole adelic quotient. [Period hypothesis][period] · [Finite factorization and scalar][scalar] ·
[Positivity and zero branch][stages] · [Liu 31.14][liu-top]

## One line on the small side

Now $`A`$ is an adapted splitting of $`W'`$ over $`W`$ with one
hyperbolic plane. The target is $`U`$. Use the transposed column datum
at $`\bar S`$ lifted along the adapted complement. For the fixed
Levi point $`(1,g)`$, a compact set of representatives of the radical
modulo rational points has bounded source height after translation;
the height is rationally invariant. The target-bounded kernel estimate
therefore gives a uniform bound on the product of the radical quotient
and $`[U(U)]`$. Both measures are finite. The line term expansion and
Fubini give the integral over the target of the sum of the constant-term
contributions of rational columns $`x`$. The central probability
mean of the additive character is one for $`x^*J_Ux=0`$ and zero otherwise.
This normalization is the same as in the larger-side line calculation.

A nonzero isotropic $`x`$ spans the isotropic line of a target splitting.
After the remaining unipotent average, its contribution is the target
zero-term functional, invariant under translations along the moved line
$`h^{-1}x`$ in the Weil model. In the $`\bar S`$ reading, evaluation against
that line is nonzero on the support: the transposed column datum in row
coordinates has a right inverse, so a nonzero row covector cannot kill
it. Averaging the corresponding nontrivial multiplier character kills
this term. At $`x=0`$ the slice is $`\kappa_U`$ times the lowered datum
with real slice at zero and the original column test, observed at the
same conjugate places. Thus the constant term is exactly
$`\kappa_U\,\theta_{W,U}(\mathrm{slice}_0 v,\mathrm{std})(g)`$.
There is no multiplicative Haar or Gauss factor in this small-side
identity. The complementary larger-side identity has those factors
and gives the other input to descent. [Bounded Fubini][line-fubini] ·
[Translation and zero term][small] · [Liu 31.21][liu-line]

## Finite action, transport and the grid

At the chosen places, group elements $`g,h`$ supported on $`S\cup\bar S`$
act on a finite test by $`Z\mapsto h_S^{-1}Zg_S`$, with factor

```math
\frac{\chi_{\alpha,\operatorname{rk}W}(\det h_S)}
       {\chi_{\beta,\operatorname{rk}T}(\det g_S)}
  \frac{|\det g_S|^{\operatorname{rk}T/2}}
       {|\det h_S|^{\operatorname{rk}W/2}} .
```

Here the determinants in the space characters are ideles supported
at the selected reading. At $`\bar S`$ use the unitary inverse-transpose
relation in the finite standard forms. In particular $`g_{\bar S}^{\mathsf T} =g_S^{-1}`$ in the transported coordinates, so the two split readings
cannot both use $`g_S`$. The row substitution at an integral target
point contributes $`\chi^{-1}(\det h_S^{-1})`$. The twisted action
with $`\operatorname{rt}(\nu^{-1},\operatorname{rk}W)`$ on the target determinant
contributes $`\chi(\det h_S^{-1})`$; the splitting character is trivial
on this integral determinant and the modulus is one. This proves the
right stabilizer invariance used in (2).

For the even-rank exchange, the large and small theta integrals on the
matched full-rank supports are continuous and automorphic by the
target-boundedness theorem for Schwartz data. The linear difference
is defined on the second member of same-section pairs. For a supported
source translate with selected component $`g_S`$, move the row test to
$`\lambda(\det g_S^{-1})\Phi(Zg_S^{-1})`$ and the column test to
$`\Psi(g_S Z)`$, where $`\lambda=\nu^{\rm bc}|\cdot|^{\operatorname{rk}W/2}`$
at $`S`$. They lie in the same section domain and their lifts at the
translated point acquire the same factor
$`(\upsilon(\det g_S)|\det g_S|^{1/2})^{-b}`$.
On the integral units used in finite matching, $`\lambda=\chi`$.
This is the covariance supplied to Step 27 and then to the grid.
The proof of extension from standard data needs its Fourier and stable-space
arguments, and the square needs its own nonvanishing input.
[Split action and integral invariance][eq] · [Twisted row invariance][row-fixed] ·
[Matched section and difference][difference] ·
[Step 27](c-standard-data-exchange.md)

Use the change-of-space result as a named transport. At fixed Weil data,
matching local forms and signs supply the rational isometry by Landherr and
the adelic comparison of the specified points. The resulting target
translation identifies the rational subgroups by conjugation and transports
their quotient measures. If only targets change with the source fixed, the
source point is unchanged. If the source also changes, there is a single
left translation on its adelic point for both halves, chosen before the
character; each half carries a character-dependent unit phase independent
of data and evaluation point. To remove a plane when the given upper space
has the right rank and signs but comes with no adapted splitting, form the
hyperbolic sum over the lower space, reindex its signs, and transport from
that adapted model. This prepares the equal-rank and descent applications.
[Change of point and signs][transport] · [Liu 31.20][liu-line]

| Consumer | Input received from this chapter | Further input |
| --- | --- | --- |
| Top coefficient, audit rows 1–3 and 12 | (1), correct row and column actions, rational orbit, compatible measures in (2), both support branches, fixed modulus of the scalar | A real period identity with a weight nonzero near the identity, then the Fourier tests |
| Small constant term, audit row 14 | Probability on the line radical, compact-source bound, conjugate multiplier, surviving zero term | One-plane descent uses the larger-side normalized line identity and its signed branches |
| Change of spaces, audit row 7 | Quotient transport under the conjugate rational embeddings, with the fixed source or common source translate as appropriate | Equal-rank constancy and nonzero mass |
| Matched grid, audit rows 21–22 | Both finite readings and the common section covariance on primitive block loci, with modulus before the unit restriction | Step 27 at its hypotheses, then square, triangle and turn estimates |

[weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/WeilData.lean#L58-L104
[adjoint]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L84-L97
[slicing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/Slices.lean#L76-L109
[liu-frames]: https://hexagonmath.org/pdf/2611.01236v1#page=266
[liu-top]: https://hexagonmath.org/pdf/2611.01236v1#page=271
[liu-line]: https://hexagonmath.org/pdf/2611.01236v1#page=276
[line-mean]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L62-L109
[stages]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/QuotientMeasure/UnfoldingInStages.lean#L211-L289
[iwasawa]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L480-L559
[slice-laws]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/MixedModel.lean#L373-L426
[finite-slice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/Slices.lean#L574-L625
[term]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L174-L221
[majorant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/ThetaIntegrals.lean#L222-L326
[decay]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/KernelDecay.lean#L290-L348
[integrability]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L140-L172
[orbit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Periods/DescentVanishing.lean#L285-L324
[integral-witt]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Witt/WittTheorem.lean#L508-L547
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L460-L515
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L839-L943
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L774-L791
[line-fubini]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L180-L207
[small]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RemovingPlanes.lean#L303-L464
[eq]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L80-L182
[row-fixed]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L86-L117
[difference]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L281-L347
[transport]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RemovingPlanes.lean#L105-L258
