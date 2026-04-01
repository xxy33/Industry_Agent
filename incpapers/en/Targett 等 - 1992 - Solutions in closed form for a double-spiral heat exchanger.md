## Page 1

Solutions in Closed Form for a Double-Spiral Heat Exchanger

Matthew J. Targett, William B. Retallick, and Stuart W. Churchill*

Department of Chemical Engineering, University of Pennsylvania, 311A Towne Building, 220 South 33rd Street, Philadelphia, Pennsylvania 19104-6393

The MACSYMA code for symbolic manipulation was used to obtain solutions in closed form for double-spiral heat exchangers of a few turns, both with and without heat losses to the surroundings. The solutions, which are for an equal rate of flow of the same fluid in both directions, reveal the existence of an optimal number of transfer units (an optimal rate of flow) for which the temperature rise for the heated stream is a maximum for a given thermal input or temperature difference. Such anomalous behavior, which is of obvious importance in the design and operation of double-spiral exchangers, has generally been overlooked or misinterpreted in prior experimental work and numerical solutions. For realistic heat losses to the surroundings, double-spiral exchangers of multiple turns are shown to be superior to true countercurrent exchangers in terms of producing a temperature rise.

Minton (1970) asserted that double-spiral heat exchangers might be advantageous for a number of reasons, including enhancement of the heat-transfer coefficient, compactness, greater resistance to fouling, and relative ease of cleaning. Although not mentioned by him, double-spiral heat exchangers of many turns would appear to have a particular advantage in high-temperature and cryogenic applications in that the external area is reduced to the outer curved surface and the end plates, thereby reducing the leakage of energy to the surroundings. Strenger et al. (1990) have examined the use of a double-spiral heat exchanger for the catalytic incineration of low concentrations of contaminates, such as carbon monoxide, hydrocarbons, organic compounds, aerosols, and microorganisms, which may be present in the air of spacecraft, airliner cabins, automobiles, hospital rooms, and industrial clean rooms. In this application the heat losses from a double-pipe heat exchanger would be prohibitive despite the use of the best possible thermal insulation.

Numerical solutions of a fairly exact model for double-spiral heat exchangers by Strenger et al. for different numbers of thermal transfer units, \(N = UA/wc\), indicated the presence of a maximum in the thermal figure of merit with respect to the application of the heat exchanger as a catalytic incinerator for air, in which case the fluid flows first inward and then, after being heated incrementally, outward. This criterion is

\[
E = \frac{wc(T_2 - T_1)}{Q} = \frac{T_2 - T_1}{T_3 - T_2} \tag{1}
\]

where, as shown in Figure 1, \(T_2 - T_1\) is the increase in the temperature of the inwardly flowing stream due to heat transfer and \(T_3 - T_2\) is the temperature increase in the fluid resulting from the imposition at the core of an external source of energy \(Q\) such as an electrical current through a coil.

In conventional heat exchangers in which the "entering" temperatures \(T_1\) and \(T_3\) are specified rather than \(T_1\) and the difference \(T_3 - T_2\), the thermal effectiveness

\[
\epsilon = \left| \frac{(wc)_c(T_2 - T_1)}{(wc)_{\text{min}}(T_3 - T_1)} \right| \tag{2}
\]

is more commonly chosen as the measure of performance. For \((wc)_c = -(wc)_h\), as in a double-spiral catalytic incinerator, eq 2 reduces to

\[
\epsilon = \frac{T_2 - T_1}{T_3 - T_1} = \frac{E}{1 + E} \tag{3}
\]

Another related dimensionless quantity has also been used as a criterion of performance for noncountercurrent heat exchangers, namely, the correction factor \(F\), which equals the ratio of the total amount of heat transfer to that for a true countercurrent heat exchanger. Since the latter equals \(UA(\Delta T)_{\text{lm}}\),

\[
F = \frac{(wc)_c(T_2 - T_1)}{UA(\Delta T)_{\text{lm}}} \tag{4}
\]

For the operation of Figure 1 and negligible losses to the surroundings, \((\Delta T)_{\text{lm}} = T_3 - T_2 = T_4 - T_1\), and eq 4 reduces to

\[
F = \frac{wc}{UA} \left( \frac{T_2 - T_1}{T_3 - T_2} \right) = \frac{E}{N} \tag{5}
\]

In all of the above expressions the heat capacities are implied to be mean values and in the event of eqs 3 and 5 to be equal for the two streams. For conditions such that eqs 3 and 5 are applicable, the quantities \(E\), \(\epsilon\), and \(F\) obviously following from one another. As shown subsequently, \(E\) is a much more sensitive measure of the performance than \(\epsilon\) or \(F\).

Prior experimental work for double-spiral heat exchangers has almost wholly been for turbulent flow, and generally has been miscorrelated in terms of a mean overall

## Page 2

Figure 1. Schematic of a double-spiral heat exchanger with opposing inlet and outlet (in this sketch \(n_q = 1\)).

heat-transfer coefficient based on a log-mean difference in temperature rather than in terms of \(E\), \(\epsilon\), or \(F\). The resulting values reported for the mean overall heat-transfer coefficient have, not surprisingly, demonstrated considerable scatter and poor correlation with respect to the better known results for straight channels. A number of theoretical solutions, generally by numerical methods, have been derived for discrete numbers of turns, particular peripheral locations of the inlets and outlets, and a range of values of \(N\). Such results have generally been expressed in terms of \(\epsilon\) or \(F\). Since this prior experimental and theoretical work has recently been reviewed by Strenger et al. (1990), only those features which relate directly to the solutions developed herein will be mentioned.

The numerical solutions of Strenger et al. (1990) predict a maximum in \(E\) (and therefore in \(\epsilon\)) with increasing \(N\) and a possible but undetermined finite value of \(E\) (and therefore of \(\epsilon\)) for asymptotically large \(N\). These two important characteristics were not identified in any of the prior experimental and theoretical work, although a plot of the computed values of Buonopane and Troupe (1970) suggests a possible maximum in \(\epsilon\) beyond the range of their calculations and one of the corresponding curves of Jones et al. (1978) appears to go through a maximum. Bes (1987) inferred from numerical solutions for exchangers with both inlets and outlets at the same angular location that \(\epsilon\) (and therefore \(E\)) approaches a maximum value asymptotically as \(N\) increases.

Chowdhury et al. (1985) [also see Martin et al. (1986) and Martin (1988)] correlated their extensive computed values for a number of geometries (numbers of turns for flow and locations of the inlets and outlets) very successfully with the equivalent of

\[
E = n_t \tanh \{N/n_t\} \tag{6}
\]

which corresponds to the exact solution for a counter-current cascade of identical cocurrent heat exchangers. Equation 6, which was based on and proposed only for relatively small values of \(N/n_t\), predicts an asymptotic value of \(E = N\) for small \(N/n_t\) and, beyond its proposed range of applicability, an asymptotic value of \(E = n_t\) for \(N/n_t \to \infty\). It does not predict a maximum in \(E\).

The objective of the work presented herein has been to test critically the predictions by Strenger et al. of the existence of a maximum and of a possible finite asymptotic value of \(E\) for a double-spiral heat exchanger, when operated as shown in Figure 1, by developing solutions in closed form for limiting and idealized conditions.

**Mathematical Models**

The following primary idealizations were made in constructing the mathematical models whose solutions are presented herein: (1) fully developed flow of both streams throughout the exchanger; (2) fully developed forced convection throughout the exchanger; (3) uniform and equal physical properties for both streams; (4) negligible radiative heat transfer; (5) negligible end effects, except for heat losses, due to the finite axial length of the passages; (6) negligible thickness, and hence negligible thermal resistance, for the curved surfaces; (7) negligible thermal conduction in the direction of flow in either the fluids or the walls; (8) negligible heat losses from the outer curved surface to the surroundings; (9) negligible heat exchange between the inner curved surface and the fluid in the core; (10) negligible variation of the local overall heat-transfer coefficient throughout the exchanger (here "overall" implies the coefficient for exchange between the fluids in adjacent passages); (11) negligible variation of the area for heat transfer per unit length of passage through the heat exchanger, which implies that the turns have a very large radius of curvature with respect to the spacing between the walls; (12) representation of the heat losses from the end walls in terms of an overall coefficient between the fluid in each passage and the surroundings (conduction through the spiral walls to the end plates is implied to be encompassed by this coefficient, and radial conduction in the end plates is implied to be negligible).

**One-Turn Exchanger with Opposed Inlet and Outlet**

A double-spiral heat exchanger with one complete turn (\(n_t = 1\)) for flow in each direction and with the external inlet and outlet on opposite sides is illustrated in Figure 2. Analysis of this diagram indicates that three complete turns of metal (\(n_m = 3\)) are required for its construction and that the total surface area \(A\) through which heat is transferred consists of one turn (\(n_q = 1\)). The designation of the size of the devices considered herein is arbitrarily based on the latter quantity, that is, the number of turns of metal through which heat is transferred from one stream to the other.

Model. Separate energy balances for each fluid must be written for each half-turn owing to the different conditions thereof. These balances can be expressed in dimensionless form as

## Page 3

\[
\begin{align*}
-\frac{1}{N} \frac{dt_1'}{dx} &= t_1' - T_1' + \alpha t_1', \quad 0 \leq x \leq y_2 \tag{7} \\
-\frac{1}{N} \frac{dt_2'}{dx} &= t_2' - T_2' + \alpha t_2', \quad y_2 \leq x \leq 1 \tag{8} \\
-\frac{1}{N} \frac{dT_1'}{dx} &= t_1' - T_1' - \alpha T_1', \quad 0 \leq x \leq y_2 \tag{9} \\
-\frac{1}{N} \frac{dT_2'}{dx} &= t_2' - T_2' - \alpha T_2', \quad y_2 \leq x \leq 1 \tag{10}
\end{align*}
\]

with the boundary conditions

\[
t_1'|0 = 0 \tag{11}
\]

\[
t_1'|y_2' = t_2'|y_2' \tag{12}
\]

\[
T_1'|y_2' = t_2'|1 + 1 \tag{13}
\]

\[
T_1'|0 = T_2'|1 \tag{14}
\]

Here

\[
t' = \frac{t - T_1}{T_3 - T_2}, \quad T' = \frac{T - T_1}{T_3 - T_2}, \\
N = \frac{2\pi a l U}{w c}, \quad \frac{U A}{w c}, \quad \alpha = \frac{4\pi a d U_s}{2\pi a l U} = \frac{2d U_s}{l U}
\]

Solution for No Heat Losses to the Surroundings. For the limiting case of perfect insulation on the ends of the double-spiral heat exchanger, \(\alpha\) in the above model is simply set to zero. The solution of this reduced model, which can readily be obtained by elementary methods, is

\[
t_1' = \frac{N(2N + 4)x}{N^2 + 4} \tag{15}
\]

\[
t_2' = \frac{(2N^2) + N(-2N + 4)x}{N^2 + 4} \tag{16}
\]

\[
T_1' = \frac{(2N + 4) + N(2N + 4)x}{N^2 + 4} \tag{17}
\]

\[
T_2' = \frac{(2N^2 - 2N + 4) + N(-2N + 4)x}{N^2 + 4} \tag{18}
\]

If follows that

\[
E = t_2'|1 = \frac{4N}{N^2 + 4} \tag{19}
\]

Setting the derivative of \(E\) with respect to \(N\) to zero indicates a maximum value of \(E = 1\) at \(N = 2\). For asymptotically small \(N\) the dependence approaches that for a true countercurrent exchanger, namely

\[
E = N \tag{20}
\]

while for asymptotically large \(N\)

\[
E \to 4/N \tag{21}
\]

which goes to zero in the limit. The complete dependence of \(E\) on \(N\) is plotted in Figure 3 along with the above asymptotes. The maximum value of \(E\) for the double-spiral exchanger is only half the value for a true countercurrent exchanger at the same value of \(N = 2\). (Martin and co-workers (Chowdhury et al., 1985; Martin et al., 1986; Martin, 1988)) derived the equivalent of eq 19 but did not note the consequence mentioned above.) The explanation for this behavior is provided by the temperature profiles which are described immediately below.

The temperature profiles are shown for \(N = 1, 2,\) and 20 in the top row of Figure 4. In Figure 4 for \(N = 1\) and \(\alpha = 0\), a large, uniform temperature difference, even larger than the dimensionless temperature increase of unity in the core, exists over the first half-turn from the outside while a uniform dimensionless temperature difference of less than unity occurs over the second half-turn. The average of these two dimensionless temperature differences is less than unity, which results in the slightly lower figure of merit (\(E = 8/17\)) relative to that for a true countercurrent exchanger (\(E = 1/2\)).

In Figure 4 for \(N = 20\) and \(\alpha = 0\), a very small, uniform temperature difference is observed to occur over the first half-turn from the outside and a slightly smaller, negative difference over the second half-turn. Most of the heat transferred to the entering stream in the first half-turn is returned to the exiting stream in the second half-turn because of this crossover of the temperatures. Thus, increasing \(N\) by increasing the surface area per turn, increasing the heat-transfer coefficient, or decreasing the rate of flow degrades the performance in this regime.

In Figure 4 for the optimal number of transfer units, \(N = 2\) and \(\alpha = 0\), the dimensionless temperature difference is seen to be unity in the first half-turn from the outside, just as in a true countercurrent exchanger, but zero in the second half-turn, thereby accounting for the value of \(E = 1\) as compared to \(E = 2\). The optimal number of transfer units in the double-spiral exchanger of one turn corresponds to the incipient condition for crossover of the temperatures of the two streams in the second half-turn.

Solution for Finite Heat Loss to the Surroundings. The above solution for a one-turn double-spiral heat exchanger reveals that such a device is inferior in thermal performance for the same number of transfer units to a true countercurrent heat exchanger in the idealized case of negligible heat losses. As illustrated below, this inferiority in thermal performance for negligible heat losses also occurs for double-spiral heat exchangers with multiple turns. However, double-spiral heat exchangers of sufficient multiple turns prove to be superior if a realistic allowance is made for the effect of heat losses, as now considered.

Although a solution of the above model for a finite value of \(\alpha\) can be obtained by the method of elimination, the process is very tedious. Accordingly, the MACSYMA (Symbolics, Inc., Cambridge, MA) code, which carries out mathematical operations symbolically, was utilized for the manipulations. The resulting solution, which is somewhat detailed, is given in the Appendix under the label spiral 1. Illustrative results obtained by numerical evaluation

## Page 4

of this expression are plotted in Figure 5. The effect of heat losses, as represented by \(\alpha\), is seen to result in the same qualitative dependence of \(E\) on \(N\) but to reduce the maximum value and to shift its occurrence to smaller values of \(N\).

The corresponding temperature profiles are illustrated in the lower three rows of Figure 4 for \(\alpha = 0, 0.01, 0.1\), and 1.0 and for \(N\) less than, equal to, and greater than the optimal value. The effect of the heat losses is seen in Figures 4 and 5 to be greatest for large \(N\).

Solutions for Multiple-Turn Exchangers

Closed-form solutions for the four multiple-turn exchanger sketched in Figure 6 (spirals 2-5), with and

## Page 5

without heat losses, were also obtained using MACSYMA. The results are summarized below.

For spiral 2, which consists of one and a half turns for flow in each direction and two complete turns for heat transfer, the figure of merit for no heat losses is given by

\[
E = \frac{4[e^{N/2} - 1]}{5e^{N/2} - 8e^{N/4} + 5}
\]

As illustrated in Figure 7, \( E \) for spiral 2 goes through a maximum of \( \frac{4}{3} \) at \( N = 4 \ln 2 = 2.77 \) but, in contrast to spiral 1, approaches a finite asymptotic value of \( \frac{4}{5} \) for large \( N \). The corresponding temperature profiles for \( N = 1, 2.77, \) and 20 are plotted in Figure 8. The upper curves starting at \( x = 0 \) and \( x = \frac{1}{2} \) represent the "inner" and "outer" exiting streams, respectively, as seen by the entering stream at each position. The outer exiting stream is of course simply the inner exiting stream displaced by one turn. In Figure 8 for \( N \) less than the optimal number of transfer units, \( N = 1 \) and \( \alpha = 0 \), the entering stream exchanges heat on its inner wall over the first half-turn from the outside, on both of its walls in the second half-turn, and on its outer wall in the third half-turn. In Figure 8 for the optimal number of transfer units, \( N = 2.77 \) and \( \alpha = 0 \), a crossover of temperatures occurs over part of the second and third half-turns. Over the first portion of the second half-turn and the latter portion of the third half-turn, the entering stream is heated on both its inner and outer walls, but in between it loses heat to the outer exiting stream. In Figure 8 for a large value of transfer units, \( N = 20 \) and \( \alpha = 0 \), the temperature profiles are quite irregular, and the entering stream loses heat to the exiting stream through its outer wall over most of the second and third half-turns.

For spiral 3, which consists of two turns for flow in each direction, and three total turns for heat transfer, the figure of merit for negligible heat losses is given by

\[
E = \left[ 24 \left( N + 2\sqrt{2} \right) e^{\sqrt{2}N/2} + \left( \frac{2N}{3} \right) e^{\sqrt{2}N/3} + \left( N + 2\sqrt{2} \right) e^{\sqrt{2}N/6} \right] / \left[ \left( N^2 + 4\sqrt{2} + 72 \right) e^{\sqrt{2}N/2} + \left( \frac{2N^2}{3} - 48 \right) e^{\sqrt{2}N/3} + \left( N^2 + 4\sqrt{2} + 72 \right) e^{\sqrt{2}N/6} \right]
\]

As illustrated in Figure 7, \( E \) for spiral 3 goes through a maximum of 1.82 at \( N = 3.9 \) and approaches zero as \( N \) increases. The corresponding temperature profiles for \( N \) less than, equal to, and greater than the optimal value are plotted in Figure 9. The behavior is qualitatively similar to that for spiral 2, except that heat is lost outwardly from the entering stream over the entire inner turn and a half. This difference is associated with the relative locations of the inlet and exit for the entering stream, which are the same for spirals 1 and 3 but opposite for spiral 2.

## Page 6

Solutions are not possible with MACSYMA for more than three turns of heated surface with the outer inlet and exit on opposite sides. Solutions are possible, however, for up to five turns of heated surface if the outer inlet and exit are on the same side of the spiral, because energy balances can then be written for full turns rather than half turns. The behavior for one turn with the inlet and exit at the same angular position, labeled spiral 6 in Figure 6, is, for the idealized conditions postulated herein, the same as that for a true countercurrent exchanger with equal rates of flow. For negligible heat losses to the surroundings

\[
\frac{t - T_1}{T_3 - T_2} = xN \tag{24}
\]

\[
\frac{T - T_1}{T_3 - T_2} = 1 + xN \tag{25}
\]

\[
E = N \tag{26}
\]

For heat losses from the ends

\[
\frac{t - T_1}{T_3 - T_2} = \frac{e^{\beta N x} - e^{-\beta N x}}{\beta (e^{\beta N} + e^{-\beta N}) + \alpha (e^{\beta N} - e^{-\beta N})} \tag{27}
\]

\[
\frac{T - T_1}{T_3 - T_2} = \frac{\beta (e^{\beta N x} + e^{-\beta N x}) + (\alpha + 1)(e^{\beta N x} - e^{-\beta N x})}{\beta (e^{\beta N} + e^{-\beta N}) + \alpha (e^{\beta N} - e^{-\beta N})} \tag{28}
\]

\[
E = \frac{1}{\beta \coth \{\beta N\} + \alpha} \tag{29}
\]

where \(\beta = [\alpha (2 + \alpha)]^{1/2}\). This expression for \(E\) increases monotonically with \(N\) from \(N\) to \(1/(\alpha + \beta)\) for any \(\alpha\). Equations 27-29 are also applicable for a parallel-plate exchanger, such as that illustrated in Figure 10, if

\[
\alpha = U_s / U \tag{30}
\]

A plot of \(E\) as a function of \(N\) is shown in Figure 11 for \(\alpha = 0, 0.01, 0.1, \text{and } 1\).

For spiral 4 with two turns in each direction for flow and three turns of surface for heat transfer, just as for spiral 3, but with all of the inlets and outlets at the same angular

## Page 7

temperature of the entering stream and of the outer exiting stream are equal or almost equal on the mean. As a consequence, the area for heat transfer to the entering stream is effectively reduced to that of the inner wall; that is, it is cut in half. The number of transfer units \(N\) as defined herein is based on the active area for heat transfer through both walls. This definition was chosen in order that the figure of merit \(E\) converges to that for a true countercurrent exchanger for \(N \to 0\). In a true countercurrent exchanger, as illustrated in Figure 10 and for spiral 6 in Figure 6, heat is transferred to the entering stream through only one of the two walls. If a double-spiral exchanger is compared with a true countercurrent exchanger on the basis of only the inner wall of the entering passage, \(N\) is reduced by a factor of 2 and all of the curves of \(E\) versus \(N\), except for the true countercurrent exchanger (spiral 6) are shifted to the left by that factor. For small \(N\) the double-spiral exchanger then has a higher value of \(E\), and for the optimal value of \(N\), an equal or only slightly lower value.

The existence of a maximum in \(E\) for a finite value of \(N\) means that a further increase in the overall heat-transfer coefficient, a further increase in the average circumference of the turns, or a further decrease in the mass rate of flow will actually degrade the performance. This aspect of the behavior is particularly significant because it is counterintuitive. Also, the existence of an optimal value of \(N\) implies a criticality in the design and operation of a double-spiral exchanger.

The occurrence of a finite asymptotic value of \(E\) for increasing \(N\) is shown above to depend on the relative location of the inner and outer inlets and exits. The necessary condition for a finite asymptotic value of \(E\) appears to be the location of the inner and outer inlets at the same angular position. This result is of less practical importance than the confirmation of the existence of an optimal value of \(N\) but is nonetheless of intrinsic interest. The asymptotic values of \(E\) for large \(N\), which follow directly from the solutions in closed form, are difficult if not virtually impossible to determine by finite-difference calculations, as already noted by Strenger et al. (1990).

The temperature distributions shown in Figures 8, 9, 13, and 14 for spirals 2, 3, 4, and 5, respectively, are surprisingly irregular. Such behavior is primarily a consequence of the crossover in temperature, if one occurs, but also a result of heat transfer on only one side of two half-turns or one complete turn of both the entering and exiting streams, depending on the location of the inlets and outlets. As the number of turns increases, the irregularities arising from the outer and inner channels and half-channels which experience heat transfer on only one side becomes less significant, as suggested by the temperature distributions for spiral 5, and can be expected to be confined to the outer and inner turn or two. The temperature differences for the intermediate turns can be expected to be relatively uniform, although not of course equal on the inner and outer sides of a passage.

**Effect of Idealizations in the Model.** The solutions derived herein are applicable for any \(N = UA/wc\) insofar as the product \(UA\) does not vary through the exchanger. Changes of \(E\) with \(N\) per the equations and curves herein can be implemented by varying \(A\), \(w\), and/or \(U\) and do not necessarily reflect a single change in operating conditions or design. For example, for a given design, a point on a curve of \(E\) versus \(N\) at large \(N\) may correspond to laminar flow whereas a point on the same curve at small \(N\) may correspond to turbulent flow owing to a larger value of \(w\). Similarly, the same point on a curve may correspond to

## Page 8

laminar flow for one geometry and to turbulent flow for another.

In practice, some variation in UA through the exchanger can be expected owing to development of the velocity profile and the dimensionless temperature profile, to changes in the ratio of the heat flux densities on the opposing sides of a channel, and to intensification of the degree of secondary motion and a decrease in the area per unit distance in the inward direction. These deviations from ideality can be expected to be most significant near the ends of the passages and for heat exchangers with a high degree of curvature (a small core).

Radiative transfer, which was neglected completely in the modeling, can be reasoned to decrease the performance, i.e., to lower \( E \), since some energy is then transferred outward from the core to the periphery without increasing

## Page 9

the temperature of the entering fluid proportionately. Accounting for radiation would grossly complicate the analysis, not only due to the fourth-power dependence on temperature, but also because energy balances would then need to be written for the walls as well as for the fluid streams. Energy balances for the walls were avoided in the above modeling by the implicit invocation of Ohm's law for heat transfer from one stream to another, i.e., by the use of an overall local coefficient for convective heat transfer. In their rigorous form the energy balances for the walls would be integrodifferential equations. The integrals might, however, be avoided by neglecting the variation in the temperature of an opposing wall over the field of view of any point on the surface, including reflections. In any event, neglect of radiative transfer was obviously necessary to obtain solutions in closed form. Although the neglect of radiation results in an overestimate of \(E\), particularly for operation at high temperatures, the dependence of \(E\) on \(N\), \(\alpha\), and the location of the inlets and outlets would not be expected to change qualitatively.

The analyses herein imply axial uniformity in the temperature of the fluid and walls and in the velocity of the fluid. Some axial gradient in temperature must exist owing to the heat losses from the end walls and the lower velocity in their vicinity. Some loss in heat transfer between the fluid streams must result, but such minor effects can probably be compensated for by a slight increase in the effective overall heat-transfer coefficient from the fluid through the end walls to the surroundings. A more severe effect is radial conduction in the end walls owing to the temperature gradient from the core to the outer curved surface. The process degrades the performance as does thermal radiation. The above-mentioned heat-transfer coefficient for heat losses may be increased for compensation.

Heat losses from the outer curved surface to the surroundings were neglected in the modeling because their accounting precludes the attainment of solutions in closed form for double-spirals of multiple turns. Conventional wisdom suggests that heat losses from an exchanger can be reduced to perhaps 5% of the heat transferred by the use of thermal insulation on the external surface. A much lower fractional of less than say 1% would be expected for a double-spiral exchanger since the outer surface is at a relatively low temperature. However, in most of the applications cited for double-spiral exchangers, the relevant measure of the heat losses is as a fraction of the heat input at the core rather than as a fraction of the heat transferred. The fractional heat loss on the conventional basis is thereby multiplied by \(E\). For an exchanger of many turns, for which \(E\) may be as high as 10 or 20, even a 1% loss on the conventional basis would be very significant. Accordingly, heat losses from the outer curved surface, although not significant in the exchangers of a limited number of turns and hence a small value of \(E\) as analyzed herein, should also be taken into account, presumably by numerical analysis, for exchangers of many turns and large \(E\).

Comparisons with Prior Solutions. The numerical solutions of Chowdhury et al. (1985) incorporate all of the idealizations made herein except that curvature was taken into account in the area per turn by choosing the ratio of the width of a passage to the inner diameter \(d/r\) to be 0.06. However, they assert that these results differed by less than 1% from those in which curvature was neglected. Their calculations were for all combinations of \(n_r = 3, 4, 6, 8, 12,\) and 16 and \(N = \frac{1}{2}, 1, 2, 3, 4, 5, 6, 7, 8, 9,\) and 10, with inlets and exits both as in spiral 1 and spiral 4. Their tabulated values agree closely with the predictions of the expressions herein insofar as the conditions coincide. However, the predictions of eq 6 differ considerably from the solutions herein even over its purported range of validity, particularly when the comparison is made in terms of \(E\) rather than \(F\). Equation 6 does not predict a maximum in \(E\) even when one occurs within its purported range of validity. Finally, the predicted dependence of \(F\) on \(N/n_r\) alone is refuted by the solutions herein, even within its purported range of validity.

The numerical solutions of Cieslinski and Bes (1983) appear to incorporate the same idealizations as made in the closed-form solutions herein. Their results, which are for an opposing outer inlet and exit, are presented graphically in plots equivalent to \((N/(1+N)) - (E/(1+E))\) versus \(N\) from 0 to 6 with \(n_r = 2, 4, 6, 8, 12,\) and 16 as a parameter. These values appear to be in only fair agreement with eq 23, which represents the only condition of overlap. Cieslinski and Bes assert that the behavior of the double-spiral differs negligibly from that for a true countercurrent exchange since their maximum computed value of \((N/(N+1)) - (E/(E+1))\), which occurs for \(n_r = 2\) and \(N = 6\), is only 0.16. This comparison is somewhat misleading in that the corresponding values of \(E\) for the double-spiral and the true countercurrent exchanger are 2.26 and 6, respectively.

The anomalous behavior (the absence of a maximum) for spiral 4 with no heat losses is apparently an artifact of the small portion of the heat-transfer surface for which a crossover in temperature occurs.

No prior solutions were identified that take heat losses to the surroundings into account.

Conclusions

For double-spiral heat exchangers of several turns operated with heating at the core and reversed flow, an op-

## Page 10

timal value of the number of transfer units, \(N\), exists for which the figure of merit, \(E\), is a maximum. For very large \(N\) the figure of merit may approach zero or a finite value, depending on the configuration of the inlets and exits.

For double-spiral exchangers of only a few turns, the temperature profiles are very irregular. As the number of turns increases, this irregularity is confined to the outer and inner turns.

In the idealized case of negligible heat losses to the surroundings, the performance of a double-spiral heat exchanger is inferior to that of a true countercurrent exchanger for the same number of transfer units. If the number of transfer units is based on the total surface area through which heat is transferred, the maximum value of \(E\) for a double-spiral exchanger is approximately half that for a true countercurrent exchanger.

If realistic losses of heat to the surroundings are taken into account the figure of merit for a true countercurrent exchanger approaches a fairly constrained asymptotic value as \(N\) increases, whereas the figure of merit of a double-spiral exchanger at the optimal value of \(N\) increases indefinitely as the number of turns is increased. This superior performance results from the exposure of only the outer curved surface and the end walls of the double spiral to the surroundings as compared to the entire surface for the true countercurrent exchanger. Although the comparisons herein are with a parallel-plate, countercurrent exchanger, the same relative behavior would be expected for a conventional double-pipe exchanger.

Prior investigators, other than Strenger et al. (1990), apparently overlooked the existence of an optimal rate of flow (an optimal number of transfer units) because of confinement of their studies, both experimental and theoretical, to values of \(N\) less than that required for such behavior. This limitation of prior work to small values of \(N\) was because of the perceived thermodynamic advantage of attaining a value of \(F\) which does not differ greatly from unity. However, as indicated by eq 20, a small value of \(N\) limits the maximum rise in temperature which can be attained. The rise in temperature is more important than the thermodynamic efficiency in the applications cited herein, such as catalytic incineration.

The derivation of solutions in closed form for idealized conditions is demonstrated in this instance to reveal qualitative and even quantitative aspects of behavior which were not apparent from experimental work and numerical solutions for discrete conditions.

The MACSYMA code proved useful even though the conditions for which solutions could be obtained were quite restrained.

The choice of variables for presentation of the results proved critical in this instance. The insensitivity of the correction factor \(F\) and the effectiveness \(\epsilon\) as compared to the figure of merit \(E\) was responsible in part for the failure of prior analysts to detect the optimal value of \(N\) even though it was encompassed in their computations. Furthermore, the choice of \(F\) as a dependent variable is responsible for the somewhat misleading correlation of computer values by eq 6, and the choice of \(\epsilon\) is responsible for the erroneous conclusion that the behavior of double-spiral exchangers does not differ significantly from true countercurrent ones.

Acknowledgment

This work was supported by the National Science Foundation under SBIR Grant ISI 8619609. We appreciate the perceptive and constructive comments of all three reviewers.

Nomenclature

\(A\) = total area for heat transfer between fluid streams, \(m^2\)  
\(a\) = mean radius of spiral, \(m\)  
\(a_0\) = inner radius of spiral, \(m\)  
\(c\) = specific heat capacity, \(J/(kg \cdot K)\)  
\(d\) = spacing between spiral walls, \(m\)  
\(E = (T_2 - T_1)/(T_3 - T_2)\) = thermal figure of merit  
\(F = wc(T_2 - T_1)/UA(\Delta T)_{\text{lm}}\) = correction factor for deviation from log-mean temperature difference  
\(l\) = axial length of double spiral, \(m\)  
\(N = UA/wc\) = number of thermal transfer units  
\(n_f\) = number of turns through which entering (and exiting) fluid passes  
\(n_m\) = number of turns of metal in double spiral  
\(n_q\) = number of turns through which heat is transferred from one fluid stream to the other  
\(q\) = heat flux imposed at core, \(W\)  
\(w\) = mass rate of flow, \(kg/s\)  
\(T\) = local mixed-mean temperature of exiting stream, \(K\)  
\(T_1\) = ambient temperature, \(K\)  
\(T_2\) = temperature of stream entering the core, \(K\)  
\(T_3\) = temperature of stream leaving the core, \(K\)  
\(T_4\) = temperature of stream leaving the double spiral, \(K\)  
\(t\) = local, mixed-mean temperature of entering stream, \(K\)  
\(T' = (T - T_1)/(T_3 - T_2)\) = dimensionless, local, mixed-mean temperature of exiting stream  
\(t' = (t - T_1)/(T_3 - T_2)\) = dimensionless, local, mixed-mean temperature of entering stream  
\((\Delta T)_{\text{lm}}\) = logarithmic-mean temperature difference between the entering and exiting streams  
\(X\) = number of turns through spiral  
\(x\) = fraction distance through a turn of the double spiral traveled by the entering stream  
\(U\) = local, overall coefficient of heat transfer between adjacent fluid streams, \(W/(m^2 \cdot K)\)  
\(U_s\) = local, overall coefficient of heat transfer between a fluid stream and the surroundings, \(W/(m^2 \cdot K)\)  

Greek Symbols

\(\alpha = 2dU_s/lU\) for ends of double spiral, \(= U_s/U\) for parallel-plate exchanger  
\(\beta = [\alpha(2 + \alpha)]^{1/2}\)  
\(\epsilon = (T_2 - T_1)/(T_3 - T_1)\) = thermal effectiveness of a double-spiral heat exchanger  

Subscripts

\(c\) = colder (entering) stream  
\(\min\) = minimum value  

Appendix

Spiral 1 with heat losses from ends:

\[
E = [(-2e^{2TN} - 2)\alpha^2 e^{TN} + (-4e^{2TN} - 4)\alpha e^{TN} + (-2e^{2TN} + 2)\alpha^{3/2}\sqrt{\alpha} + 2e^{2TN} + (-2e^{2TN} + 2)\sqrt{\alpha}e^{TN} - e^{3TN} + 2e^{2TN} - e^{TN}]/([-2e^{2TN} - 2)\alpha^2 e^{TN} + (-4e^{2TN} - 4)\alpha e^{TN} + (-2e^{2TN} + 2)\alpha^{3/2}\sqrt{\alpha} + 2e^{2TN} + (-2e^{2TN} - 2)\alpha^2 e^{TN} + (2e^{2TN} - 2)\sqrt{\alpha}\sqrt{\alpha} + 2e^{3TN/2} - e^{3TN} + 2e^{2TN} - e^{TN}]
\]

## Page 11

where here only

\[ \Gamma = \sqrt{\alpha(\alpha + 2)} \]

Spiral 4 with heat losses from ends:

\[ E = \left\{ \left[ \left( \frac{15\sqrt{3} + 18}{5} \right)N + 18\sqrt{3} + 18 \right] e^{(12 + 2\sqrt{3})5N} + \left( \frac{24\sqrt{3}}{5} N - 36 \right) e^{(11 + 2\sqrt{3})5N} + \left( \frac{15\sqrt{3} - 18}{5} \right)N - (18\sqrt{3} - 18) e^{(2\sqrt{3})5N} + \left( \frac{24\sqrt{3}}{5} N + 36\sqrt{3} \right) e^{(12 + 3\sqrt{3})5N} + \left( \frac{24\sqrt{3}}{5} N - 36\sqrt{3} \right) e^{(3\sqrt{3})5N} + \left( \frac{15\sqrt{3} - 18}{5} \right)N + 18\sqrt{3} - 18 \right] e^{(2\sqrt{3})5N} + \left( \frac{24\sqrt{3}}{5} N + 36 \right) e^{(1\sqrt{3})5N} + \left( \frac{15\sqrt{3} + 18}{5} \right)N - (18 - \sqrt{3} + 18) \right\} \]

\[ \left\{ \left[ \left( \frac{6\sqrt{3} + 6}{5} \right)N + 5\sqrt{3} + 6 \right] e^{(12 + 2\sqrt{3})5N} + \left( \frac{8\sqrt{3} - 12}{5} \right)N e^{(11 + 2\sqrt{3})5N} + \left( \frac{6 - 6\sqrt{3}}{5} \right)N + 5\sqrt{3} - 6 \right] e^{(2\sqrt{3})5N} + \left( \frac{12\sqrt{3}}{5} N + 8\sqrt{3} \right) e^{(12 + 3\sqrt{3})5N} + \left( \frac{12\sqrt{3}}{5} N - 8\sqrt{3} \right) e^{(3\sqrt{3})5N} + \left( \frac{6\sqrt{3} - 16}{5} \right)N + 5\sqrt{3} - 6 \right] e^{(2\sqrt{3})5N} + \left( \frac{12\sqrt{3}}{5} N + 8\sqrt{3} \right) e^{(1\sqrt{3})5N} + \left( \frac{6\sqrt{3} + 6}{5} \right)N + (5\sqrt{3} + 6) \right\} \]

Spiral 6 double-pipe with heat losses:

\[ E = \frac{e^{2N\sqrt{3}} - 1}{(\alpha + \sqrt{\Delta})e^{2N\sqrt{3}} + (-\alpha + \sqrt{\Delta})} \]

where here only

\[ \Delta = \alpha^2 + 2\alpha \]

Literature Cited

Bes, T. Eine Methode der thermischen Berechnung von Gegen- und Gleichstrom-Spiralwärmeaustauschen. Wärme-Stoffübertragung 1987, 21, 301-309.

Buonopane, R. A.; Troupe, R. A. Analytical and Experimental Studies in a Spiral Heat Exchanger. Proc. Fourth Int. Heat Transfer Conf. (Paris-Versailles) 1970, 1, 1-11 (paper HE 2.5).

Chowdhury, K.; Linkmeyer, H.; Bassiouny, K.; Martin, K. Analytical Studies on the Temperature Distribution in Spiral Plate Heat Exchangers: Straightforward Design Formulae for Efficiency and Mean Temperature Difference. Chem. Eng. Process 1985, 19, 183-190.

## Page 12

### Decay of Turbulence in a Tube following a Combustion-Generated Step in Temperature

**Lance R. Collins† and Stuart W. Churchill***

*Department of Chemical Engineering, University of Pennsylvania, Philadelphia, Pennsylvania 19104*

An essentially abrupt change in temperature owing to thermally stabilized combustion produces a correspondingly abrupt decrease in Reynolds number from the 3000–6000 range down to 650–1550 for an ethane–air flame in a 9.5-mm channel. Since the Reynolds number downstream from the flame front is below the transitional value for a tube (approximately 2100), the turbulence decays with distance from the flame front. The decay of turbulence and the consequent development of a parabolic velocity profile were investigated theoretically using a modified \(k-\epsilon\) model of Jones and Launder. The predictions of the velocity at the centerline and axial gradient of pressure are in qualitative agreement with experimental results throughout the system, although the predicted approach to the asymptotic value for laminar flow was faster than that which was observed. This discrepancy identifies a nonphysical characteristic of the modified \(k-\epsilon\) model which was utilized in the current study.

### Introduction

Theoretical and experimental studies of the laminarization of turbulent flows go back to the early investigations of the decay of turbulence behind a screen in a wind tunnel (for a review of that behavior see Batchelor (1953) or Hinze (1975)). Because the kinetic energy of turbulence is continually being degraded to thermal energy as a result of viscous dissipation, there must be a mechanism to convert continually the energy of the mean flow. Since the mean flow behind screens in wind tunnels is generally uniform, and does not include a mechanism for producing additional turbulent kinetic energy, the preexisting energy decays. This decay is usually modeled in terms of a power law in space (or equivalently in time if the frame of reference is moving at the mean velocity). Wall-bounded flows have also been observed to laminarize under certain circumstances. Perhaps the most important example is boundary layer flow undergoing an acceleration due to a favorable pressure gradient (e.g., Patel and Head (1968), Launder and Jones (1969), Jones and Launder (1972a,b), Narasimha and Sreenivasan (1973, 1979), and more recently Spalart (1986)). Examples of accelerated boundary layers include external flows over curved surfaces and internal flows in converging ducts. The dimensionless grouping that is usually assumed to control laminarization is the parameter of acceleration \(K\). If \(K\) is greater than \(3 \times 10^{-6}\), the boundary layer will generally revert to a laminar one, implying a decrease in thickness, thereby resulting in very different rates of heat and mass transfer to the surface.

The laminarization of internal flows has also been studied. For example, laminarization of fully developed turbulent flow of a gas in a tube heated at the wall was investigated by McEligot et al. (1970). In this case, the flow laminarizes because the viscosity of the gas increases with temperature and thereby causes the Reynolds number to decrease. They showed that the parameter which determines whether the flow will laminarize is closely related to the parameter of acceleration, \(K\), thereby relating the laminarization in their system to that of the accelerated boundary layer. Laminarization in the thermally stabilized burner (TSB) is closely related to that in the heated pipe of McEligot et al. (1970). However, before discussing the process of interest further, it is worthwhile to provide a general description of thermally stabilized combustion.

The TSB consists of one or more ceramic tubes 1 cm or greater in diameter, through which premixed ethane and air are fed at one end and hot burned gases exit at the other. Separating the cold reactants from the hot products is a very thin (on the order of millimeters) zone of reaction whose axial location for a fixed fuel/air ratio and rate of flow is determined by an overall energy balance. All combustors recirculate some of the energy released by the reactions back to the cold reactant gases, heating them to the point of ignition. Typically this thermal feedback is accomplished by physical backmixing between burned products and unburned reactants as, for example, with a bluff-body stabilized flame. The TSB, by contrast, accomplishes this thermal feedback by two mechanisms that involve the wall of the channel. Energy from the hot products of combustion downstream from the flame front convects to the wall, which in turn radiates (\(\sim 60\%\)) and...

