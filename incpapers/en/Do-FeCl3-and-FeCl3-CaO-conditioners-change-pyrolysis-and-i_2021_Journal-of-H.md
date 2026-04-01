## Page 1

Journal of Hazardous Materials

Do FeCl₃ and FeCl₃/CaO conditioners change pyrolysis and incineration performances, emissions, and elemental fates of textile dyeing sludge?

Jingyong Liu a,*, Limao Huang a, Huihuang Zou a, Wuming Xie a, Deniz Eren Evrendilek b, Guangqian Luo c, Yoshihiko Ninomiya d

a School of Environmental Science and Engineering, Guangdong University of Technology, Guangzhou 510006, China
b Department of Computing Science, Simon Fraser University, BC V5A 1S6, Canada
c State Key Laboratory of Coal Combustion, Huazhong University of Science and Technology, Wuhan 430074, China
d Department of Applied Chemistry, Chubu University, Kasugai, Aichi 4878501, Japan

ABSTRACT

The pyrolysis and incineration performances of sulfur-rich textile dyeing sludge (TDSS) were determined in response to the additions of FeCl₃ or FeCl₃ + CaO. The emissions of eight air pollutants from the incineration and pyrolysis were systematically identified. The 3-to-8% FeCl₃ additions increased the comprehensive combustibility index by 2.14 and 1.62 times, respectively, as opposed to the 5-to-10% FeCl₃ + 8-to-15% CaO additions. The CaO addition inhibited the TDSS incineration, while the FeCl₃ addition increased HCl emission. NOₓ, SO₂, and H₂S emissions decreased significantly and increased between 600 and 950°C. SO₂ and NOₓ emissions rose with FeCl₃ but FeCl₃ + CaO. FeCl₃ catalyzed NOₓ, while CaO retained SO₂. The main pyrolysis gas/liquid products were alkane, alkenes, nitrile, heterocyclic compounds, benzene, and its derivatives. Benzene and its derivatives accounted for 55.33% of the control group and 42.25-57.23% of the treatment groups. The FeCl₃ and FeCl₃ + CaO additions did not significantly influence the pyrolysis products. The measured versus thermodynamically simulated SO₂ and HCl emissions were consistent. Neural network-based simultaneous optimizations of the nonlinear dynamics of eight kinds of gases pointed to 50% and 14.4% reductions in the emissions and the pyrolytic temperature, respectively, with the 3% FeCl₃ relative to the control.

1. Introduction

The rapid growth rate of the printing and dyeing industries, their associated textile dyeing sludge (TDS) with its complex components, heavy metals, organic pollutants, and pathogens, and the strict emission regulations all create an important window of opportunity to feed TDS as a more ecofriendly feedstock to a circular economy (Feng et al., 2015; Chen et al., 2020). 0.4-8 million tons of municipal sludge are estimated to be treated annually in China, Canada, Japan, and USA (Protection, 2014; Yergea et al., 2016). Among the conventional disposal methods of TDS (Chen et al., 2020), incineration has grown widespread owing to its practical contributions to reduced burning of fossil fuels, diversification of energy resources, waste reduction, and energy generation (Zhang et al., 2021).

Currently, the conventional mechanical dehydration of TDS generates mud cakes with a moisture content of ≥ 80%, far from meeting the drying requirements of transportation (< 50%), landfill (< 60%), and self-sustained (co-)combustions (< 50%) (Zhang et al., 2021; Valderrama et al., 2013). In the sludge-drying process, the combination of a conditioner + a high pressure filter is commonly applied to further dewater sludge so as to co-combustion or landfill it (Liu et al., 2016). The deep dewatering of sludge requires a large quantity of chemical conditioners such as FeCl₃, AlCl₃, polyferric chloride (PFC), polyaluminum chloride (PAC) (Guo et al., 2019), FeSO₄, Al₂(SO₄)₃, polyaluminum sulfate (PAS), polyferric sulfate (PFS) (Wu et al., 2017), CaO (Yi et al., 2019), and polyacrylamide (PAM) (Yang et al., 2017). Not only do these additions increase the residues in the dehydrated sludge but also form new chemical substances, thus changing their thermochemical properties and pollutant emissions (Bedia et al., 2017).

FeCl₃ and CaO as the conditioners were shown to alter the mineral contents and forms and thermal physicochemical property of TDS (Folgueras and Díaz, 2010). The addition of their combinations to dewatered municipal sludge was reported to improve its incineration performance (Zeng et al., 2015). The FeCl₃ addition produced and

## Page 2

Table 1
Additions of FeCl₃ and FeCl₃ + CaO conditioners on the basis of 1000 g dry TDSS.

| Conditioner | Control | FeCl₃ | FeCl₃ + CaO |
|------------|---------|-------|--------------|
| Sample     | YR      | F3    | F5           | F8           |
| Fraction (%) | 0       | 3     | 5             | 8             |
| Quantity (g/kg) | 0 | 37.76 | 62.94 | 100.70 |

decomposed Fe(OH)₃ flocculation into Fe₂O₃ during the incineration and pyrolysis processes which in turn catalyzed NOₓ, SO₂, and HCl emissions (Folgueras et al., 2013). CaO was demonstrated to absorb the flue gases such as SO₂ and N₂O (Zhang et al., 2017) and to exhibit a better removal efficiency for SO₂ with alkali metal ions during the sludge incineration (Wang et al., 2015). The average desulfurization efficiency of Ca- and bio-based sorbents was found to be almost 100% under the optimal conditions related to the gas mass ratio and velocity (Li et al., 2014).

The increased incineration temperature was found to elevate SO₂ and HCl emissions from municipal sludge with FeCl₃ + CaO (Liu et al., 2016). FeCl₃ was emphasized as a dual-function catalyst that converted S and N to SO₃ and NOₓ, respectively, and adsorbed the flue gases of the coal combustion (Asami and Ohtsuka, 1993). Fe₂O₃ was pointed out to promote the cracking of tar and volatiles during the sludge (co-)pyrolysis (Virginie et al., 2012). CaO-promoted cracking of tar during the pyrolysis of municipal sludge was concluded to grow H₂ and CO yields, to reduce NOₓ emissions, and to promote N₂ emission (Liu et al., 2016). Sludge ash together with Fe²⁺/H₂O₂ and CaO was stated to lead to more Fe- and Ca-containing compounds, thus enriching the ability of gasification ash as an adsorbent to remove S and N-containing pollutants (Yi et al., 2019).

The two- or multiple-way interactions among the physicochemical properties of a given feedstock, the additives, the operational settings, ash minerals, emissions, and by-products need to be considered so that the thermochemical conversion process can be controlled in terms of environmental and economic sustainability. The real-time industrial applications require the accurate, timely, and feasible responses and fixes which in turn entail automation with an adequate computational complexity, in particular, when the process management and optimization involve the multiple, dynamic, and non-linear relationships, as with the thermochemical conversions. The artificial intelligence (AI) and machine-learning (ML) algorithms are the adaptive tools to establish the coupled link among computation, communication, and control without having to mechanistically disentangle the causal relationships between inputs and outputs. In other words, not only does AI- and ML-based automation manage the command-control communication but also emanates dynamically adaptive properties to the changing conditions from a big stream of multi-factorial data (Atsonios et al., 2020). One such automation may significantly benefit the process optimization of combustion, gasification, pyrolysis, anaerobic digestion, and hydrothermal conversion in wastewater processing and treatment plants, refineries, or heat and power plants (Kabugo et al., 2020). This is true, in particular, given the projected global rise of municipal solid waste from 2.01 billion tons in 2017–3.40 billion tons by 2050 (Kaza et al., 2018), whose large fraction needs to be fed back into circular economies as the useful feedstocks. For example, the adoption of such an automation system was estimated to result in an annual economic revenue of about US$ 51,000 for wastewater treatment systems at the metropolitan area of São Paulo City (Gomes et al., 2020). The lack of such automation systems resulted in the terminations of a fluidized-bed pyrolyzer with a bio-oil production capacity of 100 tons/day operated by the University of Waterloo and another plant in Guelph with a bio-oil production capacity of 200 tons/day in Canada (Venderbosch and Prins, 2010).

The previous studies have focused on the characterization of the incineration and pyrolysis behaviors of dehydrated TDS. The knowledge gap about the effects of single (FeCl₃) and combined (FeCl₃+CaO) conditioners on the performances, products, emissions, and AI-based optimization of the TDS incineration and pyrolysis still remains to be filled. This helps to provide the basis for better understanding and managing the process controls on the optimization of the operational settings, emission reduction, and by-product improvement. The objective of this experimental study was three-fold: (1) to characterize the incineration and pyrolysis performances and gaseous products of sulfur-rich TDS (TDSS) treated with (out) four FeCl₃ and three FeCl₃+CaO; (2) to simulate elemental (S, Cl, Fe, and Ca) fates in interaction with (out) incinerated TDSS minerals; and (3) to jointly optimize the dynamic, nonlinear responses of eight kinds of pyrolytic gas products.

2. Materials and methods

2.1. Sample preparation and characterization

Raw TDSS used in the experiments were sampled from a pre-filtering unit of a printing and dyeing plant in the Panyu district of Guangzhou in China. The single or combined additions of the FeCl₃ or FeCl₃ + CaO conditioners to the raw TDSS (control) samples were conducted to further dewater the control samples (Table 1). The seven treatments and their preparations are shown in Table S1.

TDSS was press-filtered via a plate-and-frame type filter press (Shandong, JingJin XAY0.5/250-U) (Fig. 1). The press filtration was applied keeping the pressure at 0.8 MPa until the waste liquid was out of the drum (Liang et al., 2015). Press-filtered sludge cake was dried at 105 °C for 48 h, crushed via a pulverizer, grinded in an agate mortar, and screened through a 120-mesh sieve. The resultant samples were maintained at 4 °C for the subsequent experiments. The proximate analysis,

## Page 3

Table 2

Ultimate, proximate, calorific value, and ash composition analyses of samples on an air-dried basis.

| Ultimate and calorific value | Qnet, \( \text{d}^3 \) (MJ·kg\(^{-1}\)) |
|-----------------------------|---------------------------------|
| Sample \( C (\%) \) | \( H (\%) \) | \( O^2 (\%) \) | \( N (\%) \) | \( S (\%) \) |
| YR \( 16.51 \) | 2.703 | 70.994 | 1.93 | 7.863 | 7.11 |
| F3 \( 17.32 \) | 2.662 | 71.560 | 2.10 | 6.358 | / |
| F5 \( 17.46 \) | 2.710 | 71.140 | 2.11 | 6.580 | / |
| F8 \( 17.13 \) | 2.695 | 71.600 | 2.07 | 6.505 | / |
| F10 \( 17.26 \) | 2.810 | 72.310 | 2.08 | 5.540 | / |
| F5C10 \( 15.59 \) | 2.576 | 74.796 | 1.72 | 5.318 | / |
| F5C15 \( 14.71 \) | 2.590 | 75.770 | 1.51 | 5.420 | / |
| F8C15 \( 14.45 \) | 2.491 | 76.139 | 1.52 | 5.400 | / |

Ash composition \((\%)\)

| Sample \( \text{Na}_2\text{O} \) | \( \text{MgO} \) | \( \text{P}_2\text{O}_5 \) | \( \text{Al}_2\text{O}_3 \) | \( \text{SiO}_2 \) | \( \text{K}_2\text{O} \) | \( \text{CaO} \) | \( \text{TiO}_2 \) | \( \text{MnO} \) | \( \text{Fe}_2\text{O}_3 \) |
|-----------------------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|
| YR \( 0.08 \) | 0.29 | 0.41 | 2.82 | 4.35 | 0.05 | 11.61 | 0.39 | 0.10 | 23.91 |
| F3 \( 0.14 \) | 0.33 | 0.43 | 3.05 | 4.73 | 0.05 | 12.88 | 0.42 | 0.10 | 25.73 |
| F5 \( 0.09 \) | 0.30 | 0.40 | 3.72 | 4.34 | 0.07 | 11.69 | 0.39 | 0.08 | 23.07 |
| F8 \( 0.09 \) | 0.27 | 0.40 | 2.77 | 4.37 | 0.09 | 10.98 | 0.39 | 0.10 | 23.80 |
| F10 \( < 0.1 \) | 0.30 | 0.43 | 2.97 | 4.52 | 0.06 | 11.81 | 0.41 | 0.11 | 25.83 |
| F5C10 \( < 0.1 \) | 0.42 | 0.34 | 2.44 | 3.95 | 0.04 | 20.37 | 0.30 | 0.07 | 22.59 |
| F5C15 \( < 0.1 \) | 0.42 | 0.35 | 2.43 | 3.92 | 0.03 | 20.72 | 0.30 | 0.07 | 21.49 |
| F8C15 \( 0.37 \) | 0.40 | 0.45 | 3.10 | 4.70 | 0.12 | 14.00 | 0.43 | 0.10 | 26.09 |

Proximate analysis \((\text{wt}\%)\)

| Moisture | Volatiles | Ash | Fixed carbon |
|----------|-----------|-----|--------------|
| YR      | 4.04      | 35.29 | 59.74        |

\(^a\) \( O \), calculated according to \( O = 100\% - C - H - N - S \); \(^b\) \( Q_{\text{net, d}} \), high calorific value.

Fig. 2. Schematic diagram of the experimental apparatus for flue gas analysis.

ultimate analyses, high calorific value, and ash compositions of the control and treatment groups are shown in Table 2.

2.2. Experimental procedures

Thermogravimetric-mass spectrometry (TG-DTA-PIMS 410/S, Japan, TG-MS) tests were carried out at a heating rate of \( 20^\circ C/\text{min} \) from room temperature to \( 1000^\circ C \). The sample weight in each test was about 3.5 mg, while the carrier gas was \( 80\% \text{He} + 20\% \text{O}_2 \) at a flow rate of 150 ML/min. To obtain reproducible results, one sample was chosen in three replicates from the same batch. According to the Py-GC-MS experiments, cracking occurred at \( 800^\circ C \) for 24 s in the He atmosphere in a pyrolyzer (Frontier Lab PY-2020id). The gaseous products were detected using a Thermo Trace GC Ultra-DSQI gas chromatograph with an HP-5MS column \( (30 \text{ m} \times 0.32 \text{ mm} \times 0.25 \mu \text{m}) \) and He as the carrier gas. The heating program was adjusted so as to keep the initial temperature at \( 40^\circ C \) for 2 min and raise it to \( 300^\circ C \) at \( 10^\circ C/\text{min} \) for 10 min.

The tube furnace incineration experiment was completed on a self-built incineration platform. The test platform (Fig. 2) consisted mainly of a gas supply system, a tube furnace reactor, and a flue gas detection system. The sample weight was about 200 mg in each test, while the carrier gas was air at a flow rate of 1.7 L/min. Assuming the Tianjin central tube furnace (SK2-2-130) as one-dimensional furnace, the incineration experiment was carried out at 600, 700, 800, 850, 900, and \( 950^\circ C \), while flue gas was online-monitored using a flue gas analyzer (Kane 9206, UK).

The tube furnace experiment adopted in this study followed the five

## Page 4

consecutive stages. First, the tube furnace reactor was heated to raise the temperature to the setting value and kept stable before the flue gas analyzer was turned on. Second, the air was evacuated for 180 s, and the flue gas detection was calibrated. Third, the tube furnace, the flue gas analyzer, and the flowmeter with rubber tubes were connected, and the feeding end of the corundum pipe was opened rapidly sending the corundum boat loaded with the samples into the middle of the tube reactor and closed quickly. Fourth, the data from the real-time monitoring of the flue gas analyzer were recorded at every 10 s. Finally, the experiment was stopped when the gas concentration did not change over time, and the pump was cleaned. The reaction time of each experiment was 600 s. To obtain accurate results, each sample was measured in three replicates.

2.3. Thermodynamic equilibrium simulations

The equilibrium constant and Gibbs minimum free energy methods are commonly used in dealing with complicated chemical equilibrium systems in (co)-incinerations. A thermodynamic equilibrium composition represents the most stable chemical composition within a system under a specific set of conditions. In this study, FactSage 7.1 based on the minimum free energy method was adopted to predict the evolution patterns of Cl, S, Fe, and Ca under the ideal conditions of the diverse and complex incineration systems. The simulated equilibrium composition reveals the preferred chemical speciation under a specific state which in turn suggests potential chemical reactions that may occur within the system.

A system was established to represent an incineration atmosphere whose composition was similar to that of the burner tube. In the thermodynamic equilibrium simulations, the identified elements (C, H, N, O, and S), minerals (Table 2), and conditioners (FeCl₃, and CaO+FeCl₃) were used as the inputs during the incineration. The gas and condensed phases were assumed as ideal and pure, respectively. The incineration temperature varied between 327 and 1127 °C at an interval of 50 °C, while the atmospheric pressure and excess air ratio (λ) values were set at 1.013 × 10⁵ Pa and 1.5 at the inlet of the incineration chamber, respectively. The air atmosphere was assumed to be composed (mole fractions) of 79% N₂ and 21% O₂. The final equilibrium state was obtained determining all the possible species derived from the elements of the inputs. The thermodynamic simulations served to determine the target species and their volatilization patterns under specific incineration conditions as well as to predict the possible interactions among the conditioners, the elements, and the minerals.

2.4. Statistical analysis

The variables measured in this experimental study included time (s), temperature (temp, °C), weight (mg), heating flux (HF, μV), eight flue gases expressed in intensity (A) (H₂, NH₃, HCN, NO, HCl, CO₂, NO₂, and SO₂), and the treatment groups with the 5 levels of YR (control), F3, F8, F5C10, and F8C15. First, the outliers were detected using 3 times smaller or greater the interquartile range (IQR) between the 0.1 and 0.9 quantiles. Only SO₂ had 26 values slightly past the high threshold of 1.61 × 10⁻⁷, and thus, were kept as they were. The smallest corrected Akaike's Information Criterion (AICc) was used to identify the optimal statistical distributions (Akaike, 1974) and pointed to Johnson Sb (a transformed normal distribution that models bounded distributions) (Johnson, 1949) for time, temperature, and weight; to normal 3 mixture (a mixture of three normal distributions for a multi-modal data) (Everitt, 1985) for heating flux, NH₃, HCN, NO, and CO₂; and to sinh-arcsinh (SHASH) (a normal-like distribution with asymmetry and non-normal tails) (Jones and Pewsey, 2009) for HCl, NO₂, SO₂, and H₂ (Table 3). Pearson's correlation matrix was performed to find multicollinearity between the variable pairs. Time exhibited a multicollinearity issue with temperature (r = 0.998), weight (r = -0.957), and heating flux (r = -0.596) (p < 0.0001), and thus, was retained solely along with the

## Page 5

treatment levels as the continuous and categorical predictors, respectively, in the construction of artificial neural networks (ANN) in this study (Fig. 3). Tukey HSD all-pair comparison was performed to catch the significant differences in least squares means (LSM) of the eight flue gases among the treatment levels. The existence of a significant interaction between the temperature and the treatment levels was tested using least squares fit for each flue gas. An ANN of the multiple response surfaces of the eight flue gases was constructed using the two hidden layers with 40 and 3 hidden nodes, the activation function of hyperbolic tangent (TanH), a learning rate of 0.1, and the squared penalty method (Fig. 4). A random 5-fold validation was adopted to test the predictive power of the built ANN. The ANN-based joint optimization of the multiple responses was conducted using the composite desirability (D). The relative predictor importance of the two predictors emanated from the ANN was computed according to the Monte Carlo resampling method.

3. Results and discussion

3.1. Effects of treatments on TDSS incineration behavior and performance

The (D)TG curves of the control and treatment (YR, F3, F5, F5C10, and F8C15) groups of the TDSS incineration in the air atmosphere at 20 °C/min are shown in Fig. 5. The (D)TG curves before and after the conditioners can be divided into four stages. The first stage between 30 and 128 °C was the evaporation of free and bond water, with a weight loss of 7.93%. The second stage between 128 and 600 °C was mainly the precipitation and combustion of volatiles, with a weight loss of 80.94%. The third stage between 600 and 730 °C was the decomposition of fixed carbon, with a weight loss of 9.87%. The final stage between 730 and 1000 °C was the decomposition of inorganic mineral residues such as carbonates (Peng et al., 2015), with a weight loss of 1.26%.

The incineration characteristic parameters differed significantly between the control and treatment groups (Table 4). The FeCl₃ addition significantly increased the weight loss rate (Rₚ₁) and its average (Rₚ) and decreased the residual rate (Mₚ) gradually. The FeCl₃-conditioned TDSS was burnt more fully and violently due to the decomposition of FeCl₃.

## Page 6

from TDSS as NO was in close agreement with the results by Yang et al., (2016). The significantly lower \( SO_2 \) and \( NO_x \) than \( CO_2 \) emissions were also consistent with the ultimate analysis of TDSS (Table 2). The \( H_2 \) and \( NH_3 \) evolutions had a similar ionic strength curve in the main release range of 30–600 \(^\circ\)C among the five treatments and peaked at 100 and 300 \(^\circ\)C (Fig. 6a-b), respectively. HCN and NO releases peaked between 300 and 400 \(^\circ\)C and between 300 and 500 \(^\circ\)C, respectively, due to the precipitation of volatile N (Shao et al., 2013) (Fig. 6c-d). Both HCN and \( NH_3 \) were the main precursors of \( NO_x \) (NO, \( NO_2 \), and \( N_2O \)) (Chen et al., 2015). Due to its multiple-phase catalytic properties at high temperatures, \( CaO \) catalyzed the reaction of HCN: \( 2HCN + 3H_2O \xrightarrow{CaO} CO + H_2 + CO_2 + 2NH_3 \) (Fig. 6a-b). Iron salts were also shown to react with \( NH_3 \) (Folgueras and Díaz, 2010; Liu et al., 2015). Therefore, the \( FeCl_3 + CaO \) addition reduced HCN and \( NH_3 \) emissions. The ionic strength curves of \( CO_2 \) and \( NO_2 \) exhibited a similar trend (Fig. 6f-g).

\( CO_2 \) and \( NO_2 \) emissions continued during the entire incineration process and occurred mainly between 200 and 800 \(^\circ\)C, with their three peaks at 300, 400, and 650 \(^\circ\)C corresponding to the precipitations of volatile C, volatile N, and the decompositions of fixed carbon and coke N, respectively. HCl was released mainly between 200 and 400 \(^\circ\)C peaking at 300 \(^\circ\)C (Fig. 6e). \( SO_2 \) was emitted mainly between 150 and 600 \(^\circ\)C peaking at 200 \(^\circ\)C for YR, F3, and F8 and at 300 \(^\circ\)C for F5C10 and F8C15 (Fig. 6h). This suggested that the \( FeCl_3 + CaO \) addition delayed the release temperature of \( SO_2 \) since \( CaO \) reacted with S forming more stable sulfides. The \( FeCl_3 \) addition promoted \( SO_2 \), \( NO_x \), and \( CO_2 \) emissions, while the \( FeCl_3 + CaO \) addition inhibited \( SO_2 \), \( NO_x \), and \( CO_2 \) emissions (Table 5). \( FeCl_3 \) reacted with \( H_2O \), thus generating HCl emission, considered a driver of the accelerated boiler corrosion, in the following way (Folgueras and Díaz, 2010): \( 2FeCl_3 + 3H_2O \rightarrow Fe_2O_3 + 6HCl \).

3.3. Effects of incineration temperature on \( CO, NO_x, SO_2, \) and \( H_2S \) emissions through tube furnace incineration experiments

The effects of the six temperatures (600, 700, 800, 850, 900, and 950 \(^\circ\)C) on \( CO, NO_x, SO_2, \) and \( H_2S \) emissions are illustrated in Fig. 7. The increased temperature significantly reduced \( CO \) emission which ceased at above 800 \(^\circ\)C (Fig. 7a). NO constituted 80% of \( NO_x \) emission (Fig. 7b). In this study, at below 1000 \(^\circ\)C, \( NO_x \) rarely occurred through the thermal and prompt mechanisms, which refer to the productions by the oxidation of \( N_2 \) in the combustion atmosphere at the high temperatures and by the reaction between \( N_2 \) in the combustion atmosphere and hydrocarbons in the feedstock, respectively. \( NO_x \) emissions including those from the burning of volatile and coke N occurred mainly from the fuel type of \( NO_x \), which refers to the production by the oxidation of the sample N compounds (Shao et al., 2013).

With the increased temperature, \( NO_x \) emissions declined initially and increased (Fig. 7b) probably due to the completion of volatilization (Shao et al., 2013). In the range of 600–700 \(^\circ\)C, the heterogeneous reduction reaction between coke and NO on the coke surface reduced NO into \( N_2 \) under the higher CO concentration. The reaction among NO, CO, and char occurred immediately after the NO formation (Shao et al., 2013), thus decreasing \( NO_x \) emission. The possible reactions are as follows:

\[
\begin{align*}
C + NO \rightarrow CO + 1/2N_2 \tag{2} \\
CO + NO \rightarrow CO_2 + 1/2N_2 \tag{3}
\end{align*}
\]

With the temperature rise from 700 to 950 \(^\circ\)C, \( NO_x \) emission increased slowly from 27.15 to 54.05 ppm. The reason for this may be two-fold. First, the accelerated volatiles release promoted the formation of intermediate products such as HCN and \( NH_3 \), and thus, more CNO oxidation (Czyzewski et al., 2013). Second, the reduced content of semi-char and the formation of CO (Fig. 7a) weakened the reverse reduction of \( NO_x \) into \( N_2 \). The main intermediate products of organic N

## Page 7

Table 4

Characteristic parameters of the TDSS incineration at 20 °C/min.

| Sample | \(T_i\) (°C) | \(T_p\) (°C) | \(T_{p1}\) | \(T_{p2}\) | \(T_{p3}\) | \(T_{p4}\) | \(R_p\) (%·min⁻¹) | \(R_{p1}\) | \(R_{p2}\) | \(R_{p3}\) | \(R_{p4}\) | \(R_v\) (%·min⁻¹) | \(T_b\) (°C) | \(M_r\) (%) | \(CCI\) (10⁻⁸) |
|--------|------------|------------|---------|---------|---------|---------|-----------------|---------|---------|---------|---------|-----------------|----------------|----------------|----------------|
| Control (YR) | 171.4 | 197.5 | 302.8 | 421.3 | 659.7 | 1.53 | 2.07 | 2.09 | 1.15 | 0.71 | 690.7 | 60.28 | 7.334 |  |  |  |
| F3 | 158.9 | 203.5 | 306.8 | 437.2 | 628.2 | 3.16 | 2.37 | 2.63 | 1.79 | 0.85 | 678.5 | 52.49 | 15.730 |  |  |  |
| F8 | 160.4 | 201.4 | 306.6 | 448.7 | 636.5 | 2.93 | 2.21 | 2.62 | 1.12 | 0.80 | 768.4 | 55.37 | 11.860 |  |  |  |
| F5C10 | 168.0 | 175.4 | 322.3 | 452.8 | 650.2 | 1.18 | 1.79 | 2.14 | 1.61 | 0.69 | 741.7 | 61.40 | 7.053 |  |  |  |
| F8C15 | 254.0 | 158.3 | 321.1 | 467.3 | 632.7 | 0.80 | 1.70 | 2.10 | 1.14 | 0.68 | 817.2 | 61.83 | 2.728 |  |  |  |

\(T_c\) ignition temperature; \(T_p\) temperature associated with \(R_p\); \(R_p\) peak weight loss rate; \(R_v\) average mass loss rate; \(T_b\) temperature of 98% conversion; \(M_r\) residual mass at 1000 °C; and \(CCI\) comprehensive combustion index.

## Page 8

The figure presents the results of a study on the thermal stability of various metal-organic frameworks (MOFs) and their composites with carbon nanotubes (CNTs). The study aims to understand the effects of CNTs on the thermal stability of these materials.

### Panel (a): YR-1@CNT
- **Description**: This panel shows the X-ray diffraction (XRD) patterns of YR-1@CNT. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show distinct peaks corresponding to different crystal planes of YR-1@CNT. The peaks are sharp and well-defined, indicating good crystallinity and thermal stability of the material.

### Panel (b): YR-1@CNT@FSC10
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT, but with slight shifts and changes in intensity, indicating that the addition of FSC10 does not significantly alter the crystal structure of YR-1@CNT.

### Panel (c): YR-1@CNT@FSC10@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Panel (d): YR-1@CNT@FSC10@FSC15@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10@FSC15, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Panel (e): YR-1@CNT@FSC10@FSC15@FSC15@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15@FSC15@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10@FSC15@FSC15, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Panel (f): YR-1@CNT@FSC10@FSC15@FSC15@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15@FSC15@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10@FSC15@FSC15, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Panel (g): YR-1@CNT@FSC10@FSC15@FSC15@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15@FSC15@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10@FSC15@FSC15, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Panel (h): YR-1@CNT@FSC10@FSC15@FSC15@FSC15
- **Description**: This panel shows the XRD patterns of YR-1@CNT@FSC10@FSC15@FSC15@FSC15. The XRD patterns are plotted with intensity (m²/g) on the y-axis and temperature (°C) on the x-axis.
- **Observations**: The XRD patterns show peaks that are similar to those of YR-1@CNT@FSC10@FSC15@FSC15, but with further changes in intensity and shifts, indicating that the addition of FSC15 enhances the thermal stability of YR-1@CNT.

### Summary
The figure demonstrates the thermal stability of YR-1@CNT and its composites with FSC10 and FSC15. The XRD patterns show that the addition of FSC15 enhances the thermal stability of YR-1@CNT, as evidenced by the changes in peak positions and intensities. This suggests that the incorporation of FSC15 into YR-1@CNT improves its thermal stability, making it a promising material for applications requiring high thermal stability.

## Page 9

Table 5
The normalized gas intensities (A) of the TDSS incineration at 20 °C/min.

| Samples | Normalized intensities (10⁻⁶/A) |
|---------|---------------------------------|
|         | H₂ | NH₃ | HCN | NO | NO₂ | CO₂ | SO₂ | HCl |
| Control (YR) | 29.04 | 136.64 | 16.95 | 17.22 | 2.30 | 601.97 | 9.83 | 0.0913 |
| F3       | 32.12 | 106.94 | 16.36 | 23.18 | 2.50 | 627.11 | 19.87 | 0.1010 |
| F8       | 28.19 | 112.74 | 14.04 | 18.63 | 2.13 | 552.12 | 19.27 | 0.1250 |
| F5C10    | 18.61 | 92.30 | 6.26 | 13.21 | 1.76 | 447.28 | 9.36 | 0.1050 |
| F8C15    | 19.29 | 104.91 | 6.15 | 18.19 | 1.83 | 482.18 | 8.52 | 0.0953 |

![Graph](image)

**Figure 7.** Effects of incineration temperature on (a) CO, (b) NOₓ, (c) SO₂, and (d) H₂S emissions.

were HCN and NH₃ as the precursors of NOₓ. The main generation and reduction reactions were as follows:

HCN + O → CNO + H (4)

CNO + O → NO + CO (5)

2NH₃ + 5O → 2NO + 3H₂O (6)

NO + O → NO₂ (7)

NO₂ + H → NO + OH (8)

NO₂ + OH → NO + H₂O (9)

The temperature dependency of SO₂ and H₂S emissions was similar among the treatment levels (Fig. 7c-d). For example, SO₂ and H₂S emissions from F5 decreased between 600 and 800 °C but increased at above 800 °C since the increased temperature rendered S in the fuel more unstable, as was supported by the findings by Liu et al., (2016). Also, the increased temperature weakened the ability of some alkali metals and alkaline earth metal oxides to capture S in the atmosphere. The incineration temperature between 700 and 900 °C did not significantly affect the emissions from F5C10, F5C15, and F8C15 as CaO reacted with SO₂ to produce stable CaSO₄, whose decomposition temperature was 1400 °C. S was fixed in the bottom slag, while the sulfide emission increased at 950 °C due to the competitive reaction between the catalytic function of Fe₂O₃ and the inhibition function of CaO. CaSO₄ reacted with coke by reducing its decomposition temperature significantly and releasing sulfide partially (Zhang et al., 2016) as follows:

## Page 10

3.4. Effects of treatments on \(NO_x\) and \(SO_2\) emissions from TDSS incineration at a constant temperature

The patterns of \(NO_x\) and \(SO_2\) emissions were determined from the TDSS incineration at 900 °C for 10 min for the control (YR) and treatments (F5, F8, F10, F5C10, F5C15, and F8C15) (Fig. 8). \(SO_2\) emission from the control peaked at 1770 ppm at 170 s (Fig. 8b). With the FeCl₃ additions, the two \(SO_2\) emission peaks occurred at 1380 ppm at 50 s and at 4100 ppm at 200 s. With the FeCl₃ + CaO additions, the first and second peaks appeared at 70 s and 200 s, with the second peak gradually disappearing with the increased CaO fraction. \(NO_x\) emissions from the control peaked at 190 ppm at 50 s. With F5, F8, and F10, the two \(NO_x\) emission peaks appeared at 140 and 180 ppm at 70 and 170 s. With the FeCl₃ + CaO additions, the second peak disappeared, while the first peak declined to 120 ppm at 100 s. With the FeCl₃ additions, the mean \(NO_x\) emission increased from 34.62 to 39.56 ppm due to the accumulation of Fe₂O₃ in the sludge ash, the catalyst for the \(NO_x\) formation, since FeCl₃ formed Fe(OH)₃ which in turn decomposed into Fe₂O₃ (Fig. 8c). The decreased \(NO_x\) emission with the FeCl₃ + CaO additions may be attributed to the reaction of CaO with HCN, the \(NO_x\) precursor, at the high temperatures as well as to the multiphase catalytic reaction of CaO with N₂O (Liu et al., 2015). \(NO_x\) emissions were similar between F5C10 (27.68 ppm) and F5C15 (28.18 ppm) but different between F5C15 (28.18 ppm) and F8C15 (32.20 ppm) (Fig. 8c). This pointed to the dominant influence of Fe₂O₃ on \(NO_x\) emissions with the addition of FeCl₃ + CaO.

The additions of FeCl₃ exerted a similar effect on \(SO_2\) and \(NO_x\) emissions (Fig. 8d). \(SO_2\) emission increased from 389.42 to 770.03 ppm with F10. With F5C15, \(SO_2\) emission decreased by 58.01% since the hydrolyzed CaO reacted with the free \(SO_4^{2-}\) in water to produce stable \(CaSO_4\) and fixed \(SO_2\) and \(H_2S\) as follows (Galloway et al., 2016):

\[
\text{CaCO}_3 \rightarrow \text{CaO} + \text{CO}_2 \tag{11}
\]

\[
\text{Ca(OH)}_2 \xrightarrow{\Delta} \text{CaO} + \text{H}_2\text{O} \tag{12}
\]

\[
\text{CaO} + \text{SO}_2 + \frac{1}{2}\text{O}_2 \rightarrow \text{CaSO}_4 \tag{13}
\]

\[
\text{CaO} + \text{H}_2\text{S} \rightarrow \text{CaS} + \text{H}_2\text{O} \tag{14}
\]

The higher \(SO_2\) emission from F8C15 (184.42 ppm) than F5C15 (163.50 ppm) was related to the fact that FeCl₃ produced Fe₂O₃ and HCl which reacted with CaO to generate CaO·Fe₂O₃ and CaCl₂, respectively. As a result of these two competitive reactions, the effectiveness of CaO was reduced (Liu et al., 2016; Folgueras et al., 2004). Therefore, adding more FeCl₃ while holding CaO constant weakened the desulfurization effect of CaO and increased \(SO_2\) emission.

3.5. Effects of treatments on pyrolytic products

The compositions of the volatile organic compounds of the TDSS

## Page 11

pyrolysis were determined using Py-GC-MS analysis at 800 °C for the control (YR) and treatments (F3, F8, F5C10, and F8C15) (Fig. 9a-e). The pyrolytic products and their peak areas (%) are shown in Fig. 9d. The detection of the multiple peaks indicated the complex compositions of the volatiles. According to the standard spectrum library NIST14, L, a total of 82, 56, 82, 68, and 79 compounds were identified as the pyrolytic products from YR, F3, F8, F5C10, and F8C15, respectively (Table S2). The two most dominant components for each of YR, F3, F8, F5C10, and F8C15 were phenol (7.55%) and 2-methyl naphthalene (7.01%); 1-amyl-3 acetylene (11.84%) and styrene (6.86%); phenol + benzonitrile (6.87%) and 2-methyl naphthalene (6.48%); toluene (9.64%) and naphthalene (8.44%); and styrene (7.42%) and naphthalene (6.80%), respectively. Most pyrolysis products with a large number of C atoms and a higher boiling point (Table S2) exist mainly as pyrolytic oils at room temperature. The volatile organic compounds of the pyrolysis products can be categorized thus: (1) alkanes (alkanes and naphthenic hydrocarbons), (2) alkenes (containing unsaturated hydrocarbons), (3) nitrile, (4) heterocyclic (pyrrole, pyridine, and furan), and (5) benzene and its derivatives (containing benzene ring).

The dominance of benzene, its derivatives, and alkenes as the pyrolytic products related to the large benzene and polycyclic aromatic hydrocarbon (PAH) contents of TDSS (Fig. 9d) (Ning et al., 2014). The

## Page 12

proportions of CaSO₄(s) and SO₂(g) were 70% and 30% in the incineration system, respectively. With 10–15% CaO, F5C10, and F8C15 (Fig. S2b), S turned into CaSO₄(s). At above 977 °C, CaSO₄(s) was converted to SO₂(g). At 1127 °C, CaSO₄(s) and SO₂(g) were 85% and 15% of the total S, respectively. Since S was most easily combined with CaO relative to the other minerals (Czyzewski et al., 2013; Ouyang et al., 2014; Qi et al., 2017), CaO can be used as an effective adsorbent to control SO₂ emission from the TDSS incineration (Liu et al., 2016; Wang et al., 2018), as was consistent with the results of Fig. 8b and d.

3.6.2. Effects of treatments on Cl fate

As far as no interaction was concerned with the minerals and S in TDSS (Fig. S3), Cl existed as HCl(g) and Cl₂(g) between 327 and 1127 °C with F3 and F10 (Fig. S3a). With F10, HCl(g) and Cl₂(g) rose, while Cl changed to CaCl₂(s), HCl(g), and CaO(CaCl₂)₄(s) with the FeCl₃ + CaO additions (Fig. S3b). Cl turned into CaCl₂(s) between 327 and 677 °C and into HCl(g) at above 677 °C which became the only form at above 1027 °C. HCl release was higher from F8C15 than F5C10 at the same incineration temperature, as was evident from the results of TG-MS analysis.

With F5C10 and F5 (Fig. S3c), CaO preferentially combined with S without the formation of CaCl₂ since TDSS contained 7.863% S (Fig. S3a). With F5C15 and F8C15 (Fig. S3d), CaCl₂(s) and HCl(g) accounted for 20% and 40% of the total Cl, respectively. A comparison of Figs. S3b and d pointed to the greater ability of S than Cl to bind Ca. Therefore, S weakened the binding of CaO and Cl and increased HCl emission (Li and Bie, 2006; Poskrobko, 2013).

In interaction with the minerals and without Fe₂O₃ and S in TDSS, Cl changed to CaCl₂(s), HCl(g), and NaCl(g) (Fig. S4a). With the increased FeCl₃ fraction, HCl emission was delayed due to CaCl₂(s). With the minerals including Fe₂O₃ and without S, Cl changed to CaCl₂(s), HCl(g), and NaCl(g) (Fig. S4b). With F10, the existence of CaCl₂(s) shifted from the range of 327–702 °C to that of 327–827 °C, as with that of HCl emission. With the minerals including Fe₂O₃ and S, Cl turned into HCl (g), Cl(g), and NaCl(g) (Fig. S4c) but CaCl₂(s). As a result, S promoted HCl emission (Partanen et al., 2005; Wey et al., 2008).

In interaction with the minerals and without CaO + Fe₂O₃ and S (Fig. S5a), Cl converted to CaCl₂(s), HCl(g), and NaCl(g). With the increased FeCl₃ fraction, HCl emission shifted to an earlier time due to the narrower temperature range of CaCl₂(s). In interaction with the minerals and S and without CaO + Fe₂O₃, Cl existed as Cl₂(g), HCl(g), and NaCl(g) (Fig. S5b), while CaCl₂(g) and HCl(g) were not affected by CaO. In interaction with the minerals and CaO + Fe₂O₃ regardless of the presence of S, Cl changed to CaCl₂(s), HCl(g), and NaCl(g) (Fig. S5c-d). With the increased CaO addition, the temperature range of CaCl₂ widened, elevating HCl(g) emission. The addition of such a dechlorination agent as CaO in the incineration process can prevent or slow down the corrosion. The superheater temperature can be strictly controlled to avoid overheating along with which the corrosion resistant materials can extend the service life of the superheater.

3.6.3. Effects of treatments on Fe fate

With FeCl₃ and without the minerals and S, only Fe₂O₃(s) existed (Fig. S6a). In interaction with S, Fe₂O₃(s) and Fe₂O₃(s) appeared (Fig. S6b) during which Fe₂O₃(s) inhibited SO₂ emission between 327 and 627 °C. Without S and with FeCl₃ + CaO (Fig. S6c-e), Fe was converted to Fe₂O₃(s), CaFe₂O₄(s), and Ca₂Fe₂O₅(s), whose temperature ranges belonged to 327-552, 527-577/602, and 577/602-1127 °C, respectively. Fe₂O₃(s) catalyzed the formation of NOₓ. Fe occurred as Fe₂(SO₄)₃, Fe₂O₃(s), CaFe₂O₄(s), and Ca₂Fe₂O₅(s) with FeCl₃ + CaO and S (Fig. S6c-e). Fe existed as Fe₂(SO₄)₃ between 327 and 552 °C and as Fe₂O₃ between 552 and 1127 °C with F5C10 (Fig. S6f). With F5C15 (Fig. S6g), Fe changed to Fe₂O₃(s) between 327 and 702 °C and to CaFe₂O₄ (CaO + Fe₂O₃ = CaFe₂O₄) and to Ca₂Fe₂O₅ (2CaO + Fe₂O₃ = Ca₂Fe₂O₅) between 702 and 1002 °C above which CaFe₂O₄ gradually transformed into Ca₂Fe₂O₅. The chemical reaction between Fe₂O₃ and

## Page 13

Table 6
Least squares mean differences in eight flue gas emissions among the control and treatment groups according to Tukey HSD test (p < 0.0001).

| H2 | YR | 8.18 × 10⁻⁸ | 1.08 × 10⁻⁹ | a |
|----|----|----------------|----------------|----|
|    | F3 | 7.17 × 10⁻⁸ | 1.08 × 10⁻⁹ | b |
|    | F8 | 7.01 × 10⁻⁸ | 1.08 × 10⁻⁹ | b |
|    | F5C10 | 7.08 × 10⁻⁸ | 7.66 × 10⁻¹⁰ | b |
|    | F8C15 | 6.81 × 10⁻⁸ | 1.08 × 10⁻⁹ | b |
| NH3 | YR | 2.67 × 10⁻⁷ | 4.98 × 10⁻⁹ | ab |
|    | F3 | 2.47 × 10⁻⁷ | 4.98 × 10⁻⁹ | c |
|    | F8 | 2.12 × 10⁻⁷ | 5.00 × 10⁻⁹ | d |
|    | F5C10 | 2.70 × 10⁻⁷ | 3.54 × 10⁻⁹ | a |
|    | F8C15 | 2.52 × 10⁻⁷ | 4.98 × 10⁻⁹ | bc |
|    | YR | 1.90 × 10⁻⁸ | 7.01 × 10⁻¹⁰ | a |
|    | F3 | 1.78 × 10⁻⁸ | 7.02 × 10⁻¹⁰ | ab |
|    | F8 | 1.60 × 10⁻⁸ | 7.04 × 10⁻¹⁰ | b |
|    | F5C10 | 9.51 × 10⁻⁹ | 4.98 × 10⁻¹⁰ | c |
|    | F8C15 | 8.23 × 10⁻⁹ | 7.02 × 10⁻¹⁰ | c |
| NO | YR | 2.49 × 10⁻⁸ | 7.93 × 10⁻¹⁰ | ab |
|    | F3 | 2.78 × 10⁻⁸ | 7.94 × 10⁻¹⁰ | a |
|    | F8 | 2.34 × 10⁻⁸ | 7.96 × 10⁻¹⁰ | b |
|    | F5C10 | 2.55 × 10⁻⁸ | 5.63 × 10⁻¹⁰ | ab |
|    | F8C15 | 2.31 × 10⁻⁸ | 7.94 × 10⁻¹⁰ | b |
|    | YR | 5.03 × 10⁻¹⁰ | 7.66 × 10⁻¹² | c |
|    | F3 | 5.96 × 10⁻¹⁰ | 7.67 × 10⁻¹² | a |
|    | F8 | 5.34 × 10⁻¹⁰ | 7.69 × 10⁻¹² | b |
|    | F5C10 | 4.84 × 10⁻¹⁰ | 5.44 × 10⁻¹² | c |
|    | F8C15 | 4.44 × 10⁻¹⁰ | 7.67 × 10⁻¹² | d |
| CO2 | YR | 5.85 × 10⁻⁷ | 2.42 × 10⁻⁸ | a |
|    | F3 | 6.01 × 10⁻⁷ | 2.42 × 10⁻⁸ | a |
|    | F8 | 5.30 × 10⁻⁷ | 2.43 × 10⁻⁸ | ab |
|    | F5C10 | 4.72 × 10⁻⁷ | 1.72 × 10⁻⁸ | b |
|    | F8C15 | 4.71 × 10⁻⁷ | 2.42 × 10⁻⁸ | b |
| NO2 | YR | 2.32 × 10⁻⁹ | 9.17 × 10⁻¹¹ | a |
|    | F3 | 2.43 × 10⁻⁹ | 9.18 × 10⁻¹¹ | a |
|    | F8 | 2.16 × 10⁻⁹ | 9.20 × 10⁻¹¹ | ab |
|    | F5C10 | 1.97 × 10⁻⁹ | 6.51 × 10⁻¹¹ | b |
|    | F8C15 | 1.92 × 10⁻⁹ | 9.18 × 10⁻¹¹ | b |
| SO2 | YR | 1.16 × 10⁻⁸ | 6.76 × 10⁻¹⁰ | b |
|    | F3 | 2.22 × 10⁻⁸ | 6.77 × 10⁻¹⁰ | a |
|    | F8 | 2.22 × 10⁻⁸ | 6.78 × 10⁻¹⁰ | a |
|    | F5C10 | 1.04 × 10⁻⁸ | 4.80 × 10⁻¹⁰ | b |
|    | F8C15 | 9.90 × 10⁻⁹ | 6.77 × 10⁻¹⁰ | b |

3.6.4. Effects of treatments on Ca fate
In interaction with no minerals and no S (Fig. S10a-c), Ca changed to CaCO₃(s), CaO(s), CaCl₂(s), CaO(CaCl₂)₄(s), CaFe₂O₄(s), and Ca₂Fe₂O₅(s). CaCO₃(s) and CaCl₂(s) occurred between 327 and 707 °C. CaO(s), CaO(CaCl₂)₄(s), and Ca₂Fe₂O₅(s) existed between 707 and 1127 °C. CaO between 707 and 1127 °C fixed S. With S (Fig. S10d-f), Ca turned into CaSO₄(s), CaCl₂(s), CaFe₂O₄(s), and Ca₂Fe₂O₅(s) out of which CaSO₄(s) was above 90% and reduced SOₓ emission. In interaction with the minerals without S (Fig. S11a-c), the main Ca species were CaCO₃(s), CaO(s), CaCl₂(s), CaFe₂O₄(s), and Ca₂Fe₂O₅(s). CaCO₃(s) and CaCl₂(s) existed between 327 and 552 °C, with CaFe₂O₄(s) and Ca₂Fe₂O₅(s) occurring between 552 and 1127 °C. Fe₂O₃ between 552 and 1127 °C weakened the fixation of CaO to S. With S (Fig. S11d-f), Ca changed to CaSO₄(s). CaO reacted with Fe₂O₃, SiO₂, and Al₂O₃ forming Ca₃Fe₂Si₃O₁₂(s), Ca₃Si₂O₇(s), Ca₃Al₂SiO₇(s), and Ca₂SiO₄(s) as the high temperature refractory compounds. The forms of the new compounds hindered the combination of CaO and S and weakened the fixation of CaO with S, as was evidenced by the results of Fig. 8b and d.

3.7. (Non-)linear dynamics of pyrolytic gases as a function of temperature and treatments
According to the linear relationships detected by Pearson's correlation matrix, only HCl exhibited a positive correlation, while the others had a negative correlation (Fig. 3). The strongest positive and negative correlations belonged to HCl (r = 0.267) and SO₂ (r = -0.222), respectively (Fig. 3). The two pairs of the flue gases that showed the strongest monotonic relationship were between H₂ and NH₃ (r = 0.978) and between CO₂ and NO₂ (r = 0.996) (Fig. 3). The best-fit non-linear models of the temperature-dependent gas dynamics are presented below for each evolved gas (n = 6255):
H₂ (A) = 3.05 × 10⁻⁷-4.92 × 10⁻¹⁰ temp + 1.45 × 10⁻¹² temp² + 1.16 × 10⁻¹⁴ temp³ - 3.36 × 10⁻¹⁷ temp⁴-9.13 × 10⁻²⁰ temp⁵ + 2.41 × 10⁻²² temp⁶ + 2.34 × 10⁻²⁵ temp

## Page 14

Fig. 11. ANN-based joint optimizations of the dynamic non-linear responses of the flue gases as a function of the pyrolysis temperature and the treatment levels under the two scenarios of the maximized and mid-range emissions. Treatments 1, 3, 8, 15, and 23 refer to the control (YR), F3, F8, F5C10, and F8C15 samples, respectively.

## Page 15

a = 6.69 × 10⁻⁸, 7.45 × 10⁻⁸, 9.06 × 10⁻⁹, and 2.39 × 10⁻⁶; b = 260.54, 361.54, 413.56, and 413.41; c = 70.47, 67.73, 91.80, and 87.91; and (r²adj = 78.73%, 57.68%, 85.89%, and 86.91%; RMSE = 1.07 × 10⁻⁸, 1.51 × 10⁻⁸, 1.12 × 10⁻⁹, and 2.85 × 10⁻⁹; AlCₙ = −211758, −207501, −240064, and −170762; p < 0.0001), respectively.

NO (A) = \(\frac{a \times b^2}{((temp - c)^2 + b^2)}\) where a = 8.53 × 10⁻⁸; b = 104.27; c = 483.14; and (r²adj = 70.36%; RMSE = 1.39 × 10⁻⁸; AlCₙ = −208480; p < 0.0001).

The highest and lowest adjusted goodness-of-fit value of the eight non-linear models belonged to the Gaussian peak model of CO₂ (r²adj = 86.91%) and the octic (8th-order) polynomial model of HCl (r²adj = 31.13%), respectively. Among the eight flue gases, only NO was best described by the Lorentzian peak model.

Tukey HSD test showed that all the treatments on average emitted less H₂ emission than did the control, whereas the NO emission did not significantly differ among the control and treatment groups (p < 0.0001) (Table 6). The HCl and SO₂ emissions were higher from F3 and F8 than the controls (p < 0.0001). F8C15 released less HCN, HCl, CO₂, and NO₂ emissions, while F5C10 emitted less HCN, CO₂, and NO₂ emissions than the control (p < 0.0001). F8 yielded less HCN and NH₃ releases, while F3 gave rise to less NH₃ emission than the control (p < 0.0001) (Table 6). No significant interaction between the temperature and the treatments was found only for NO, CO₂, and NO₂ (p > 0.05).

The variation in the eight evolved gases that the built ANN explained ranged from 39.96% for HCl to 92.61% for HCN, while its predictive power for their non-linear dynamics in response to the temperature and the treatment levels varied between 40.80% for HCl and 92.34% for HCN (Table 7). The ANN-based simultaneous optimizations of the dynamic non-linear responses of the eight flue gases were performed under the two operational scenarios of the maximized and middle emission values (Fig. 11). The comparative scenario analysis revealed that not only did F3 reduce the eight gas emissions by 50% but also the required pyrolytic temperature by 14.4% from 351.8 to 301.0 °C relative to the control. This had significant positive implications for both environmental quality and economic efficiency. The relative predictor importance for both main and interaction effects based on Monte Carlo resampling was of the following descending order: CO₂ = NO₂ > NO > H₂ > NH₃ > HCN > HCl > SO₂ for the temperature and SO₂ > HCl > HCN > H₂ > NH₃ > CO₂ > NO₂ > NO for the treatment levels.

3.8. Practical implications

The caloric value of sludge becomes lower after adding conditioner. Therefore, co-combustion of sludge, such as biomass or pulverized coal, is the first choice for sludge thermal treatment. In addition, in the process of high temperature heat treatment, chlorine is mainly converted into HCl gas. In order to prevent and slow down the corrosion, the dechlorination agent such as CaO can be added in the incineration process. In addition, the temperature of the superheater can be strictly controlled to avoid overheating. At the same time, the new high temperature and corrosion resistant materials can be used to extend the service life of the superheater. At the same time, the addition of FeCl₃, especially the introduction of chloride ion, affect the volatilization and transfer of heavy metals should take into the consideration before industrial application.

4. Conclusions

The peak temperatures of the ionic strength curves of the gas products corresponded to those of the DTG curves. The additions of 3% and 8% FeCl₃ raised the CCI value of TDSS by 2.14 and 1.62 times, respectively, as a significant driver of the incineration performance. However, the additions of FeCl₃+CaO decreased the CCI value, with CaO acting to inhibit the TDSS incineration. The FeCl₃ addition slightly increased HCl emission. According to the tube furnace incineration tests, in the range of 600–950 °C, NOₓ, SO₂, and H₂S emissions decreased initially and increased. Temperature did not significantly affect SO₂ emission with the FeCl₃ + CaO additions. The FeCl₃ additions promoted SO₂ and NOₓ emissions, whereas the FeCl₃ + CaO additions had the opposite effect. With the FeCl₃ + CaO additions, FeCl₃ played a dominant catalysis role in the NOₓ formation, while CaO was more favorable for the adsorption and fixation of SO₂. Neither FeCl₃ nor FeCl₃ + CaO additions significantly influenced the TDSS-pyrolysis gas/liquid products. The pyrolysis gas/liquid products were identified as alkanes, alkenes, nitriles, heterocyclic compounds, benzene, and its derivatives out of which benzene and its derivatives accounted for 55.33%, 42.25%, 42.48%, 57.23%, and 48.72% of the control (YR), F3, F8, F5C10, and F8C15, respectively. S, Cl, Fe, and Ca fates in interaction with(out) the TDSS minerals were simulated under the ideal conditions of the diverse and complex incineration systems but were not validated experimentally. The simulation results help to understand the behaviors of the single and combined conditioners during the incineration and to devise control strategies for the NOₓ and SO₂ emissions. Based on the ANN-based joint optimization, F3 reduced the eight gas emissions by 50% and the pyrolytic temperature by 14.4% relative to the control, with significant positive implications for both environmental quality and economic efficiency. In the future studies, there remains to factor other important objectives such as product quality, quantity, and diversity into the joint optimizations.

CRedit' authorship contribution statement

Jingyong Liu: Investigation, Resources Writing-Review & Editing, Project administration, Funding acquisition. Limao Huang: Methodology, Software, Validation, Formal analysis, Investigation, Data Curation, Writing-Original Draft, Writing-Review & Editing, Visualization. Huihuang Zou: Formal analysis, Data Curation, Writing-Review & Editing, Writing-Original Draft. Wuming Xie: Investigation, Supervision. Deniz Eren Evrendilek: Software, Methodology, Data Curation, Writing-Review & Editing. Guangqian Luo: Investigation, Supervision. Yoshihiko Ninomyi: Investigation, Validation.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgments

This work was financially supported by the National Natural Science Foundation of China (No. 51978175) and the Science and Technology Planning Project of Yunfu, Guangdong Province, China (No. 2020040401).

Appendix A. Supporting information

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.jhazmat.2021.125334.

References

Akaike, H., 1974. A new look at the statistical model identification. IEEE Trans. Autom. Control 19, 716–723.
Asami, K., Ohtsuka, Y., 1993. Highly active iron catalysts from ferric chloride for the steam gasification of brown coal. Ind. Eng. Chem. Res. 32, 1631–1636.
Atsonios, K., Nesiadis, A., Detsios, N., Koutita, K., Nikolopoulos, N., Grammelis, P., 2020. Review on dynamic process modeling of gasification based biorefineries and bio-based heat & power plants. Fuel Process. Technol. 197, 106–188.
Bedia, J., Monsalvo, V.M., Rodriguez, J.J., Mohedano, A.F., 2017. Iron catalysts by chemical activation of sewage sludge with FeCl₃ for CWPO. Chem. Eng. J. 318, 224–230.

## Page 16

J. Liu et al.  
Chen, H., Chen, D., Hong, L., 2015. Influences of activation agent impregnated sewage sludge pyrolysis on emission characteristics of volatile combustion and De-NOx performance of activated char. Appl. Energy 156, 767–775.  
Chen, J., Zhang, J., Liu, J., He, Y., Evrendilek, F., Buyukada, M., Xie, W., Sun, S., 2020. Co-pyrolytic mechanisms, kinetics, emissions and products of biomass and sewage sludge in \(N_2, CO_2\) and mixed atmospheres. Chem. Eng. J. 397, 125372.  
Czyzewski, A., Kapica, J., Moszynski, D., Pietrzak, R., Przepiórski, J., 2013. On competitive uptake of \(SO_2\) and \(CO_2\) from air by porous carbon containing \(CaO\) and \(MgO\). Chem. Eng. J. 226, 348–356.  
Everitt, B.S., 1985. Mixture Distributions—I. In: Mixture Distributions—I. John Wiley & Sons, Inc.  
Feng, L., Luo, J., Chen, Y., 2015. Dilemma of sewage sludge treatment and disposal in China. Environ. Sci. Technol. 49, 4781–4782.  
Folgueras, M.B., Díaz, R.M., 2010. Influence of \(FeCl_3\) and lime added to sludge on sludge-coal pyrolysis. Energy 35, 5250–5259.  
Folgueras, M.B., María Díaz, R., Xiberta, J., 2004. Sulphur retention during combustion of coal and sewage sludge. Fuel 83, 1315–1322.  
Folgueras, M.B., Alonso, M., Díaz, R.M., 2013. Influence of sewage sludge treatment on pyrolysis and combustion of dry sludge. Energy 55, 426–435.  
Galloway, B.D., MacDonald, R.A., Padak, B., 2016. Characterization of sulfur products on \(CaO\) at high temperatures for air and oxy-combustion. Int. J. Coal Geol. 167, 1–9.  
Gomes, M.G., da Silva, V.H.C., Pinto, L.F.R., Centoamore, P., Digiesi, S., Facchini, F., Neto, G.Cd.O., 2020. Economic, environmental and social gains of the implementation of artificial intelligence at dam operations toward industry 4.0 principles. Sustainability 12, 3604.  
Guo, J., Jiang, S., Pang, Y., 2019. Rice straw biochar modified by aluminum chloride enhances the dewatering of the sludge from municipal sewage treatment plant. Sci. Total Environ. 654, 338–344.  
Huang, L., Liu, J., He, Y., Sun, S., Chen, J., Sun, J., Chang, K., Kuo, J., Ning, X., 2016. Thermodynamics and kinetics parameters of co-combustion between sewage sludge and water hyacinth in \(CO_2/O_2\) atmosphere as biomass to solid biofuel. Bioresour. Technol. 218, 631–642.  
Johnson, N.L., 1949. Systems of frequency curves generated by methods of translation. Biometrika 36, 149–176.  
Jones, M.C., Pewsey, A., 2009. Sinh-arcsinh distributions. Biometrika 96, 761–780.  
Kabugo, J.C., Jämsä-Jouneila, S.-L., Schiemann, R., Binder, C., 2020. Industry 4.0 based process data analytics platform: a waste-to-energy plant case study. Int. J. Electr. Power Energy Syst. 115, 105508.  
Kaza, S., Yao, L., Bhada-Tata, P., Woerden, F.V., 2018. What a waste 2.0. A global snapshot of solid waste management to 2050. International Bank for Reconstruction and Development. The World Bank, Washington, USA.  
Li, Q., Wang, L., Zhao, Y., Ma, Y., Cui, S., Liu, S., Xu, P., Hao, J., 2014. Oxidation rate of magnesium sulfate catalyzed by cobalt ions. Environ. Sci. Technol. 48, 4145–4152.  
Li, S., Bie, R., 2006. Modeling the reaction of gaseous HCl with \(CaO\) in fluidized bed. Chem. Eng. Sci. 61, 5468–5475.  
Liang, J., Huang, S., Dai, Y., Li, L., Sun, S., 2015. Dewaterability of five sewage sludges in Guangzhou conditioned with Fenton's reagent/lime and pilot-scale experiments using ultrahigh pressure filtration system. Water Res. 84, 243–254.  
Liu, H., Zhang, Q., Hu, H., Liu, P., Hu, X., Li, A., Yao, H., 2015. Catalytic role of conditioner \(CaO\) in nitrogen transformation during sewage sludge pyrolysis. P. Combust. Inst. 35, 2759–2766.  
Liu, H., Yi, L., Zhang, Q., Hu, H., Lu, G., Li, A., Yao, H., 2016. Co-production of clean syngas and ash adsorbent during sewage sludge gasification: synergistic effect of Fenton peroxidation and \(CaO\) conditioning. Appl. Energy 179, 1062–1068.  
Liu, J., Zeng, J., Sun, S., Huang, S., Kuo, J., Chen, N., 2016. Combined effects of \(FeCl_3\) and \(CaO\) conditioning on \(SO_2\), HCl and heavy metals emissions during the DDSS incineration. Chem. Eng. J. 299, 449–458.  
Liu, Y., Ran, C., Siddiqui, A.R., Mao, X., Kang, Q., Fu, J., Deng, Z., Song, Y., Jiang, Z., Zhang, T., Ao, W., Dai, J., 2018. Pyrolysis of textile dyeing sludge in fluidized bed: Characterization and analysis of pyrolysis products. Energy 165, 720–730.  
Ning, X.A., Lin, M.Q., Shen, L.Z., Zhang, J.H., Wang, J.Y., Wang, Y.J., Yang, Z.Y., Liu, J. Y., 2014. Levels, composition profiles and risk assessment of polycyclic aromatic hydrocarbons (PAHs) in sludge from ten textile dyeing plants. Environ. Res. 132, 112–118.  
Ouyang, Z., Zhu, J., Lu, Q., Yao, Y., Liu, J., 2014. The effect of limestone on \(SO_2\) and \(NO_X\) emissions of pulverized coal combustion preheated by circulating fluidized bed. Fuel 120, 116–121.  
Partanen, J., Backman, P., Backman, R., Hupa, M., 2005. Absorption of HCl by limestone in hot flue gases. Part I: the effects of temperature, gas atmosphere and absorbent quality. Fuel.  
Peng, X., Ma, X., Xu, Z., 2015. Thermogravimetric analysis of co-combustion between microalgae and textile dyeing sludge. Bioresour. Technol. 180, 288–295.  
Poskrobko, S., 2013. Identification and stabilization of combusting animal waste with active participation of bone material — emission of \(SO_2\) and HCl. Fuel Process. Technol. 113, 20–27.  
Protection, Mo.E., 2014. Annual Statistic Report on Environment in China. China Environmental Science Press, Beijing, China.  
Qi, J., Han, K., Wang, Q., Gao, J., 2017. Carbonization of biomass: effect of additives on alkali metals residue, \(SO_2\) and NO emission of chars during combustion. Energy 130, 560–569.  
Shao, L.M., Fan, S.S., Zhang, H., Yao, Q.S., He, P.J., 2013. \(SO_2\) and \(NO_X\) emissions from sludge combustion in a \(CO_2/O_2\) atmosphere. Fuel 109, 178–183.  
Valderrama, C., Granados, R., Cortina, J.L., 2013. Stabilisation of dewatered domestic sewage sludge by lime addition as raw material for the cement industry: understanding process and reactor performance. Chem. Eng. J. 232, 458–467.  
Venderbosch, R.H., Prins, W., 2010. Fast pyrolysis technology development. Biofuels Bioprod. Bioref. 4, 178–208.  
Virginie, M., Adánez, J., Courson, C., de Diego, L.F., García-Labiano, F., Niznansky, D., Kiennemann, A., Gayán, P., Abad, A., 2012. Effect of Fe-olivine on the tar content during biomass gasification in a dual fluidized bed. Appl.

