# The determinant chain rule for the changed directions

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author proof for milestone 04, audit row 10. The matrices may be
taken from the [new-directions lemma](local-derivative-new-directions.md).
This identity computes how the changes affect the original derivative.
[Liu, Lemma 12.11][liu] · [Formal chain rule][chain]

| Hypothesis | Meaning and source |
| --- | --- |
| Indices | The place set $`\Phi`$ and coordinate set $`I`$ are finite. Each place has a finite row set $`J`$ of size $`N`$. For every diagram column of height $`h`$ at $`\tau`$, its filling specifies a row $`b_i\in J`$ for each box $`0\le i<h`$. Use the filling order in both determinants. Only columns with $`h<N`$ enter the products. Let $`\kappa_{\tau,h}`$ be their multiplicity at that height. [Original minors][minor] · [Changed minors][columns] |
| Constants | The original directions $`y_{\tau,j}`$ lie in $`\mathcal O^I`$, the change matrices $`g_{\tau,h}`$ are over $`\mathcal O`$, and $`\beta_{\tau,h,k}=\sum_{j<h}(g_{\tau,h})_{kj}y_{\tau,j}`$. Here $`\mathcal O`$ is the valuation ring of $`\mathbf C_p`$. Fix constants $`c_{\tau,h,b}\in\mathbf C_p`$. The charged application takes $`c_{\tau,h,b}=\varpi p^{w(\tau,h,b)}`$, with a fixed nonzero $`\varpi`$ and nonnegative integer row charges $`w`$. [Substitution][substitution] · [Charged norm][norm] |
| Series | $`F`$ is a formal series over $`\mathbf C_p`$ in the finitely many variables $`z_{\tau,b,a}`$. The linear substitution below has zero constant term. Each derivative at zero of finite total order therefore uses only a finite homogeneous part of the series. [Formal chain rule][chain] |

Introduce one variable $`s_{\tau,h,k,b}`$ for every $`\tau`$, $`h<N`$,
$`0\le k<h`$ and $`b\in J`$, and form

```math
G(s)=F(Z(s)),\qquad
 Z_{\tau,b,a}(s)=\sum_{h<N}\sum_{k<h}
       c_{\tau,h,b}\,\beta_{\tau,h,k,a}\,s_{\tau,h,k,b}.
```

The variables depend on height, direction and row, and can be shared
between diagram columns. For one column $`\mathfrak c`$ at $`\tau`$, of
height $`h`$ and rows $`b_0,\ldots,b_{h-1}`$, put

```math
Q_{\mathfrak c}(s)=\det(s_{\tau,h,k,b_i})_{i,k<h},\qquad
 P_{\mathfrak c}(z)=\det\!\left(\sum_{a\in I}
               y_{\tau,j,a} z_{\tau,b_i,a}\right)_{i,j<h}.
```

Let $`Q`$ and $`P_y`$ be their respective products over the counted
columns, and let $`B=\sum_\tau\sum_{h<N}h\kappa_{\tau,h}`$ be their
homogeneous degree. In $`Q(\partial_s)`$ or $`P_y(\partial_z)`$, replace
each variable by its partial derivative with no divided-power
normalization. [Original minors][minor] · [Degree and changed minors][columns]

**Lemma.** For every such $`F`$,

```math
Q(\partial_s)G(0)=
 \left(\prod_{\mathfrak c\ {\rm counted}}
        \left(\det g_{\tau,h}\prod_{i<h}c_{\tau,h,b_i}\right)\right)
        P_y(\partial_z)F(0).
```

In the charged application, write $`|w|_{i'}`$ for the sum of the
charges $`w(\tau,h,b_i)`$ over the boxes of the counted columns of the
filling $`i'`$. Then the scalar in this equality is

```math
\varpi^B p^{|w|_{i'}}
    \prod_\tau\prod_{h<N}(\det g_{\tau,h})^{\kappa_{\tau,h}}.
```

[Formal chain rule][chain] · [Charged norm][norm]

## 1. Substituting one derivative

For a polynomial $`F`$, differentiating with respect to $`s_{\tau,h,k,b}`$
acts on the composite by replacing that derivative with the operator

```math
L_{\tau,h,k,b}
   = c_{\tau,h,b}\sum_{a\in I}
          \beta_{\tau,h,k,a}\,\partial_{z_{\tau,b,a}}
```

on $`F`$ before substitution. Only the original entries at place
$`\tau`$ and row $`b`$ have a nonzero derivative in that variable. All
coefficients of $`L`$ are constant, so repeating the operation replaces
each derivative of a product of operators by the same $`L`$.
The partial derivatives commute. Evaluation at $`s=0`$ gives $`z=0`$.
For a formal series the same argument applies to the degree $`B`$
part, since the linear substitution preserves homogeneous degree and
a derivative of order $`B`$ at zero picks out only that degree.
[Linear substitution on each variable][substitution] · [Jet equality][chain]

## 2. Taking one determinant and then all columns

Fix a counted column at $`\tau`$ of height $`h`$. Put
$`Y_{ij}=\sum_a y_{\tau,j,a}\partial_{z_{\tau,b_i,a}}`$, with
$`i`$ the box index for the row and $`j`$ the original direction index.
The $`i,k`$ entry of the changed matrix of operators is

```math
c_{\tau,h,b_i}\sum_{j<h}Y_{ij}(g_{\tau,h})_{kj}.
```

Rewriting this entry in matrix notation gives
$`\operatorname{diag}(c_{\tau,h,b_i})\,Y\,g_{\tau,h}^{\mathsf T}`$.
The charge scales each row, and the transpose places the coefficient
$`g_{kj}`$ on the original direction $`j`$ when forming the new
direction $`k`$. Taking the determinant in the commutative algebra of
constant-coefficient differential operators gives

```math
\det\!\left(\operatorname{diag}(c_{\tau,h,b_i})Yg_{\tau,h}^{\mathsf T}\right)
 =\left(\prod_{i<h}c_{\tau,h,b_i}\right)\det g_{\tau,h}\det Y.
```

The last determinant is $`P_{\mathfrak c}(\partial_z)`$. The derivative
substitution preserves products, so the factors multiply even if
several columns share the same variables. Each column contributes one
determinant, and each box contributes one row factor. Setting
$`c_{\tau,h,b}=\varpi p^{w(\tau,h,b)}`$ gives the stated scalar. Its
absolute value is

```math
|\varpi|^B p^{-|w|_{i'}}
     \prod_{\tau}\prod_{h<N}|\det g_{\tau,h}|^{\kappa_{\tau,h}}.
```

The norm identity does not require a nonzero derivative. With the
matrices from row 9 and $`\varpi\ne0`$, the scalar is nonzero, so the
identity can later be used to transfer a bound back to the original jet.
[Matrix factorization and product][matrix] · [Charged norm][norm]

Height zero has no variables and contributes empty determinant $`1`$.
If $`B=0`$, both derivative products act as the identity, and the
equality reads $`G(0)=F(0)`$, including when there are height-zero
columns or only columns at height $`N`$.

## 3. Calculations with two rows

Take one place, $`N=3`$, two coordinate directions $`y=(e_1,e_2)`$,
and a height-two column with rows $`1,2`$ in that order. Use $`p=3`$,
$`\varpi=9`$, charges $`2,0`$, and
$`g=\begin{pmatrix}1&1\\0&3\end{pmatrix}`$, so $`c_1=81,c_2=9`$.
Write $`s_{kb}`$ for direction $`k`$ at row $`b`$, using indices
$`1,2`$ in this calculation. The full row substitutions are

```math
(Z_{11},Z_{12})=(81s_{11},81(s_{11}+3s_{21})),\qquad
 (Z_{21},Z_{22})=(9s_{12},9(s_{12}+3s_{22})).
```

For $`F=z_{11}z_{22}`$ the original determinant derivative gives $`1`$.
The new derivative is
$`\partial_{s_{11}}\partial_{s_{22}}-   \partial_{s_{21}}\partial_{s_{12}}`$. It gives $`2{,}187`$, since
$`G=729s_{11}s_{12}+2{,}187s_{11}s_{22}`$. The product formula gives
$`81\cdot9\cdot3=2{,}187`$. Dropping the determinant gives $`729`$.
Using $`Yg`$ in place of $`Yg^{\mathsf T}`$ leaves the determinant
unchanged, so test the individual entry on $`F=z_{11}`$: the
derivative in $`s_{21}`$ gives $`0`$ from the actual substitution, and
would give $`81`$ with $`Yg`$.

For two identical columns and $`F=(z_{11}z_{22})^2`$, the original
squared determinant derivative gives $`(2!)^2=4`$. The changed
squared derivative gives $`4\cdot2{,}187^2=19{,}131{,}876`$.
Charging $`\det g=3`$ just once across the two columns would give
$`6{,}377{,}292`$. If the only columns are at heights $`0`$ and $`N`$,
taking $`F(0)=7`$ gives $`7`$ on both sides.

The identity supplies the scalar for the derivative comparison.
The subsequent count still needs the coefficient integrality and
factorial estimate for the changed series.

[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=56
[minor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L115-L122
[substitution]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L127-L159
[columns]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L161-L198
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L200-L239
[matrix]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L217-L239
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L369-L391
