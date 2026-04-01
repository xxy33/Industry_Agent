## Page 1

# Profitability and scalability for waste-to-energy supply chains

Craig Bakker<sup>a, *</sup>, Timothy E. Seiple<sup>b</sup>

<sup>a</sup> National Security Directorate, Pacific Northwest National Laboratory, 902 Battelle Boulevard, Richland, WA 99352, United States of America  
<sup>b</sup> Energy and Environment Directorate, Pacific Northwest National Laboratory, 902 Battelle Boulevard, Richland, WA 99352, United States of America

---

**H I G H L I G H T S**

- We present an optimal siting model for evaluating waste conversion technologies.
- We develop cost curves for Hydrothermal Liquefaction, an emerging technology.
- We evaluate four different supply chain configurations with the model.
- We define different gate fee calculation schemata including producer-specific fees.

---

**A R T I C L E I N F O**

**Keywords:**
Waste-to-energy  
Hydrothermal liquefaction  
Optimization  
Siting model  
Gate fees

**A B S T R A C T**

Waste-to-Energy (WtE) conversion technologies have the potential to simultaneously reduce waste disposal costs, treatment-related emissions, and carbon intensity while producing valuable energy services. However, questions remain regarding the specific conditions under which emerging WtE technologies are feasible to deploy. In this paper, we develop an optimization-based siting method to assess cost-effective WtE processor locations, throughput scales, and profitability based on a geolocated waste inventory. Using Hydrothermal Liquefaction (HTL) as an example WtE technology, we develop calibrated scaled capital and operating expense cost curves based on literature data to study the techno-economic characteristics of WtE supply chains. In preparation for later solving the siting optimization, we use this paper to present and analyze the model that describes the behavior of the organic waste management system under four different HTL deployment configurations: Co-Processing, where HTL plants send biocrude to existing conventional refineries via assumed pipelines; Co-Location, where biorefineries must be integrated with HTL plants; and two alternative Standalone Biorefining cases, where distributed HTL plants transport biocrude intermediate via either assumed pipelines or trucking to centralized biorefineries. We also define several gate fee calculations representing different profit distribution options to investigate how bioproduct value could impact WtE supply chain economics in terms of waste producer and processor profit or cost reduction. The model and parameter analysis presented here serve as the basis for optimal WtE siting analyses to be presented in a subsequent paper.

---

**1. Introduction**

**1.1. Waste to energy supply chains**

The term “Waste-to-Energy” (WtE) has historically referred to commercial waste treatment technologies, such as incineration and anaerobic digestion, used to reduce waste volume while recovering energy as heat, electricity, or biogas. As the wastewater sector seeks to increase water, energy, and nutrient efficiency and further reduce emissions and carbon intensity, more stringent regulations and restrictions on conventional disposal (i.e., landfill and land application) are increasing management and disposal costs for more than 77 million dry metric tons per year of wet organic waste, creating opportunities for emerging WtE technologies [1].

One such emerging WtE technology, continuous flow Hydrothermal Liquefaction (HTL), could be transformative for treating a wide range of low-cost wet organic wastes to produce biofuels [2,3]. HTL is a rapid (10-20 min), moderate temperature (approximately 350° C), high pressure (20 MPa; 2900 psi) thermochemical process that can convert wet organic wastes (5-35% solids by weight) into biocrude as a precursor for liquid biofuels. Recent investigations regarding the

---

* Corresponding author.  
  Email address: craig.bakker@pnnl.gov (C. Bakker).

---

https://doi.org/10.1016/j.aperng.2025.127050  
Received 6 June 2025; Received in revised form 23 October 2025; Accepted 3 November 2025  
Available online 24 December 2025  
0306-2619/© 2025 Battelle Memorial Institute. Published by Elsevier Ltd. This is an open access article under the CC BY-NC license (http://creativecommons.org/licenses/by-nc/4.0/).

## Page 2

techno-economic feasibility of HTL in the US rely on static point estimates for feedstock price and plant scale and do not consider optimized feedstock routing, waste blending, market dynamics, or siting [4-8]. Optimization approaches may be applied to simultaneously evaluate the impacts of multiple dimensions on WtE supply chain design, including waste distribution, composition, and transport; processor location, scale, and performance; energy service value; economies of scale; deployment strategy; and market conditions (prices, supply and demand, and incentives) [9,10].

1.2. Contributions

In this study, we develop an optimization-based siting method for WtE technologies that accounts for multi-feedstock distribution, routing, and blended conversion; alternative technology deployment strategies; and waste sector market dynamics to model cost-effective WtE processor locations, throughput scales, and profitability. This model is explicitly designed to provide a practical method for rapidly validating input economic and technology performance assumptions prior to performing downstream Life Cycle Analysis (LCA) or siting analysis by isolating, evaluating, and characterizing relationships, tradeoffs, and sensitivities of key parameters.

The ability to perform spatially-explicit, market-based siting for any commercial or emerging waste conversion technology, or mix of technologies, at any scale and for any deployment style, while accounting for dynamic feedstock and final product prices and potential profit-sharing among waste producers and processors, represents a novel and powerful improvement upon existing capabilities. This will help policymakers and industry to de-risk emerging technologies in terms of cost, profitability, and feedstock supply; determine upper and lower limits on scale; explore potential market and subsidy prices for emerging products (e.g., biocrude); identify cost-effective opportunities for early technology adoption; and assess requirements for supply chain integration and development. The end result would ultimately be to accelerate technology adoption.

We demonstrate the model using an HTL pathway to generate biofuels from wet organic waste. However, with appropriate input data modification, the model is applicable to any WtE technology pathway such as Anaerobic Digestion (AD) to biogas or Gasification to syngas. In preparation for solving the national HTL siting optimization in a separate analysis, we use this paper to present and analyze the model, its components, and input parameters (e.g., optimality conditions) to:

1. Deduce general waste management system behavior in response to WtE technologies;
2. Characterize the relationships between key model parameters and model outputs such as scale, Net Present Value (NPV), Return on Investment (ROI), feedstock utilization, gate fee, disposal cost, travel cost, travel time, and truck capacity;
3. Quantify tradeoffs between economies of scale and feedstock price,
4. Describe economic relationships between waste producers and waste processors; and
5. Define and derive different profit distribution (gate fee) schemata (business models); several of these schemata result in producer-specific gate fees.

Capital and operating expenses (CAPEX and OPEX, respectively) cost curves are developed separately for HTL plants (waste-to-biocrude intermediate conversion step) and biorefineries (biocrude intermediate upgrading step). We then define and analyze the NPV and ROI calculations assuming long-term average wholesale market prices for biocrude and final fuel. Four different HTL deployment cases are considered:

1. Co-Processing with Pipelines, where HTL plants send biocrude to existing conventional refineries via assumed existing pipelines
2. Co-Location, where a biorefinery is integrated with each HTL plant
3. Standalone Biorefining with Trucking, where distributed HTL plants send biocrude to centralized biorefineries via tanker trucks
4. Standalone Biorefining with Pipelines, where distributed HTL plants send biocrude to centralized biorefineries via assumed existing pipelines

Our findings are summarized in the form of reference plots and equations along with sensitivity studies on key economic parameters. Note that while the numerical results and plots regarding the potential scale and profitability of HTL do reflect the latest available literature data for HTL and waste management costs and performance, they are intended to be illustrative of the model capability, and are not the main contribution of the paper. Rather, the model formulation and subsequent model and parameter analyses based on that formulation (e.g., gate fee calculations) are the more significant and broadly applicable parts of the paper. Furthermore, these results are not produced by solving a specific instance of the siting model. Rather, the paper focuses on presenting the methodology and identifying the insights that may be gleaned prior to attempting to solve the siting model. Part of the value inherent in the model formulation is that it enables us to gain meaningful insights apart from a numerical siting solution – something not available with other TEA models or LCA analyses. National HTL siting results will be presented in a future paper for carefully designed scenarios, whereas the scenarios here are intended to highlight the versatility of the model by representing a range of technology deployment configurations. As such, the results are a function of the parameter values but are intended to be generally applicable.

In Section 2, we formulate the models for the different components of the WtE supply chain considered in the four HTL deployment cases mentioned above. Each case's combined formulation is presented in full in Appendix B. In Section 3, we study the properties of the different supply chain component models and present plots to show how biofuel prices, gate fees, and throughputs interact. Additional plots are provided in Appendix A. In Section 4, we describe several different business models for sharing profit across the WtE supply chain and calculate the gate fees (and biocrude prices, when appropriate) for those different business models across all four deployment cases. The full derivations of those gate fees are presented in C. In Section 5, we consider how the economic performance of HTL plants and biorefineries changes with a) changes in the economies of scale for those facilities and b) changes in the discount rate used to assess the Net Present Value (NPV) of those facilities. Additional plots are provided in Appendix A. Finally, in Section 6, we discuss the significance of the model itself and the results presented in the previous sections.

Again, we want to emphasize that this modelling approach and the associated analyses presented here (including the gate fee schemata) are demonstrated using HTL but could easily be applied, with minor changes, to other WtE technologies. The point here is to be able to take scalable cost curves, performance data, and feedstock routing data and use them to study key parameters to characterize the relationships within the WtE supply chain, and to understand economic and operational boundaries – all without actually requiring the effort of solving the model itself. With this information in hand, we are then well-positioned to assess any particular WtE siting solution, whether it is proposed by domain experts or produced by the solution of the optimization model.

2. Model description

The following formulations calculate the NPV over the \(T\) years of WtE operations. We assume that we have a capital cost divided evenly among \(T_{build}\) years of construction (for WtE plants), a constant annual operating cost over the \(T - T_{build}\) years of operation, and constant daily revenues 365 days/year over those same years of operation; these assumptions could be modified for the sake of greater realism, but they provide a reasonable baseline from which to start. Amalgamating CAPEX and OPEX without regard for the sequential nature in which the two

## Page 3

costs are incurred would simplify the analysis, but this division between construction and operations, and the NPV calculations stemming from that division, is intended to more accurately reflect the nature of the financial investment represented by an HTL plant. Furthermore, though we will not do so in this paper, the financial returns on a particular HTL plant could be analyzed as a function of time (e.g., number of years to recover the NPV of the CAPEX). All costs and revenues are discounted, on an annual basis, using a discount rate \(\delta\). This leads to

\[
NPV = \left( \sum_{t=T_{build}}^{T-1} \frac{365 \times \text{Daily Operating Revenue} - \text{OPEX}}{(1 + \delta)^t} \right) \\
- \sum_{t=0}^{T_{build}-1} \frac{\text{CAPEX}}{T_{build}} \frac{1}{(1 + \delta)^t} \\
= (365 \times \text{Daily Operating Revenue} - \text{OPEX}) \left( \frac{1 - (1 + \delta)^{-(T-T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \\
- \frac{\text{CAPEX}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right)
\]

(1)

The waste producers, HTL plants, and biorefineries will use this formulation, though the waste producers will have no CAPEX, as they already exist, and the NPV calculations in the Co-Location case will consider each HTL-biorefinery pair as a single entity. We can also consider ROI as another measure of economic performance:

\[
ROI = \frac{\text{Net Revenue}}{\text{Capital Investment}} \\
= \frac{(365 \times \text{Daily Operating Revenue} - \text{OPEX}) \times (T - T_{build})}{\text{CAPEX}}
\]

(2)

Note that the NPV depends on the discount rate \(\delta\) whereas the ROI does not. Here, and in the rest of the paper, our base unit for calculations is Metric Ton(s) Dry Waste (MTDW), and we will also use Gallons Gasoline Equivalent (GGE) for renewable diesel prices and conversion efficiencies, which typically have fuel properties and a heating value similar to petroleum diesel, and can be used as a drop-in fuel for existing engines. For parameter definitions and values, see Tables 1 and 2. Because of the \(T\), \(T_{build}\), and \(\delta\) values being used, an NPV of 0 corresponds to an ROI of 1.33:

\[
(365 \times \text{Daily Operating Revenue} - \text{OPEX}) \times (T - T_{build}) \\
= \frac{\text{CAPEX}}{\left( \frac{1-(1+\delta)^{-T_{build}}}{\delta(1+\delta)^{T_{build}}} \right) (T - T_{build})}
\]

(3)

Table 2 summarizes typical feedstock parameter values for several key WtE feedstocks. Note that the values in Tables 2 and 3 were drawn from the literature, and are intended to reflect typical feedstock properties and the emerging state of HTL technology in the US. The ranges of the feedstock-specific parameters in Table 2 inform the ranges of the associated values considered in the various plots presented later in this paper. Furthermore, those plots present parameter relationships over a range of values precisely because we expect these parameter values to vary spatiotemporally.

The ash content for each feedstock varies widely in the literature and depends on waste source type and management practices. The ash content of untreated sludge is estimated to be 15% [5]. We assume that manure could be managed to same ash target as sludge. The ash content of food waste co-mingled with solid waste is assumed to be 28%, but this could be reduced to < 10% through source separation of organics. The ash content of fats, oils, and greases (FOGs) is not well documented and is assumed to be 5%. The biocrude density of 0.98 g/ml and biocrude yield rate of 45 wt% (biocrude g/g Ash-Free Dry Mass (AFDM)), or 0.121 gal/kg, are based on experimental data for blended sludge and food waste published in the 2021 HTL State of Technology (SOT) report [7].

Disposal prices reflect the total average cost of typical waste management, including treatment, transport, and disposal costs. The negative disposal cost for FOGs of $551/MTDW represents the weighted average market price of FOG reported in the 2021 HTL SOT [7] and reflects current competitive uses for FOG components. Food waste is typically landfilled or incinerated, therefore the disposal cost reflects the (data year) 2018 national weighted average landfill tipping fee of $52.20 per wet tonne [11], or $174/MTDW assuming an average solids content of 30%. Manure handling costs of $50/MTDW are based on the midpoint of average to high (99th percentile) modeled estimates of comprehensive nutrient management plan compliance costs for large manure producing farms [12]. Sludge handling costs of $440/MTDW represent average wastewater solids treatment and disposal costs [5,13].

The truck capacity values are calculated by multiplying the volumes of the known truck types typically used to transport each feedstock by average feedstock density and dry fraction values. Untreated, dewatered wastewater solids and partially dewatered manure are both assumed to be transported in a covered container truck with a capacity of 30 cubic meters, which is typical for hauling biosolids [14]. With respect to food waste, a typical garbage collection truck operating in an urban environment holds between 12 and 14 wet, compact short tons of waste [15]. Therefore, we assume a similarly sized, 20.6 m³ Rotorac 27R truck [16] is used to carry food waste. FOG is assumed to be transported using smaller specialized trucks with a capacity of 10 cubic meters.

CAPEX and OPEX are calculated via equations of the form \(aq^{1-\gamma}\), where \(q\) is throughput; \(\gamma > 0\) indicates beneficial economies of scale. The regressions used to calculate the CAPEX and OPEX \(\alpha\) and \(\gamma\) coefficients for HTL and biorefineries are provided in Appendix A (Fig. A.18). Total CAPEX and annual OPEX costs for HTL are estimated by scaling modeled costs for HTL plants ranging in scale from 10 to 1000 US dry tons per day (9 to 900 MTDW) using the costing methodology presented in the 2022 HTL Design Study and adjusting the cost basis to 2020 [8]. Annual OPEX does not include incentives or potential savings for avoided disposal. The CAPEX and annual OPEX regressions are, respectively,

\[
\text{CAPEX (SM)} = 1.5921 \left[ \frac{\text{MTDW/Day}}{0.7068} \right]^{0.7068} \\
\text{OPEX (SM)} = 0.4447 \left[ \frac{\text{MTDW/Day}}{0.6811} \right]^{0.6811}
\]

(4) (5)

Total CAPEX and annual OPEX costs for biorefineries are estimated for throughput scales ranging from 5600 to 226,000 gallons of biocrude per day using the same costing methodology as HTL [8]. The CAPEX and

## Page 4

Table 2

| Var          | Description                                                                 | Units   | FOGs | Food | Manure | Sludge |
|--------------|------------------------------------------------------------------------------|---------|------|------|--------|--------|
| \( p_{ash,l} \) | Ash-Free Dry Mass                                                             | kg AFDM | 950  | 720  | 850   | 850    |
| \( q_{crude,l} \) | Biocrude Yield                                                               | kg AFDM | 0.121| 0.121| 0.121 | 0.121  |
| \( p_{dispose,l} \) | Disposal Cost                                                               | MTDW   | -551 | 174  | 50    | 440    |
| \( m_{track,l} \) | Waste Truck Capacity                                                         | MTDW   | 9    | 3.66 | 8.06  | 9.68   |
| \( \bar{p}_{biocrude,l} \) | Biocrude Equivalent Price for \( p_{biocrude} = 1.77 \)             | MTDW   | 204  | 155  | 183   | 183    |

Table 3

Nomenclature – Parameters without Fixed Values.

| Parameter          | Description | Unit |
|--------------------|--------------|------|
| \( c_{transp,l} (x_j, x_s) \) | Transport time from \( j \) to \( s \) for waste type \( l \) | Hours |
| \( c_{transp,crude} (x_s, x_s) \) | Transport time from \( s \) to \( v \) for biocrude | Hours |
| \( p_{biocrude} \) | Biocrude sale price | \( \frac{\text{$S$}/ \text{Gallon Biocrude}}{\text{MTDW/Day}} \) |
| \( q_{dispose,l} \) | Waste (of type \( l \)) produced at \( j \) | MTDW/Day |
| \( m_{track,crude} \) | Biocrude truck capacity | Gallons/Truck |
| \( p_{GGE} \) | Gallon Gasoline Equivalent Price | \( \frac{\text{$S$}/ \text{Gallon Renewable Diesel}}{\text{MTDW/Day}} \) |
| \( p_{pipeline,crude} \) | Pipeline Transport Cost | \( \frac{\text{$S$}/ \text{Gallon Renewable Diesel}}{\text{MTDW/Day}} \) |

annual OPEX regressions (Appendix A, Fig. A.19), are, respectively,

\[
\text{CAPEX (SM)} = 0.044 \left[ \text{MTDW/Day} \right]^{0.7097} \tag{6}
\]

\[
\text{OPEX (SM)} = 0.1058 \left[ \text{MTDW/Day} \right]^{0.4459} \tag{7}
\]

For the Co-location case, the cost curves likely overestimate costs, as co-location with major waste producers often provides opportunities for cost reduction synergies by leveraging partner property, planning, permits, utilities, personnel, as well as waste formatting, conveyance, and residuals management systems.

The Biocrude Equivalent Price (BEP) is a metric that imputes the unit value of biocrude onto the waste as a feedstock-agnostic way to evaluate sensitivities. It is calculated as the product of an assumed biocrude price, the conversion efficiency (e.g., 0.121 biocrude gal/kg AFDM feedstock), and a converted feedstock mass factor (e.g., 850 AFDM kg/MTDW). The assumed biocrude price paid to HTL plants is \( \frac{1}{1.77} \), which represents the 15-year (2008-2022) national annual average US Crude Oil Domestic Acquisition Cost by Refiners [17]. BEP values in this study typically span the range of BEP values calculated for different feedstocks in Table 2.

Feedstock dry mass fraction and density values reflect typical as-delivered waste conditions. Sludge density (1075 kg/m³) and solids content (30 %) are based on average literature values for dewatered sludge [18]. Manure is assumed to have the same density as sludge but a lower solids content (25 %) to reduce dewatering requirements for waste producers. For food waste, a dry mass fraction of 30 % is based on average literature values while the density (593 kg/m³) is equivalent to the minimum compaction rating of the model truck assumed to deliver the waste. FOG typically has a high solids content (90 %) and is assumed to have the same density as water (1000 kg/m³).

Tables 3 and 4 present the variables and additional parameters that will be varied in the various parameter sweeps and sensitivity studies provided in the remainder of this section.

2.1. Co-processing

Let us assume that we can calculate the time required to send a truckload of waste of type \( l \) from waste producer \( j \) to HTL plant \( s \): \( c_{transp,l} (x_j, x_s) \); note that this will include round-trip travel plus loading and unloading time. Then the total cost of shipping \( q_{j(l)s} \) waste from \( j \) to \( s \) is

\[
\alpha_{hour} c_{transp,l} (x_j, x_s) q_{j(l)s} \frac{m_{track,l}}{m_{track,l}}
\]

We assume that if the processor and producer are co-located, then transport, loading and unloading are not required. Each waste producer \( j \) produces a single type of waste \( l(j) \) and pays any necessary gate fees and transportation costs; in this convention, a positive gate fee means that the waste producer pays the HTL plant a tipping fee, and a negative gate fee means that HTL plant pays the waste producer for feedstock. For the time being, we assume that each HTL plant has a single gate fee \( p_{ls} \) for each waste type \( l \) that it accepts, but we will relax that assumption later. The waste producer also pays for the disposal of any waste not sent to an HTL plant. Given that each waste producer wants to minimize costs, for waste producer \( j \) (with waste type \( l(j) \)), we get:

\[
\min_{q_{j(l)s}} 365 \left[ \sum_{s} \left( p_{l(j)s} + \frac{\alpha_{hour} c_{transp,l} (x_j, x_s)}{m_{track,l}} q_{j(l)s} \right) q_{j(l)s} \right. \\
\left. + \left( q_{dispose, j(l)}^{W} - \sum_{s} q_{j(l)s}^{W} \right) p_{dispose, l(j)}^{W} \right] \\
\left. \times \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta (1 + \delta)^{T_{build}}} \right) q_{dispose, j(l)}^{W} \geq \sum_{s} q_{j(l)s}^{W} \right] \\
0 \leq q_{j(l)s}^{W}
\]

(9)
(10)
(11)

Note that the NPV calculation occurs over the same time horizon as the operation of the HTL plants (i.e., \( T - T_{build} \) years); we do not consider the \( T_{build} \) years of construction because waste cannot be processed during that period. However, if we are just considering the waste producer, the time horizon is irrelevant, as the optimal solution does not change when the objective is multiplied by a positive scalar.

Each HTL plant obtains revenue by selling biocrude at a fixed price and by accepting waste (with its associated gate fees); the economics of the traditional refineries to which the biocrude is sent are excluded from the analysis in the Co-Processing case, but the cost of sending biocrude via pipeline to a refinery is incorporated as a fixed cost \( p_{pipeline,crude} \) into \( p_{biocrude} \). The CAPEX and annual OPEX curves are nonlinear functions of waste throughput, as described previously. Symbolically, we represent

## Page 5

both of these curves as functions of the form  

\[\alpha \left(\sum_{l} q_{ls}^{T}\right)^{1 - \gamma_{H, \text{rep}}}\]  

Note that HTL CAPEX and OPEX both depend on total waste throughput, not the relative composition of that throughput and that \(\gamma > 0\) indicates that both a benefit from economies of scale. The NPV-based optimization for HTL plant \(s\) is then  

\[\begin{array}{rl} & {\underset {q_{ls}^{T}}{\max}\left[365\sum_{l}\left(p_{biocrud}e\eta_{crud,e,l}\rho_{l} + p_{ls}\right)q_{ls}^{T} - \alpha_{htl,op}\left(\sum_{l} q_{ls}^{T}\right)^{1 - \gamma_{H, \text{rep}}}\right]}\\ & {\quad \times \left(\frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}}\right)}\\ & {\quad -\frac{\alpha_{htl,cap}\left(\sum_{l} q_{ls}^{T}\right)^{1 - \gamma_{H, \text{rep}}}}{\gamma_{H, \text{rep}}}\left(\frac{1 - (1 + \delta)^{-T_{build}}}{\delta}\right)}\\ & {\quad \sum_{l} q_{ls}^{T}\sum_{l} q_{ls}^{T}}\\ & {0\leq q_{ls}^{T}} \end{array} \quad (13)\]  

Finally, we have a market clearing process whereby  

\[\sum_{j} q_{js}^{W} = q_{ls}^{T} \quad (16)\]  

This equality represents, in effect, the fact that the waste producers and waste processors must agree on the quantity of waste transacted. The implicit process of negotiation leads to an associated market price for that waste. As such, the waste becomes a commodity with a variable price that could be positive (the waste producer pays the waste processor to accept waste) or negative (the waste processor purchases feedstock from the waste producer). The latter differs from current practice in that producers typically pay a tipping fee to dispose of waste (except for some FOGs). In principle, we can solve for this price by looking at the economic equilibrium conditions (i.e., the price is produced endogenously by the model). However, in this case, we can model the separate optimizations (one for each waste producer and each HTL plant) as a single optimization [19]. When we combine the two sets of optimizations, the gate fee term cancels out. The full optimization is presented in B. From a computational perspective, this single optimization is much easier to solve than the two sets of simultaneous optimization problems.  

### 2.2. Co-location  

The Co-Processing formulation simplifies the WTE economics by assuming an existing refinery pays a fixed price for biocrude. This simplification facilitates certain kinds of analyses, as later sections will show. However, it is also possible to explicitly model new biorefineries. To do so, we modify the HTL formulation and introduce co-located biorefineries that refine the biocrude produced by the HTL plants. In this case, there are separate CAPEX and OPEX curves for both the HTL and the co-located biorefinery, but we treat them together as a single entity. The formulation does not explicitly model synergies between the co-located facilities, but those synergies may be implicit in the \(\alpha\) and \(\gamma\) parameters. Note that the biorefining CAPEX and OPEX depend on biocrude throughput, not waste throughput. The optimization for HTL \(s\) (with co-location) is therefore  

\[\underset {q_{ls}^{T}}{\max}\left[365\sum_{l}\left(p_{GGE}H_{GGE}\eta_{fuel}\eta_{crud,e,l}\rho_{l} + p_{ls}\right)q_{ls}^{T} - \alpha_{htl,op}\left(\sum_{l} q_{ls}^{T}\right)^{1 - \gamma_{H, \text{rep}}}\right]\]  

\[-\alpha_{htl,ref,op}\left(\sum_{l}\eta_{crud,e,l}\rho_{l}q_{ls}^{T}\right)^{1 - \gamma_{H, \text{rep}}}\left(\frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}}\right)\]  

\[\sum_{l} q_{ls}^{T} = \sum_{l} q_{ls}^{T} \quad (20)\]  

\[\sum_{l} q_{ls}^{T} = \sum_{l} q_{ls}^{T} \quad (21)\]  

\[\sum_{l} q_{ls}^{T} = \sum_{l} \eta_{crud,e,l} \rho_{l} q_{ls}^{T} \quad (22)\]  

\[0 \leq q_{ls}^{T} \quad (23)\]  

The difference is that \(p_{biocrud}\) is replaced by  

\[\sum_{v}\left[p_{v} - \frac{\alpha_{hour}c_{transp,crude}\left(\mathbf{x}_{s},\mathbf{x}_{v}\right)}{m_{truck,crude}}\right] \quad (24)\]  

which represents the price paid by refinery \(v\) for the biocrude \((p_{v})\) and the costs of transporting the biocrude by tanker truck; the produced biocrude is potentially divided among different biorefineries. To make the optimization problem easier to express, we create additional variables \(q_{sv}^{T}\) and explicitly represent the conversion of waste to biocrude in (22). The optimization for biorefinery \(v\) is  

\[\underset {q_{v}^{R}}{\max}\left[365\left(p_{GGE}H_{GGE}\eta_{fuel} - p_{v}\right)q_{v}^{R} - \alpha_{ref,op}\left(q_{v}^{R}\right)^{1 - \gamma_{ref,op}}\right]\]  

\[\times \left(\frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}}\right)\]  

\[-\frac{\alpha_{ref,cap}\left(q_{v}^{R}\right)^{1 - \gamma_{ref,cap}}}{T_{build}}\left(\frac{1 - (1 + \delta)^{-T_{build}}}{\delta}\right) \quad (25)\]  

\[q_{max}^{R} \geq q_{v}^{R} \quad (26)\]  

\[0 \leq q_{v}^{R} \quad (27)\]  

Note that this assumes the same construction time and lifetime for the biorefineries as the HTL plants. There is also an additional market clearing condition  

\[\sum_{s} q_{sv}^{T} = q_{v}^{R} \quad (28)\]  

that implicitly produces the price of biocrude \((p_{v})\) . The waste producer problem and market clearing conditions remain the same as in the Co- Processing case. As in both of the previous cases, we can combine the different sets of optimizations into a single optimization where the gate fees cancel out (see Appendix B).

## Page 6

2.4. Standalone biorefining with pipelines

The previous Standalone Biorefining case assumed that the HTL plants would transport biocrude by tanker truck to a biorefinery, and the costs of transportation would therefore depend on the travel time between the HTL plants and the biorefineries. However, in practice, as petroleum supply chains mature, crude oil is typically transported by privately owned pipelines at fixed prices that vary by origin and destination. Therefore, we model a second Standalone Biorefining case where the transportation cost

\[
a_{hour_{transp, crude}} (x_s, x_v) \\
m_{truck, crude}
\]

(29)

is replaced by a constant average pipeline use fee \( p_{pipeline, crude} \) which does not depend on distance. Note that this is the same transportation cost as in the Co-Processing case.

3. Analysis

For the sake of brevity and legibility, throughout this section, we will present representative plots for various quantities of interest given certain parameter values. When appropriate, additional plots for different parameter values are provided in Appendix A for comparison purposes.

3.1. Waste producers

If the gate fees and all locations are fixed, the waste producer's optimization problem is linear, so the optimality conditions

\[
0 \leq 365 \left[ \left( p_{ls} + \frac{a_{hour_{transp, l}} (x_j, x_s)}{m_{truck, l}} \right) - p_{dispose, l(j)} \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) + p_j^W \perp q_{jls}^W \geq 0 \tag{30}
\]

\[
0 \leq q_{dispose, j(l)}^W - \sum_s q_{j(l)s}^W \perp p_j^W \geq 0 \tag{31}
\]

are both necessary and sufficient to uniquely define a solution (barring degeneracy). Note that

\[
0 \leq x \perp y \geq 0 \Rightarrow x \geq 0, y \geq 0, xy = 0 \tag{32}
\]

We can observe two key points from these optimality conditions. Firstly, if

\[
\left( p_{ls} + \frac{a_{hour_{transp, l}} (x_j, x_s)}{m_{truck, l}} \right) - p_{dispose, l(j)}^W > 0 \tag{33}
\]

then \( q_{jls}^W = 0 \), and thus no waste will be sent on route \( j-s \). This means that a waste producer will only ship waste if the combined cost of the gate fee and transportation is less than the baseline disposal cost and that, in general, lower gate fees and higher disposal costs will induce waste producers to ship their waste farther. Secondly, if

\[
s^* (j) = \arg \min_s \left( p_{ls} + \frac{a_{hour_{transp, l}} (x_j, x_s)}{m_{truck, l}} \right) \\
0 > \left( p_{ls}^W + \frac{a_{hour_{transp, l}} (x_j, x_s^*)}{m_{truck, l}} \right) - p_{dispose, l(j)}^W \tag{35}
\]

then all of the waste produced by \( j \) will be shipped to \( s^* \) and \( q_{j(l)s}^W = q_{dispose, j(l)}^W \). The logic here is slightly more involved than that of the first observation:

- If (35) is true, then

\[
- 365 \left[ \left( p_{ls}^W + \frac{a_{hour_{transp, l}} (x_j, x_s^*)}{m_{truck, l}} \right) - p_{dispose, l(j)}^W \right] = p_j^W > 0 \tag{36}
\]

and therefore \( q_{jls}^W > 0 \) (i.e., at least some waste gets shipped to \( s^* (j) \)).

- Since \( p_j^W > 0 \), \( q_{dispose, j(l)}^W = \sum_s q_{j(l)s}^W \) (i.e., all of the waste gets shipped).

- If \( s^* (j) \) is unique, which is what we would typically expect, then

\[
365 \left[ \left( p_{ls} + \frac{a_{hour_{transp, l}} (x_j, x_s)}{m_{truck, l}} \right) - p_{dispose, l(j)}^W \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) + p_j^W > 0 \tag{37}
\]

for all \( s \neq s^* (j) \), which means that \( q_{jls}^W = 0 \) for all such \( s \) (i.e., waste is not sent to plants other than \( s^* (j) \)).

- If \( q_{jls}^W \) is only nonzero for \( s = s^* (j) \) and \( q_{dispose, j(l)}^W = \sum_s q_{j(l)s}^W \), then \( q_{dispose, j(l)}^W = q_{j(l)s}^W \) (i.e., all of the waste gets sent to \( s^* (j) \)).

The degenerate case where \( s^* (j) = \{s_1, s_2\} \)

\[
p_{ls_1} + \frac{a_{hour_{transp, l}} (x_j, x_{s_1})}{m_{truck, l}} = p_{ls_2} + \frac{a_{hour_{transp, l}} (x_j, x_{s_2})}{m_{truck, l}}, s_1 \neq s_2 \tag{38}
\]

will be an exception, in that the waste producer will be indifferent between HTL plants \( s_1 \) and \( s_2 \). This could arise if one of the HTL plants is at its upper capacity bound, but it would otherwise be highly unlikely. Regardless, in this case, there will be infinitely many equally optimal solutions. If we ignore that possibility, we can use this information to calculate maximum feasible round-trip travel times for waste producers

\[
c_{transp, l} (x_j, x_s) \leq \frac{m_{truck, l} (p_{dispose, l}^W - p_{ls})}{a_{hour}} \tag{39}
\]

and plot the relationship between gate fee, travel time, truck capacity, and disposal cost as shown in the sample plot in Fig. 1 (additional plots in Fig. A.20).

For reference, note the disposal costs and truck capacities for different feedstocks presented in Table 2. The plot indicates that even with

## Page 7

a \( \Phi \)/MTDW gate fee, the disposal cost alone is sufficient to motivate a round trip of over 24 hours (e.g., 8 MTDW/Truck and a disposal price of \( \Phi \)/300/MTDW). If the waste producer is paid for waste (i.e., the gate fee is negative), that maximum round trip time can increase to over 48 hours. The use of negative gate fees to represent organic waste disposal may not be consistent with current practice for most wastes, but we will justify the choice of gate fee range via additional results later in this paper.

### 3.2. HTL plant

Because of the CAPEX and OPEX economies of scale, the HTL optimization (considered separately from the waste producer) is actually concave, not convex, for all of the cases under consideration. As such, its optimality conditions are necessary but not sufficient and thus not as helpful as the waste producer optimality conditions. That being said, such conditions can be used to show that, when biorefineries are explicitly modeled, each HTL plant will ship all of its biocrude to a single biorefinery under most (i.e., non-degenerate) conditions. The mathematical logic in this regard is identical to that of the waste producer, so we will not repeat the analysis done in the previous section.

We can instead look at the NPV calculation directly. In looking at NPV, there are three separate quantities that we may want to vary: the net sale price of the final biofuel, gate fees, and the incoming waste streams \( q_{1s} \). For Co-Processing, the sale price is \( p_{biocrude} \) (which implicitly includes transportation costs), for Co-Location, the sale price is \( p_{GGE} \), for Standalone Biorefining with Trucks, the net sale price is

\[
p_v = \frac{a_{hour} c_{transp} (x_s, x_v)}{m_{truck, crude}} \tag{40}
\]

For Standalone Biorefining with Pipelines, the net sale price is \( p_v - p_{pipeline, crude} \). Co-Location must be analyzed separately, but for simplicity's sake, we will carry out the HTL plant analysis for the Co-Processing and Standalone Biorefinery cases using an effective net price for biocrude. This effective net price is functionally equivalent to \( p_{biocrude} \) so we will use \( p_{biocrude} \) to represent it. With multiple feedstock types, varying all of the possible parameters would result in a large space to explore. However, by considering average and total quantities, we can simplify this significantly to

\[
\bar{q}_s^T \equiv \sum q_{1s}^T \tag{41}
\]

\[
\bar{p}_s \equiv \frac{\sum p_{1s} q_{1s}^T}{\bar{q}_s^T} \tag{42}
\]

\[
\bar{\eta}_s \equiv \frac{\sum n_{crude, l} p_{1l} q_{1s}^T}{\bar{q}_{1s}^T} \tag{43}
\]

\[
\bar{p}_{biocrude, s} \equiv p_{biocrude} \bar{\eta}_s \tag{44}
\]

where \( \bar{p}_{biocrude, s} \) is the biocrude equivalent price (i.e., the price of dry waste based on the amount of biocrude to which it can be converted) for HTL \( s \), \( \bar{\eta}_s \) is the average waste-to-biocrude conversion efficiency, \( \bar{p}_s \) is the average gate fee, and \( \bar{q}_s^T \) is the total waste throughput. HTL plant NPV is then

\[
[365 (\bar{p}_{biocrude, s} + \bar{p}_s) \bar{q}_s^T - a_{htl, op} (\bar{q}_s^T)^{1-\gamma_{htl, op}}] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{a_{htl, cap} (\bar{q}_s^T)^{1-\gamma_{htl, cap}}}{\bar{q}_s^T} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \tag{45}
\]

In the Co-Location NPV calculation, as in the regression, the biorefinery CAPEX and OPEX curves depend on biocrude throughput, not waste throughput. The NPV for this case is therefore

\[
[365 (p_{GGE} H_{GGE} n_{crude} \bar{\eta}_s + \bar{p}_s) \bar{q}_s^T - a_{htl, op} (\bar{q}_s^T)^{1-\gamma_{htl, op}}] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{a_{htl, cap} (\bar{q}_s^T)^{1-\gamma_{htl, cap}}}{\bar{q}_s^T} + \frac{a_{htl, ref, cap} (\bar{\eta}_s \bar{q}_s^T)^{1-\gamma_{htl, ref, cap}}}{\bar{q}_s^T} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \tag{46}
\]

#### 3.2.1. Co-processing and standalone biorefining plots

Fig. 2 shows NPV contour plots for a sample BEP value (roughly in the middle of the values presented in Table 2). We do not necessarily expect cost-effective HTL plant scales as high as 10,000 MTDW/day to emerge from any eventual siting analysis, but extending the contour plot axes makes it easier to see how the economies of scale work at the upper end of what may be achievable. The plot indicates that even with a negative gate fee, we can still achieve a positive NPV (across a range of BEPs, in fact). NPV also increases, all other things held constant, with plant size because of the economies of scale for an HTL plant. Similar comments apply to the ROI plots in Fig. 3: there are double-digit ROI values across

## Page 8

a large part of the parameter space being considered. Figs. 2 and 3 (additional plots in Figs. A.21 and A.22) indicate there is strong economic motivation to build larger HTL plants.

Instead of calculating NPV in general, we can look at the break-even criteria (i.e., NPV = 0) more specifically and see how manipulating two parameters affects a third when subject to the break-even conditions. The upper plot in Fig. 4 shows BEP under break-even conditions as a function of gate fee and HTL plant scale. The plot indicates that even with a small gate fee (approximately $100/\text{MTDW}$), HTL plants processing more than 5000 MTDW/day can give away the biocrude for free ($\bar{p}_{biocrude,s} = 0$, where $\bar{p}_{biocrude,s}$ is the BEP for HTL $s$ as defined above) and still break even. With a larger (more positive) gate fee, the HTL plant could pay someone to remove the biocrude ($\bar{p}_{biocrude,s} < 0$) and likewise still break even.

The middle plot in Fig. 4 shows how gate fees change with respect to BEP and HTL plant scale under break-even conditions. Compare the range of BEP values ($\bar{p}_{biocrude,s}$) in the middle plot to the range of BEP values ($\bar{p}_{biocrude,l}$) in Table 2. Any of the feedstocks in Table 2 would enable the HTL plant to pay waste producers for most of the plant sizes under consideration; the break-even gate fees are all negative except for relatively small HTL plants. These negative gate fees, moreover, incentivize waste producers to ship their waste farther than they would if we were to assume only positive gate fees (e.g., compare the plots in Fig. 1). Finally, the bottom plot of Fig. 4 shows break-even plant size using a log scale. The extra-thick black line shows the boundary

$$\bar{p}_{biocrude,s} + \bar{p}_s = 0$$  (47)

beyond which it is not possible for the HTL plant to break even at any scale. At this point, the cost of paying for the waste is equivalent to the biocrude revenue, so any non-zero CAPEX or OPEX costs will produce a negative NPV; the break-even plant size goes to infinity as this boundary is approached. With no gate fee and a BEP of $180/\text{MTDW}$, the HTL plant needs to process about 1000 MTDW/day to break even. Moderate gate fees ($100-200/\text{MTDW}$) reduce this by roughly an order of magnitude.

If the HTL plants have to transport their biocrude to refineries and the travel cost depends on distance, as in the Standalone Biorefining with Trucks case, then we can also perform travel time calculations similar to those done for the waste producers. In this case, though, we have to make a few modifications. The HTL plant NPV for the Standalone Biorefining with Trucks case is

$$\left[ 365 \left( \left( p_{v^s} - \frac{\alpha_{hour} c_{transp.crude} (x_s, x_{v^s}(s))}{m_{truck.crude}} \right) \bar{\eta} + \bar{p}_s \right) \bar{q}_s^T - \alpha_{htl.op} (\bar{q}_s^T)^{1-\gamma_{htl.op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta (1 + \delta)^{T_{build}}} \right) - \frac{\alpha_{htl.op} (\bar{q}_s^T)^{1-\gamma_{htl.op}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \right]$$  (48)

Therefore, for non-negative NPV, our travel time must satisfy

$$c_{transp.crude} (x_s, x_{v^s}(s)) \leq \frac{m_{truck.crude} / \bar{\eta}_s}{\alpha_{hour}} \left[ p_{v^s}(s) \bar{\eta}_s + \bar{p}_s - \frac{1}{365} \alpha_{htl.op} (\bar{q}_s^T)^{-\gamma_{htl.op}} \frac{1}{T_{build}} \times \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta (1 + \delta)^{T_{build}}} \right) \right]^{-1}$$  (49)

For plotting purposes, we consider $p_{v^s}(s) \bar{\eta}_s + \bar{p}_s$ as the combined revenue from gate fees and biocrude sales and $m_{truck.crude} / \bar{\eta}_s$ as the dry waste-equivalent biocrude transportation capacity per truck. We can then plot maximum travel time against transportation capacity and HTL plant size for different combined revenue levels, as shown in Fig. 5. In these plots, the 0 contour line indicates points at which the HTL plant cannot afford to transport biocrude and still maintain a positive NPV, and negative travel times indicate economically infeasible regions. At lower levels of revenue per MTDW (see Appendix A), an HTL plant needs to process approximately 5000 MTDW/day to transport biocrude at all (compare with Figs. 2 and 4). As revenue increases, the maximum round-trip travel time quickly surpasses 100 hours. Given that the round-trip drive time between the Atlantic and Pacific coasts of the continental United States is approximately 100 hours, this means that, at these parameter ranges, it could be profitable for an HTL plant to transport biocrude anywhere within the continental United States.

## Page 9

The plot in Fig. 5 (additional plots in Fig. A.23) assumes a combined reference revenue – for the purpose of this plot, it does not matter whether the revenue is coming from a gate fee, from biocrude sales, or from some combination of the two. It also uses MTDW equivalent per truck instead of biocrude gallons/truck because of the \(m_{truck,crude}/\bar{\eta}_s\) term in the HTL travel time calculation: if we were to use \(m_{truck,crude}\) as the x-axis for the plots, we would have to provide multiple plots for different average conversion efficiency \(\bar{\eta}_s\) values. For reference, if \(m_{truck,crude}\) is 5000 gallons/truck, then \(m_{truck,crude}/\bar{\eta}_s\) ranges from 43.5 MTDW equivalent/truck for FOGs to 57.4 MTDW equivalent/truck for food. Given the feedstocks provided in Table 2, Fig. 5 considers \(m_{truck,crude}\) values from approximately 5000 gallons/truck to 10,000 gallons/truck. The analysis of the maximum biocrude transportation time in (49) reduces down to the following bound

\[
c_{transp,crude} (\mathbf{x}_s, \mathbf{x}_v) \leq A + \frac{B}{\bar{\eta}_s} \tag{50}
\]

\[
A = \frac{m_{truck,crude}}{\alpha_{hour}} p_{v^*(s)} \tag{51}
\]

\[
B = \frac{m_{truck,crude}}{\alpha_{hour}} \left[ \bar{p}_s - \frac{1}{365} \alpha_{ht,op} (\bar{q}_s^T)^{-\gamma_{ht,op}} - \frac{1}{365} \frac{\alpha_{ht,op} (\bar{q}_s^T)^{-\gamma_{ht,op}}}{T_{build}} \left( 1 - (1 + \delta)^{-T_{build}} \right) \right] \left( \frac{1 - (1 + \delta)^{-(T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} \tag{52}
\]

If \(B > 0\) and \(A + B/\bar{\eta}_s > 0\), then a less efficient waste-to-biocrude process (i.e., a smaller \(\bar{\eta}_s\)) produces a longer economically feasible travel time. Conversely, if \(B < 0\) and \(A + B/\bar{\eta}_s < 0\), then a less efficient waste-to-biocrude process produces a shorter economically feasible travel time. Essentially, the behavior depends on where the HTL plant's profits are coming from. If gate fees alone are enough to make the HTL plant profitable (i.e., \(A\) is sufficiently large), then the maximum feasible biocrude travel time is inversely proportional to conversion efficiency. At that point, the HTL plant just needs to be able to get rid of the biocrude using the (fixed) revenue from gate fees – the lower the conversion efficiency, the less biocrude there is to get rid of (and thus the farther it can be transported). If the HTL plant requires the sale of biocrude to make money, the maximum feasible biocrude travel time is proportional to the conversion efficiency, which is what we would naturally expect. In other words, our analysis of the mathematical model reveals the potential for the same kind of system to display opposite behaviors while also quantitatively identifying the condition that determines which behavior will be economically rational.

### 3.2.2. Co-location plots

In the Co-Location case, plotting results across the relevant parameter value ranges is more difficult because there is an additional parameter compared to the Co-Processing and Standalone Biorefining cases. In those cases, the BEP combines the price of biocrude \(p_{biocrude}\) and the waste-to-biocrude conversion efficiency \(\bar{\eta}_s\) into a single value \(\bar{p}_{biocrude,s}\). We cannot eliminate \(\bar{\eta}_s\) from the NPV (or ROI) calculations in the Co-Location case using a similar approach with \(p_{GGE}\), however, because \(\bar{\eta}_s\) also appears in the CAPEX and OPEX calculations for the co-located bioferinery. Showing how different quantities vary with \(\bar{\eta}_s\), therefore, requires additional plots – typically one plot per \(\bar{\eta}_s\) value. From Table 2, we can calculate that \(\bar{\eta}_s\) ranges from 87 biocrude gallons/MTDW (for food) to 115 biocrude gallons/MTDW (for FOGs); food has a lower conversion efficiency because of its higher ash content (see Fig. 2).

The Co-Location NPV values in Fig. 6 (for two different combinations of renewable diesel price and conversion efficiency parameters, additional plots in Figs. A.24 and A.25) increase as \(p_{GGE}\) and \(\bar{\eta}_s\) increase, as expected, and also show a wider range of values than the NPV Co-processing and standalone biorefining plots in Fig. 2. For example, a renewable diesel price of $2/GGE in the Co-Location case produces much lower overall NPVs than the $150/MTDW BEP case, though the $4/GGE NPV results are similar to the $225/MTDW BEP case. The effects of changes in conversion efficiency are also small. More significant, perhaps, is the fact that the NPV contours are a different shape than in Fig. 2: at larger scales, and especially around NPV = 0, the contours in Fig. 2 are “flatter” (i.e., relatively constant) with respect to changes in scale than the contours in Fig. 6. The potential improvements due to the economies of scale at larger waste throughputs are more significant in the Co-Location case because of the presence of the biorefineries and their associated CAPEX and OPEX curves.

## Page 10

Generally speaking, the ROI plots in Fig. 7 show trends similar to those found in the NPV plots of Fig. 6. The Co-Location ROIs are generally more negative than the Co-Processing and Standalone Biorefining ROIs—particularly at smaller scales—and are less scale-invariant at higher scales. Both differences are likely due to the biorefineries included in the Co-Location case. Given the conversion efficiencies considered in this paper, the co-located biorefineries need to operate at much larger scales (in terms of waste throughput for HTL) than HTL alone in order for the sale of biofuel to outweigh the associated CAPEX and OPEX costs of biorefining.

The break-even renewable diesel prices (the top plot of Fig. 8) can vary significantly with plant scale, especially at smaller scales, but they are less than \(6/GGE\) for most of the parameter values under consideration – even negative for large facilities with high gate fees. Changing the conversion efficiency \(\bar{p}_s\) within the range of values associated with the feedstocks in Table 2 has some effect on the break-even renewable diesel price: it does not move the \(p_{GGE} = 0\) contour much, but increasing \(\bar{\eta}_s\) decreases the break-even renewable diesel price extremes and vice versa (see Appendix A). Likewise, varying conversion efficiency has a similar effect on the break-even gate fee in that the \(\bar{p}_s = 0\) curve does not change much but the extremes do. The break-even gate fee is also under \(200/MTDW\) for most of the parameter values under consideration. Finally, the break-even gate fee trends are similar to those in Fig. 4 (middle plot) but with a wider range of values (more positive and more negative).

Fig. 8 (bottom plot) shows the break-even HTL plant scale for different conversion efficiency values. As in the bottom plot of Fig. 4, the extra-thick black lines in Fig. 8 indicate the boundary of feasible operations – i.e., where

\[
p_{GGE} \mu_{GGE} n_{crude} \bar{\eta}_s + \bar{p}_s = 0
\]

(53)

The effects of changes in the conversion efficiency \(\bar{\eta}_s\) are noticeable around that boundary and at higher renewable diesel prices. At \(6/GGE\) and \(100/MTDW\), for example, increasing the conversion efficiency from 85 to 115 gallons biocrude/MTDW reduces the break-even HTL scale from 363 to 246 MTDW/day (a reduction of over 30% – see Appendix A for the specific figures). Given a set intake of waste, increasing \(\bar{\eta}_s\) increases biocrude throughput and thus total renewable diesel production. The increase in renewable diesel production increases revenue, but the increase in biocrude throughput increases the biorefinery CAPEX and OPEX costs, so the overall benefits of increased efficiency are muted. For additional break-even co-location plots, see Figs. A.26, A.27, and A.28.

## Page 11

Fig. 9. Bioferinery NPV (SB).

3.2 Bioferinery

The bioferineries are subject to the same nonlinearities and nonconvexities as HTL, so we again focus on the NPV calculations rather than the optimality conditions. In this section, we consider both Standalone Biorefining cases (i.e., Pipelines and Trucking).

Based on the NPV calculations, there are two key observations to make about the Standalone Biorefining with Pipelines case. Firstly, because the biocrude transportation cost is now fixed in the form of an average pipeline fee, the optimization is indifferent with regard to the locations of the bioferineries – changing their locations has no effect on NPV, so maximizing NPV provides no information about optimal location. Secondly, for functions of the form \(a q^{1-\gamma}\), where \(\gamma \in (0, 1)\),

\[
a (q_1 + q_2)^{1-\gamma} \leq a \left( q_1^{1-\gamma} + q_2^{1-\gamma} \right)
\]  

(54)

In other words, given the form of the CAPEX and OPEX costs, this means that one large bioferinery will be more economical than two smaller bioferineries with the same total combined capacity when the biocrude is transported by pipeline. Since location does not matter in the pipeline case, it will therefore always be advantageous for all HTL plants to send their biocrude to a single bioferinery (whose location will be unspecified).

All of the following calculations for Standalone Biorefining with Trucks can therefore be applied to Standalone Biorefining with Pipelines by replacing the location-dependent truck transportation costs with a fixed \(p_{\text{pipeline, crude}}\) pipeline transit cost and by recognizing that there will always only be a single bioferinery in the Pipelines case.

Fig. 9 shows the bioferinery NPV for a sample renewable diesel price. Note that a negative biocrude price indicates that the HTL plant is paying the bioferinery to take the biocrude, as well as paying for the transportation costs. At a renewable diesel price of \(2/GGE\), a bioferinery can barely afford to pay for biocrude: the NPV = 0 curve occurs at positive but small biocrude prices for most of the bioferinery sizes considered. At a biocrude price of \(2/gallon\), the renewable diesel price needs to be about \(4/GGE\) to have a positive NPV at most scales (see Appendix A). The NPV curves improve rapidly as renewable diesel price increases, though. Similarly, ROI (Fig. 10) can vary from positive to negative triple-digits depending on the price of renewable diesel. For additional plots, see Figs. A.29 and A.30.

Fig. 11 presents sample results for bioferineries under break-even conditions. From these plots we see that even large bioferineries with negative biocrude prices (paid to take biocrude), require positive renewable diesel prices to achieve an NPV greater than 0. For example, the top plot indicates that a renewable diesel price of at least \(2/GGE\) over most scales and closer to \(3/GGE\) at smaller scales is required for bioferineries to remain economically feasible. The renewable diesel and biocrude break-even price contours are essentially just inverses of each other. In fact, we can show that the annual net revenue (excluding OPEX costs) for bioferineries only depends on the difference between the renewable diesel and biocrude prices and that, given the values in Table 1, changes to one price cause an almost equal and opposite change in the other price (assuming that NPV remains constant at 0):

\[
PGE \cdot HGGE \cdot \text{fuel} - p_{\text{bicroude}} \approx 0.994PGE - p_{\text{bicroude}}
\]  

(55)

In principle, we could simplify the plots in Figs. 9 and 10 to a single plot each for NPV and ROI (with \(0.994PGE - p_{\text{bicroude}}\) on the y-axis and bioferinery scale on the x-axis); we could similarly plot the break-even value of \(0.994PGE - p_{\text{bicroude}}\) against bioferinery scale. However, the way we have chosen to present the relevant information is easier to interpret.

4. Gate fees and biocrude prices

The prices and transaction fees paid among members of a supply chain are key factors in economic supply chain analysis. Gate fees refer to payments made between waste producers and waste processors (e.g., HTL) for waste material (feedstock). Gate fees are typically positive (i.e., waste producers pay a tipping fee to waste processors), but may also be negative (i.e., waste processors pay the waste producers for material), depending on the market value of waste. Likewise, biocrude prices paid by (bio)refineries to biocrude producers (e.g., HTL) are expected to be positive. Although it is unlikely in practice, it is also possible for biocrude prices to be negative, in which case a biocrude producer must pay refineries to accept the biocrude.

The market for HTL-derived biofuels is not yet established in the U.S. and many different transaction price schemata could be realized. Here, we develop alternative gate fee calculations to explore different options for distributing profit among members of the supply chain. To identify upper and lower boundaries on economically feasible options, we first assign all of the potential profit to either waste producers or waste processors. Then, to explore more plausible market solutions, we assume that the profit is shared in some way among waste producers and processors. These alternative gate fees are intended only to describe potential business models and their implications, rather than prescribing or predicting real-world market behavior. Other forms of profit-sharing business models could be envisioned.

For the Co-Processing and Co-Location cases, we have the following gate fee calculations:

- **Break-even HTL (feedstock-specific)** gate fee such that, each HTL plant has an NPV of 0, and all of the profit is assigned to the waste producers

## Page 12

- Profit-sharing: Unit-Value Equalized (waste producer-specific) gate fee such that, for a given HTL plant and all of the waste producers supplying it, the HTL plant's NPV per unit of waste is the same as the waste producers' cost reduction. More specifically, for any HTL plant \(s\) and any waste producer \(j\) that supplies HTL plant \(s\),

\[\frac{\text{NPV}_s}{\sum q_{ls}^T} = \frac{\text{Cost Reduction}_j}{q_{j(l)s}^W} \quad (57)\]

The profit-sharing gate fees are producer-specific by definition: in order to equalize NPV or unit-value per unit waste for each producer and its associated HTL plant, the gate fees necessarily need to vary by producer. Similarly, maximizing HTL profit requires charging different waste producers different gate fees based on their willingness to pay (which is a function of BAU disposal costs and travel distances); instituting a feedstock-specific gate fee would be suboptimal. In principle, it would be possible to define producer-specific break-even gate fees, but we chose to define the break-even gate fees on a feedstock-specific basis because they are, mathematically, much simpler to calculate. Similar logic applies to the various feedstock-specific and producer-specific gate fees described below.

For the Standalone Biorefining cases, we have to consider biocrude prices as well as gate fees, so we obtain scenarios with combinations of price options:

- Break-even (feedstock-specific) gate fee given the break-even biocrude prices (for the biorefineries) such that each HTL plant and each biorefinery has an NPV of 0 and all of the profit goes to the waste producers; note that the values of the break-even gate fees will depend on the biocrude price, so we must consider the two sets of quantities simultaneously

- Maximum HTL Profit (waste producer-specific) gate fee and break-even biocrude price (for the biorefineries) such that each waste producer has no cost reduction relative to BAU disposal, each biorefinery has an NPV of 0, and all of the profit goes to the HTL plants

- Maximum Biorefinery Profit (waste producer-specific) gate fee and break-even biocrude price (for the HTL plants) such that each waste producer has no cost reduction relative to BAU disposal, each HTL plant has an NPV of 0, and all of the profit goes to the biorefineries

- Profit-sharing: NPV Equalized (waste producer-specific) gate fee such that for a given biorefinery, for all the HTL plants supplying it, and for all of the waste producers supplying those HTL plants, each entity has the same NPV per unit of biocrude processed or produced; for the waste producers, this is calculated in terms of the amount of biocrude that could be produced by their waste. More specifically, for any biorefinery \(v\), any HTL plant \(s\) that supplies biorefinery \(v\), and any waste producer \(j\) that supplies HTL plant \(s\),

\[\frac{\text{NPV}_v}{\sum q_{ls}^R} = \frac{\text{NPV}_s}{\sum \eta_i \rho_i q_{ls}^T} = \frac{\text{NPV}_j}{\eta_{i(l)j} \rho_{i(l)j} q_{j(l)s}^W} \quad (58)\]

- Profit-sharing: Unit-Value Equalized (waste producer-specific) gate fee such that, for a given biorefinery, for all the HTL plants supplying it, and for all of the waste producers supplying those HTL plants, each biorefinery and HTL plant has the same NPV per unit of biocrude processed or producer and the waste producers have an equivalent cost reduction NPV; for the waste producers, this is calculated in terms of the amount of biocrude that could be produced by their waste. More specifically, for any biorefinery \(v\), HTL plant \(s\) that supplies biorefinery \(v\), and any waste producer \(j\) that supplies HTL plant \(s\),

\[\frac{\text{NPV}_v}{\sum q_{ls}^R} = \frac{\text{NPV}_s}{\sum \eta_i \rho_i q_{ls}^T} = \frac{\text{Cost Reduction}_j}{\eta_{i(l)j} \rho_{i(l)j} q_{j(l)s}^W} \quad (59)\]

## Page 13

Note that both with and without biorefineries, the second profit-sharing option will generally divert more profits away from the waste producers than the first profit-sharing option. As such, we would expect HTL NPVs (and biorefinery NPVs, if applicable) to be higher for the second profit-sharing option than the first.

4.1. Co-processing

The plots in the previous sections assumed or calculated an average gate fee \(\bar{p}_s\). However, for a given plant, we actually need to recover \(p_{ls}\). Calculating the minimum feasible single tipping fee per feedstock type for HTL is an under-determined problem (i.e., there is a price for each feedstock type but only a single break-even NPV criterion). However, if we impose the reasonable constraint that the marginal benefit of each feedstock must be the same, then we can solve for \(p_{ls}\) in terms of the average quantities defined above (see Appendix C for the full derivation):

\[
p_{ls} = \frac{\alpha_{htl,op}(\bar{q}_s^T)^{-\gamma_{htl,op}}}{365} + \frac{\alpha_{htl,cap}(\bar{q}_s^T)^{-\gamma_{htl,cap}}}{365T_{build}} \left( \frac{1 - (1 + \delta)^{-\tau_{build}}}{1 - \delta} \right) - p_{bioredu}e \alpha_{redu,l} \rho_l \tag{60}
\]

We can then relate this directly to the average gate fee \(\bar{p}_s$:

\[
\bar{p}_{bioredu,l} \equiv p_{bioredu}e \alpha_{redu,l} \rho_l \tag{61}
\]

\[
\Rightarrow \bar{p}_{bioredu,s} = \frac{\sum \bar{p}_{bioredu,l} q_s^T}{\bar{q}_s^T} \tag{62}
\]

\[
\bar{p}_s \equiv \frac{\alpha_{htl,op}(\bar{q}_s^T)^{-\gamma_{htl,op}}}{365} + \frac{\alpha_{htl,cap}(\bar{q}_s^T)^{-\gamma_{htl,cap}}}{365T_{build}} \left( \frac{1 - (1 + \delta)^{-\tau_{build}}}{1 - \delta} \right) - \bar{p}_{bioredu,s} \tag{63}
\]

\[
\Rightarrow \bar{p}_s - p_{ls} = \bar{p}_{bioredu,l} - \bar{p}_{bioredu,s} \tag{64}
\]

It follows that feedstocks with above-average overall conversion efficiencies will have lower gate fees: such feedstocks will have higher \(\bar{p}_{bioredu,l}\) values and thus lower \(p_{ls}\) values. We do not need a new figure to see how \(p_{ls}\) varies with biodecide price and HTL plant scale – just consider the average break-even gate fee plot in Fig. 4 and treat \(\bar{p}_{bioredu,l}\) instead of BEP (i.e., \(\bar{p}_{bioredu,s}\)) as the y-axis; what had been the contours of the average gate fee then become \(p_{ls}\). In this case, with an NPV of 0, the HTL plant is essentially passing on what would be profit to the waste producers in the form of cost savings (or possibly even profit, if the gate fee is sufficiently negative).

In the Co-Processing gate fee calculations thus far, we have assumed a single gate fee per feedstock for each HTL plant (i.e., \(p_{ls}\) for waste type \(l\) and HTL \(s\)). Depending on the circumstances, however, it may be more interesting or useful to consider producer-specific gate fees. Firstly, we can consider a maximum gate fee:

\[
p_{j(l)s} = p_{dispose,l(j)}^{W} - \frac{\alpha_{hour}c_{transp,l}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} \tag{65}
\]

This is the maximum that waste producer \(j\) would be willing to pay HTL plant \(s\) as a gate fee. If \(p_{j(l)s}\) were any larger, it would be more economical for the waste producer to dispose of the waste according to current practice. The NPV of the cost reduction would be 0 for all of the waste producers, and this gate fee would maximize the HTL plants' NPV.

As a kind of middle ground, we could consider gate fees that share any profits equally between waste processors (HTL) and waste producers. For example, let us assume equal profit per MTDW regardless of feedstock type (i.e., the NPV Equalized gate fee). This profit, \(p_{share,s}\), will be the same for all waste producers feeding HTL plant \(s\). In this case, the waste producer and the HTL plant each make a profit as opposed to the HTL plant making a profit and the waste producer simply having a cost reduction compared to current disposal practices.

These equal-profit conditions are defined as follows for HTL plant \(s\):

\[
365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{share,s} \sum_l q_s^T
\]

\[
= \left[ 365 \bar{p}_{bioredu,s} \bar{q}_s^T - \alpha_{htl,op}(\bar{q}_s^T)^{1 - \gamma_{htl,op}} \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{\alpha_{htl,cap}(\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) + 365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \sum_j p_{j(l)s} q_{j(l)s}^W \tag{66}
\]

and for all waste facilities \(j\) that feed HTL plant \(s\)

\[
p_{share,s} q_{j(l)s}^W = - \left[ \sum_m \frac{\alpha_{hour}c_{transp,l}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l(j)}} q_{j(l)s}^W \right] + \left( \frac{W}{q_{max,j(l)}} - \sum_j q_{j(l)s}^W \right) p_{dispose,l(j)} - p_{j(l)s} q_{j(l)s}^W \tag{67}
\]

These conditions define a linear system of equations in terms of \(p_{share,s}\) and the gate fees \(p_{j(l)s}\), which we can then solve (see Appendix C) to produce:

\[
p_{j(l)s} = - \frac{\alpha_{hour}c_{transp,l}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l(j)}} - p_{share,s} \tag{68}
\]

\[
p_{share,s} = \frac{1}{2} \left( \bar{p}_{bioredu,s} - \frac{\alpha_{htl,op}(\bar{q}_s^T)^{-\gamma_{htl,op}}}{365} \right) - \frac{\alpha_{htl,cap}(\bar{q}_s^T)^{-\gamma_{htl,cap}}}{365T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) - \sum_j \frac{\alpha_{hour}c_{transp,l(j)}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l(j)}} q_{j(l)s}^W \tag{69}
\]

\[
\tilde{c}_{transp,s} \equiv \frac{\sum_j \frac{\alpha_{hour}c_{transp,l(j)}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l(j)}} q_{j(l)s}^W}{\bar{q}_s^T} \tag{70}
\]

As expected, overall profitability (represented by \(p_{share,s}\)) thus increases as BEP increases and as CAPEX, OPEX, and travel costs decrease. Alternatively, we could consider the profit-sharing case where the waste producer's cost reduction per MTDW is equivalent to the HTL plant's profit per MTDW (i.e., the Unit-Value Equalized gate fee); this will shift more of the profits to the HTL plant compared to the previous profit sharing gate fee case. The calculations are almost identical, the only difference being the waste producer profit-sharing condition:

\[
p_{share,s} q_{j(l)s}^W = p_{dispose,l(j)}^{W} q_{j(l)s}^W - \sum_s \frac{\alpha_{hour}c_{transp,l}(\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l(j)}} q_{j(l)s}^W - p_{j(l)s} q_{j(l)s}^W \tag{71}
\]

\[
\bar{p}_{dispose,s} \equiv \frac{\sum_j p_{dispose,l

## Page 14

Essentially, we replace \(\bar{c}_{transp,s}\) with \(\bar{c}_{transp,s} - \bar{p}_{dispose,s}^W\) in all of the previous equal-profit calculations and proceed in the same fashion. We can then show that \(p_{share,s}\) will be higher in the Unit-Value Equalized scheme than in the NPV Equalized scheme – higher by \(0.5\bar{p}_{dispose,s}^W\), in fact. However, that does not necessarily mean that the gate fee paid by the waste producer will be lower (or more negative, to be precise):

\[
\begin{align*}
p_{j(l|j)s}^{Cost Reduction} &= p_{j(l|j)s}^{NPV} = p_{dispose,l(j)}^{W} - (p_{s}^{Cost Reduction} - p_{s}^{NPV}) \\
&= p_{dispose,l(j)}^{W} - 0.5\bar{p}_{dispose,s}^{W}
\end{align*}
\]

(73)

Therefore, for feedstocks with disposal costs less than half of the average (for the HTL plant to which they are sending their waste), the gate fee paid by the producer will be higher in the Unit-Value Equalized scheme than in the NPV Equalized scheme. In other words, the Unit-Value Equalized gate fee is more advantageous to waste suppliers with low disposal costs and the NPV Equalized gate fee is more advantageous to waste suppliers with high disposal costs. Also, it is possible that \(p_{share,s}\) might be negative for the NPV Equalized gate fees – i.e., that the sale of biocrude is not sufficient to make both the HTL plant and its waste suppliers profitable. In this case, the NPV Equalized gate fees would not be economically viable for the HTL plant. However, as long as the net NPV of the combined HTL-waste producer system is positive, \(p_{share,s}\) will be positive in the Unit-Value Equalized scheme (i.e., the HTL plant will be able to charge its waste producers less than the maximum gate fee).

4.2. Gate fees (Co-location)

The calculation procedures for the break-even and profit-sharing gate fees in the Co-Location case are almost identical to the Co-Processing case (and the maximum gate fees calculations are identical) except that we now include the CAPEX and OPEX costs for biorefining, and the annual revenue from the sale of biofuel is

\[
365p_{GGE} \mu_{GGE} \eta_{fuel} \bar{\eta}_s \bar{q}_s^T
\]

(74)

instead of

\[
365p_{biocrude} \bar{\eta}_s \bar{q}_s^T = 365 \bar{p}_{biocrude,s} \bar{q}_s^T
\]

(75)

As a result, the break-even gate fees are

\[
p_{ls} = \frac{1}{365} \left[ \alpha_{htl,op} (\bar{q}_s^T)^{-\gamma_{htl,op}} + \alpha_{htl,ref,op} (\bar{\eta}_s \bar{q}_s^T)^{-\gamma_{htl,ref,op}} (\gamma_{htl,ref,op} \bar{\eta}_s + (1 - \gamma_{htl,ref,op}) \eta_{crude,l} \rho_{ash,l}) \right] \\
+ \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \left[ \alpha_{htl,cap} (\bar{q}_s^T)^{-\gamma_{htl,cap}} \right] \\
+ \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta (1 + \delta)^{T_{build}}} \right) \left[ \alpha_{htl,ref,cap} (\bar{\eta}_s \bar{q}_s^T)^{-\gamma_{htl,ref,cap}} (\gamma_{htl,ref,cap} \bar{\eta}_s + (1 - \gamma_{htl,ref,cap}) \eta_{crude,l} \rho_{ash,l}) \right]
\]

(76)

Note the presence of additional terms, compared to the Co-Processing case, corresponding to the CAPEX and OPEX costs of biorefining. Those additional terms are much more complicated than the corresponding terms associated with the waste-to-biocrude conversion because the conversion efficiency \(\eta_l\) values for different feedstocks affect the CAPEX and OPEX of the biocrude refining process, which depend on total biocrude throughput.

For the profit-sharing gate fee calculations (NPV Equalized), the calculation of \(p_{share,s}\) is updated, but given that calculation, the specific gate fee for producer \(j\) remains the same as in the Co-Processing case:

\[
p_{share,s} = \frac{1}{2} \left( p_{GGE} \mu_{GGE} \eta_{fuel} \bar{\eta}_s \right. \\
\left. - \frac{\alpha_{htl,op} (\bar{q}_s^T)^{-\gamma_{htl,op}} + \alpha_{htl,ref,op} \bar{\eta}_s (\bar{\eta}_s \bar{q}_s^T)^{-\gamma_{htl,ref,op}}}{\delta} \right. \\
\left. - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{-\gamma_{htl,cap}} + \alpha_{htl,ref,cap} \bar{\eta}_s (\bar{\eta}_s \bar{q}_s^T)^{-\gamma_{htl,ref,cap}}}{\delta} \right. \\
\left. - \frac{365T_{build}}{\delta} \right) \\
\times \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta (1 + \delta)^{T_{build}}} \right)^{-1} \\
\left. - \bar{c}_{transp,s} \right)
\]

(77)

For the Unit-Value Equalized scheme, replace \(\bar{c}_{transp,s}\) with \(\bar{c}_{transp,s} - \bar{p}_{dispose,s}^W\) and replicate the computations. As in the Co-Processing case, it is straightforward to show that \(p_{share,s}\) will be higher in the Unit-Value Equalized scheme than in the NPV Equalized scheme.

4.3. Gate fees and biocrude prices (Standalone biorefining)

The maximum HTL profit gate fee calculations defined for the Co-Processing case are not changed by modelling biocrude refineries. The break-even HTL calculations are also the same as in the Co-Processing case with the substitution of

\[
p_v = \frac{\alpha_{hour} c_{transp,crude} (\mathbf{x}_s, \mathbf{x}_v)}{m_{crude,crude}}
\]

(78)

for \(p_{biocrude}\) in the Standalone Biorefining with Trucks case; for the pipelines case, use \(p_v - p_{pipeline,crude}\). Therefore, we do not need to reiterate the HTL maximum profit and break-even gate fee calculations for Standalone Biorefining. We will present the profit-sharing calculations in this section just for the Standalone Biorefining with Trucks case, which are the same as the Pipelines case with the substitution of \(p_v - p_{pipeline,crude}\) with (78). The break-even biocrude price for biorefineries (i.e., for the biorefineries to have an NPV of 0), which is the maximum price that the biorefineries can afford to pay for biocrude, is

\[
p_v = p_{GGE} \mu_{GGE} \eta_{fuel} - \frac{\alpha_{ref,op} (\bar{q}_s^R)^{1 - \gamma_{ref,op}}}{\delta} \\
- \frac{\alpha_{ref,cap} (\bar{q}_s^R)^{1 - \gamma_{ref,cap}}}{\delta} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta (1 + \delta)^{T_{build}}} \right)^{-1}
\]

(79)

and the minimum biocrude price for each biorefinery-HTL pair (i.e., for the HTL plants to have an NPV of 0), \(p_{sv}\), is

\[
p_{sv} = -\bar{p}_s + \frac{\alpha_{hour} c_{transp,crude} (\mathbf{x}_s, \mathbf{x}_v)}{m_{crude,crude}} + \frac{\alpha_{htl,op} (\bar{q}_s^T)^{-\gamma_{htl,op}}}{\delta} \\
+ \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{-\gamma_{htl,cap}}}{\delta} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \\
\times \left( \frac{1 - (1 + \delta)^{-(T

## Page 15

equivalency, as MTDW does not apply to biocrude refineries. Also, the common per-unit profit \(p_{share,v}\) is now defined for a given biorefinery and will be the same for all HTL plants supplying that biorefinery and all waste producers supplying those HTL plants. We start with the biocrude refinery:

\[
365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{share,v} q_v^R = \left[ 365 p_{GGE} H_{GGE} \eta_{fuel} q_v^R \right. \\
- \left. \sum_{s: u = v(s)} p_{st} q_{st}^T - \alpha_{ref,op} (q_v^R)^{1 - \gamma_{ref,op}} \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \\
- \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (82)
\]

Next, we consider the HTL plants:

\[
365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{share,v(s)} q_{st(s)}^T = \left[ 365 \left( \sum_{j: s(j) = s} p_{j(l)(s)} q_{j(l)(s)}^W \right) \right. \\
+ \left. \sum_v \left[ p_{st} - \frac{\alpha_{hour_{trans,p,crude}} (\mathbf{x}_s, \mathbf{x}_v)}{m_{truck,crude}} \right] q_{st}^T \right] \\
- \alpha_{htl,op} \left( \sum_l q_{ls}^T \right)^{1 - \gamma_{htl,op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \\
- \frac{\alpha_{htl,cap} \left( \sum_l q_{ls}^T \right)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (83)\]

Finally, we examine the waste producers (assuming that all waste produced is disposed):

\[
p_{share,v(s(j))} \eta_{crude,l} p_{ash,l} q_{j(l)(s(j))}^W = - \left( p_{j(l)(s)} + \frac{\alpha_{hour_{trans,l}} (\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} \right) q_{j(l)(s)}^W \\
+ \left( q_{max,j,l(j)}^W - \sum_r q_{j(l)(s)}^W \right) p_{dispose,l(j)}^W \quad (84)
\]

Again, we end up with a linear system in terms of the prices/gate fees for which we are trying to solve. The closed-form solutions are tediously long, and the linear system above is straightforward to solve, so we omit them. The specific gate fees or biocrude prices, in terms of \(p_{share,v}\), are

\[
p_{j(l)(s)} = - p_{share,v(s(j))} \eta_{crude,l} p_{ash,l} - \frac{\alpha_{hour_{trans,l}} (\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} \quad (85)
\]

\[
p_{st} = 2 p_{share,v} + \frac{\tilde{c}_{trans,s}}{\tilde{\eta}_s} + \frac{\alpha_{hour_{trans,p,crude}} (\mathbf{x}_s, \mathbf{x}_v)}{m_{truck,crude}} + \frac{\alpha_{htl,op} (\tilde{q}_s^T)^{-\gamma_{htl,op}}}{365 \tilde{\eta}_s} \\
+ \frac{\alpha_{htl,cap} (\tilde{q}_s^T)^{-\gamma_{htl,cap}}}{\delta} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta(1 + \delta)^{T_{build}}} \right) \quad (86)
\]

We could replace \(\tilde{c}_{trans,s}\) with \(\tilde{c}_{trans,s} - \tilde{p}_{dispose,s}^W\) in all of the previous calculations and then otherwise proceed in the same fashion to calculate the Unit-Value Equalized gate fees. As in the previous cases, \(p_{share,v}\) will be higher in the Unit-Value Equalized scheme than in the NPV-equalized scheme – higher by

\[
\frac{1}{3} \sum_{s: v(s) = v} \frac{\tilde{p}_{dispose,s}^W q_s^T}{q_v^R} \quad (87)
\]

in fact. However, that does not necessarily mean that the gate fee paid by the waste producer will be lower (or more negative, to be precise):

\[
p_{j(l)(s)}^{Cost Reduction} - p_{j(l)(s)}^{NPV} = p_{dispose,l(j)}^{W} \\
- \eta_{crude,l(j)} p_{ash,l(j)} \left( p_{v(s)}^{Cost Reduction} - p_{v(s)}^{NPV} \right) \\
= p_{dispose,l(j)}^{W} \sum_{s: v(s) = v} \frac{\tilde{p}_{dispose,s}^W q_s^T}{q_v^R} \quad (88)
\]

The threshold for a gate fee reduction is more complex than in the Co-Processing or Co-Location cases, but it is still the case that a feedstock with a sufficiently low disposal cost will actually see a reduction in its gate fee when switching from the Unit-Value Equalized to the NPV Equalized gate fees.

5. Sensitivities

The economic characteristics of WtE supply chains depend strongly on the CAPEX and OPEX costs for the HTL and biocrude refining processes – they appear in almost all of the calculations shown here, including most of the gate fee calculations. Those CAPEX and OPEX costs are defined in the form

\[
aq^{1-\gamma} \quad (89)
\]

where \(q\) is some measure of throughput. The \(\alpha\) parameter is just a positive linear coefficient without a direct physical meaning. However, the \(\gamma \in [0, 1]\) parameter indicates the significance of economies of scale. If \(\gamma\) is small, it means that there is not much benefit to increased scale on a per-unit-throughput basis. If \(\gamma = 0\), the cost scales linearly with throughput: cost is just \(aq\); this is unlikely to be true in most cases. A large \(\gamma\) value, on the other hand, means that there are significant benefits with increasing scale, and if \(\gamma = 1\), then cost is just \(a\), and thus invariant with scale. The \(\gamma = 1\) case is even less likely than the \(\gamma = 0\) case, but consideration of these edge cases is helpful for illustrating the meaning and significance of \(\gamma\).

For the plots presented previously in this paper, we used \(\alpha\) and \(\gamma\) values extracted from regressions on data. This means, however, that our cost curves are only approximations. It is therefore worth considering, for two reasons, how sensitive our results are to variations in those cost curve parameters. Firstly, from a modelling perspective, that sensitivity indicates how robust our results are and therefore how confident we can be in them. If small variations in the cost curve parameters create large changes in, say, break-even biocrude prices for HTL plants, that could make the use of those calculated break-even biocrude prices problematic. Secondly, from an engineering perspective, that sensitivity indicates the potential value of reducing these costs. For example, if NPV is highly sensitive to the \(\gamma\) parameters (indicating the impact of economies of scale), then it may be worthwhile to invest in technologies that improve the scalability of HTL processes. Our focus here is on demonstrating model robustness by illustrating the sensitivity, or lack thereof, of our results to potential parameter misspecification. Studying the effects of real changes in the cost curves will be addressed in our follow-on paper, where we plan to solve the model under specific scenarios.

The plots in Section 3 essentially consider sensitivities with respect to BEP, throughput, and travel time; BEP incorporates both biocrude price and feedstock-to-biocrude conversion efficiencies. Here, we examine sensitivities with respect to the cost curves. The \(\alpha\) parameters are simply linear coefficients, so they are not particularly interesting for a sensitivity study that does not involve solving the optimization. On the other hand, the \(\gamma\) parameters nonlinearly affect the NPV calculations, so we present NPV results for \(\gamma\) values \(\pm 20\%\) of the baseline value (i.e., \(\gamma \rightarrow 0.8\gamma\)

## Page 16

Fig. 12. HTL NPV Contour Plots (Co-Processing and Standalone Biorefining, $B$ – Varied $\gamma$ Parameters.

Fig. 13. Biorefinery NPV Contour Plots ($B$ – Varied $\gamma$ Parameters.

Fig. 14. HTL NPV Contour Plots (Co-Location, $B$ – Varied $\gamma$ Parameters.

$\gamma$. This means that we do not need to be overly concerned with the precision of our $\gamma$ estimates here, as the results are robust even to errors of 20% in $\gamma$.

Biorefining, however, is much more sensitive to the $\gamma$ values in its CAPEX and OPEX curves. This is clear in Figs. 13 and 14 (for additional plots, see Fig. A.31). In the Co-Location case, the NPV is strongly affected by the biorefining CAPEX and OPEX, so the sensitivity effects on those curves dominate the results in Fig. 14; additional plots are presented in Appendix A for reference.

Another key assumption, for planning purposes, is the value of the discount rate $\delta$. The discount rate is a reflection of the preferences, beliefs, and priorities of project planners and investors, which can impact key economic indicators like NPV. Changes in $\delta$ will have quantitative impacts, but will they produce qualitative changes?

## Page 17

When we look at NPV, we can see in Figs. 15-17 (see additional plots in Figs. A.32, A.33, and A.34) that all three cases are sensitive to changes in the discount rate. While the break-even point (NPV = 0) does not change much, and the qualitative changes in NPV are similar as plant scale and gate fees vary, the magnitude of the NPV decreases significantly as \(\delta\) increases from 0.02 to 0.1. Note that ROI is not affected though, as \(\delta\) is not part of the ROI calculation.

6. Discussion

The modelling approach presented here offers several key innovations and advantages over conventional Techno-Economic Analysis (TEA) models. These innovations and advantages include

- the ability to simultaneously assess and visualize techno-economic performance over a broad range of parameter conditions

## Page 18

- the use of integrated, geographically explicit bioresource distribution, composition, and routing- the calculation of dynamic, producer-specific gate fees that vary based on waste type, overall supply and demand, and techno-economic factors- support for customized gate fee calculations to assess the impact of different options for distributing biofuel-derived profit (i.e., business models) across the supply chain

The key to the model approach and analyses performed here lies in treating waste as a potential commodity. As a commodity, feedstock prices may vary based on supply, demand, and techno-economic factors (e.g., transportation and transaction costs). This creates an interplay between HTL scale and the value of the waste commodity. As an HTL plant increases in scale, it can afford to charge less (or pay more) for waste. However, the waste producers supplying the HTL plant may be transporting waste from farther away, which means that they will need to be charged less (or to be paid more) in order to have an economic incentive to deliver their waste to the HTL plant. Those gate fees, and the value of the waste commodity, will depend on the size, type, and geographic distribution of the waste producers; large waste producers in close proximity will motivate larger, more profitable HTL plants than small, dispersed waste producers. Commodity prices, moreover, are connected to each other, and we can see how the value of the waste (represented by the gate fee) changes as the price of biofuel changes. The same considerations apply, with appropriate adjustments, when biorefineries are added to the mix.

These relationships open up the possibility of modelling dynamic and/or producer-specific gate fees. We demonstrated several potential versions of producer-specific gate fees (and HTL-specific biocrude prices in the Standalone Biorefining cases), but others could be devised (e.g., equivalent NPV on a biocrude-equivalent basis in the Co-Processing case). This provides more flexibility and nuance in comparison to other TEA approaches. For example, the Co-Processing HTL break-even gate fee calculated here would pay more for waste types that produce more biocrude on a per-MTDW basis. Alternatively, the HTL plant can charge producer-specific fees to maximize supply and profit per waste stream compared to generalized feedstock-specific prices. This reinforces the economies of scale because each additional producer means additional throughput for the HTL plant. Again, analogous reasoning applies to dedicated biorefineries.

In this analysis, we did not explicitly consider incentives like credits, tax breaks, rebates, or tariffs. A price support would simply change the effective price of biocrude or renewable diesel, while tariffs on waste disposal would change the disposal cost, and subsidies for transporting waste or biocrude would effectively reduce the travel cost. In all three instances, no fundamental changes in the model formulation are required to evaluate different scenarios. Regulations or incentives that affect gate fees or biocrude prices, however, may require modifying the model formulation because those prices are calculated (according to various schemata) endogenously by the model. Their effect on the economics of the WtE supply chain would depend on who receives the subsidy. However, the plots suggest that, at the scales under consideration, HTL is economically viable as a waste treatment technology without any subsidies; in principle, it could even create a positive NPV for the entire waste production and processing supply chain, but that would depend on the particularities of a given HTL plant and its associated waste producers.

That is, in fact, a prominent takeaway of this analysis. At the scales considered, and under the assumptions described here, HTL has the potential to be very profitable. There may be social or technological challenges with building these kinds of facilities, but if NPV is the metric of interest, the main challenge is not expected to be economic in nature.

The analysis presented here also points to several avenues of useful future work. Firstly, solving the siting model to determine optimal HTL and biorefinery locations at the national scale will be the subject of an immediate follow-up paper. Secondly, the model has no dynamics or uncertainty. As an additional step towards real-world application, we could adjust the model to include statistical variability or make it fully dynamic to account for temporal variations in the waste stream quantity and composition, market prices, and technology performance.

Thirdly, the model is generalizable beyond using HTL to generate biocrude from waste. An additional avenue of research would be to apply the model to other WtE technology pathways and energy endpoints. Evaluating different WtE technologies in the same siting scenario would facilitate the assessment of direct competition between those technologies and provide insight into their relative merits. Comparative studies (involving direct competition or not) would help us to understand which technologies are better (by certain criteria) under which circumstances over time. Finally, the model is also geographically generalizable. With appropriate data from other regions, analogous plots and analyses could be produced for those regions, and it might be instructive to compare them with the results here. For example, we could consider the differences between global variants of a single technology to evaluate specific engineering choices.

7. Conclusions

This paper develops an optimized siting model to assess the economic feasibility of commercial or emerging waste-to-energy technology pathways (i.e, conversion and upgrading) at any scale. As a demonstration, we apply the model to evaluate four different HTL and biorefinery deployment options using scaled CAPEX and OPEX cost equations developed from literature data. With that model formulation in place, we explore the tradeoffs between, and sensitivities of, specific model quantities without actually having to solve a concrete instance of the siting model. This approach allows us to isolate and evaluate the relationships and relative importance of key input data and assumptions. Furthermore, by treating waste as a commodity and allowing for the possibility of producer-specific gate fees, we are able to develop several types of gate fee calculations that distribute biofuel-derived profit in different ways across the supply chain (i.e., between waste producers and processors).

This model, which provides significant advantages and new capabilities compared to existing TEA and siting models, could be used to support policymakers and industry in two primary ways. Firstly, the model could be used interactively to perform general parameter analyses of the type presented here, without actually solving the siting model for a particular scenario, to quantitatively understand the potential economies of scale, sensitivities, and tradeoffs associated with a given technology pathway or variant. Secondly, the siting model could be fully solved for a well-defined scenario to provide a concrete siting proposal, with a quantitative technological and economic assessment of that proposal regarding WtE facility location, scale, and profitability as the basis for planning and stakeholder interaction. We plan to do this on a national scale for HTL in a follow-on paper.

CRediT authorship contribution statement

Craig Bakker: Writing – review & editing, Writing – original draft, Software, Methodology, Investigation, Formal analysis, Conceptualization. Timothy E. Seiple: Writing – review & editing, Supervision, Resources, Investigation, Funding acquisition, Data curation, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This work was supported by the U.S. Department of Energy's Office of Energy Efficiency and Renewable Energy (EERE) Bioenergy Technologies Office (BETO), under contract DE-AC06-76RL01830.

## Page 19

Appendix A. Additional plots

The range of BEPs shown in appendix figures corresponds approximately to the range of BEPs specified for the different feedstocks in Table 2.

![Fig. A.18. HTL CAPEX and OPEX Regressions.](image)

![Fig. A.19. Biorefinery CAPEX and OPEX Regressions.](image)

## Page 20

Fig. A.20. Maximum Waste Travel Time (Hours).

## Page 21

Fig. A.21. HTL NPV ($B).

## Page 22

Fig. A.22. HTL ROI.

## Page 23

Fig. A.23. Maximum Biocrude Round-Trip Travel Time by Truck (Hours).

## Page 24

Fig. A.24. HTL NPV (\$B), Co-Location.

## Page 25

Fig. A.25. HTL ROI, Co-Location.

## Page 26

Conversion Efficiency = 85.0 Gallons Biocrude/MTDW

Conversion Efficiency = 100.0 Gallons Biocrude/MTDW

Conversion Efficiency = 115.0 Gallons Biocrude/MTDW

Fig. A.26. HTL Break-Even Renewable Diesel Price (\$/GGE), Co-Location.

## Page 27

Fig. A.27. HTL Break-Even Gate Fee (\$/MTDW), Co-Location.

## Page 28

Fig. A.28. HTL Break-Even Scale (MTDW/Day), Co-Location.

## Page 29

Fig. A.29. BioRefinery NPV ($B).

## Page 30

Fig. A.30. BioRefinery ROI.

## Page 31

Fig. A.31. HTL NPV Contour Plots (Co-Location, $B$) – Varied $\gamma$ Parameters.

## Page 32

Fig. A.32. HTL NPV Contour Plots (Co-Processing and Standalone Biorefining) – Varied Discount Rate δ.

## Page 33

Fig. A.33. HTL NPV Contour Plots (Co-Location) – Varied Discount Rate δ.

## Page 34

Fig. A.34. Bioferinery NPV Contour Plots (Co-Processing and Standalone Biorefining) – Varied Discount Rate δ.

## Page 35

Appendix B. Full optimization formulationsThe Co-Processing full optimization problem is

\[\max_{q_{j(l|s)}^{W}, q_{ls}^{T}} \sum_{j} \left( -365 \left[ \sum_{s} \frac{\alpha_{hour} c_{transp,l} (\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} q_{j(l|s)}^{W} \right. \right. \]

\[+ \left. \left( q_{max,j,l(j)}^W - \sum_{s} q_{j(l|s)}^{W} \right) p_{dispose,l(j)}^W \right) \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \right)\]

\[+ \sum_{s} \left[ 365 \sum_{l} p_{biocrude} n_{crude,l} \rho_l q_{ls}^{T} - \alpha_{htl,op} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,op}} \right]\]

\[\times \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)\]

\[- \frac{\alpha_{htl,cap} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,cap}}}{T_{build}} \right) \tag{B.1}\]

\[q_{max}^T \geq \sum_{l} q_{ls}^T \tag{B.2}\]

\[0 \leq q_{ls}^T \tag{B.3}\]

\[q_{dispose,j(l|j)}^W \geq \sum_{s} q_{j(l|s)}^W \tag{B.4}\]

\[0 \leq q_{j(l|s)}^W \tag{B.5}\]

\[\sum_{j} q_{jls}^W = q_{ls}^T \tag{B.6}\]

The Co-Location full optimization problem is

\[\max_{q_{j(l|s)}^{W}, q_{ls}^{T}} \sum_{j} \left( -365 \left[ \sum_{s} \frac{\alpha_{hour} c_{transp,l} (\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} q_{j(l|s)}^{W} \right. \right. \]

\[+ \left. \left( q_{max,j,l(j)}^W - \sum_{s} q_{j(l|s)}^{W} \right) p_{dispose,l(j)}^W \right) \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \right)\]

\[+ \sum_{s} \left[ 365 \sum_{l} p_{biocrude} n_{crude,l} \rho_l q_{ls}^{T} - \alpha_{htl,op} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,op}} \right]\]

\[- \frac{\alpha_{htl,cap} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,cap}}}{T_{build}} \right) \tag{B.7}\]

\[q_{max}^T \geq \sum_{l} q_{ls}^T \tag{B.8}\]

\[0 \leq q_{ls}^T \tag{B.9}\]

\[q_{dispose,j(l|j)}^W \geq \sum_{s} q_{j(l|s)}^W \tag{B.10}\]

\[0 \leq q_{j(l|s)}^W \tag{B.11}\]

\[\sum_{j} q_{jls}^W = q_{ls}^T \tag{B.12}\]

The Standalone Biorefining with Trucks full optimization problem is

\[\max_{q_{j(l|s)}^{W}, q_{ls}^{T}, q_{ls}^{T}} \sum_{j} \left( -365 \left[ \sum_{s} \frac{\alpha_{hour} c_{transp,l} (\mathbf{x}_j, \mathbf{x}_s)}{m_{truck,l}} q_{j(l|s)}^{W} \right. \right. \]

\[+ \left. \left( q_{max,j,l(j)}^W - \sum_{s} q_{j(l|s)}^{W} \right) p_{dispose,l(j)}^W \right) \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \right)\]

\[+ \sum_{s} \left[ 365 \sum_{l} p_{biocrude} n_{crude,l} \rho_l q_{ls}^{T} - \alpha_{htl,op} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,op}} \right]\]

\[- \frac{\alpha_{htl,cap} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,cap}}}{T_{build}} \right) \tag{B.13}\]

\[q_{max}^T \geq q_{ls}^T \tag{B.14}\]

\[0 \leq q_{ls}^T \tag{B.15}\]

\[\sum_{l} q_{ls}^{T} = \sum_{l} n_{crude,l} \rho_l q_{ls}^{T} \tag{B.16}\]

\[q_{max}^T \geq \sum_{l} q_{ls}^T \tag{B.17}\]

\[0 \leq q_{ls}^T \tag{B.18}\]

\[q_{dispose,j(l|j)}^W \geq \sum_{s} q_{j(l|s)}^W \tag{B.19}\]

\[0 \leq q_{j(l|s)}^W \tag{B.20}\]

\[\sum_{j} q_{jls}^W = q_{ls}^T \tag{B.21}\]

\[\sum_{s} q_{ls}^{T} = q_{ls}^R \tag{B.22}\]

Appendix C. Gate fee derivationsFor the Co-Processing case, the break-even gate fee calculations are as follows:

\[f_T (q_{ls}^T) = \left[ 365 \sum_{l} p_{biocrude} n_{crude,l} \rho_l q_{ls}^{T} - \alpha_{htl,op} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,op}} \right]\]

\[\times \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)\]

\[- \frac{\alpha_{htl,cap} \left( \sum_{l} q_{ls}^{T} \right)^{1 - \gamma_{htl,cap}}}{T_{build}} \right) \tag{C.1}\]

\[0 = f_T (q_{ls}^T) + 365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \sum_{l} p_{ls} q_{ls}^{T} \tag{C.2}\]

\[p_s = \frac{\partial f_T}{\partial q_{ls}^T} + 365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{ls} \tag{C.3}\]

## Page 36

\[\Rightarrow p_{ls} = \frac{1}{365} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} \left( p_s - \frac{\partial f_T}{\partial q_{ls}^T} \right) \quad (C.4)\]

\[p_s = \frac{\sum_{l} \frac{\partial f_T}{\partial q_{ls}^T} q_{ls}^T - f_T (q_{ls}^T)}{\sum_{l} q_{ls}^T} \quad (C.5)\]

In terms of the average quantities defined previously, this becomes:

\[f_T (q_{ls}^T) = \left[ 365 \bar{p}_{bicrude,s} \bar{q}_s^T - \alpha_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}} \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (C.6)\]

\[\sum_{l} \frac{\partial f_T}{\partial q_{ls}^T} q_{ls}^T - f_T (q_{ls}^T) = \alpha_{htl,op} \gamma_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) + \frac{\alpha_{htl,cap} \gamma_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (C.7)\]

\[\Rightarrow p_s = \alpha_{htl,op} \gamma_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) + \frac{\alpha_{htl,cap} \gamma_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (C.8)\]

\[\Rightarrow p_{ls} = \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{365} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} + \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{365T_{build}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} - \frac{\alpha_{htl,cap} \gamma_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} - \frac{\alpha_{htl,cap} \gamma_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} \quad (C.9)\]

The equal-profit gate fee conditions can be distilled into a linear system of equations and solved as follows:

\[\left\{ \begin{array}{l} f_T (q_{ls}^T) \\ f_W (q_{j(l)s}^W) \end{array} \right\} = \left[ 365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \sum_{l} q_{ls}^T - 365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) q_{j(l)s}^W \right] \times \left\{ \begin{array}{l} p_{share,s} \\ p_{j(l)s} \end{array} \right\} \quad (C.10)\]

We can solve this system of linear equations to obtain \( p_{share,s} \) and \( p_{j(l)s} \). However, we can also simplify this problem and derive a closed-form solution. If a waste producer sends any of its waste to an HTL plant, then barring degeneracy, it sends all of its waste to that plant (see Section 3.1). Therefore,

\[\hat{p}_s \equiv \frac{\sum_{l} p_{j(l)s} q_{j(l)s}^W}{\bar{q}_s^T} \quad (C.11)\]

\[f_T (q_{ls}^T) = \left[ 365 \bar{p}_{bicrude,s} \bar{q}_s^T - \alpha_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}} \right] \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{T_{build}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (C.12)\]

\[\sum_{j} f_W (q_{j(l)s}^W) = \bar{c}_{trans,p,s} \hat{p}_s \quad (C.13)\]

\[\bar{c}_{trans,p,s} \equiv \frac{\sum_{l} \frac{\partial f_T}{\partial q_{ls}^T} q_{ls}^T - f_T (q_{ls}^T)}{\sum_{l} q_{ls}^T} = p_{share,s} - \hat{p}_s \quad (C.14)\]

\[\frac{f_T (q_{ls}^T)}{365 \bar{q}_s^T} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} = p_{share,s} - \hat{p}_s \quad (C.15)\]

\[\sum_{j} f_W (q_{j(l)s}^W) = p_{share,s} + \hat{p}_s \quad (C.16)\]

When we solve the last two equations for \( p_{share,s} \) and \( \hat{p}_s \), we get

\[p_{share,s} = \frac{1}{2} \left( \bar{p}_{bicrude,s} - \frac{\alpha_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}}}{365} - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{365T_{build}} \right) - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{365T_{build}} \times \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} - \bar{c}_{trans,p,s} \quad (C.17)\]

\[\hat{p}_s = -\frac{1}{2} \left( \bar{p}_{bicrude,s} - \frac{\alpha_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}}}{365} - \frac{\alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}}}{365T_{build}} \right) \times \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta(1 + \delta)^{T_{build}}} \right)^{-1} + \bar{c}_{trans,p,s} \quad (C.18)\]

If needed, we can then calculate the specific gate fee for producer \( j \):

\[p_{j(l)s} = \frac{f_W (q_{j(l)s}^W)}{q_{

## Page 37

\[\Rightarrow p_{ls} = \frac{1}{365} \left[ \alpha_{htl,op} (\bar{q}_s^T)^{-\gamma_{htl,op}} + \alpha_{htl,ref,op} (\bar{n}_s \bar{q}_s^T)^{-\gamma_{htl,ref,op}} \times (\gamma_{htl,ref,op} \bar{n}_s + (1 - \gamma_{htl,ref,op}) \eta_{crude,l} \rho_{ash,l}) \right] + \frac{\left(1 - (1 + \delta)^{-T_{build}}\right)}{\delta} \left[ \alpha_{htl,cap} (\bar{q}_s^T)^{-\gamma_{htl,cap}} \times \frac{\left(1 - (1 + \delta)^{-(T - T_{build})}\right)}{\delta(1 + \delta)^{T_{build}}} \right] + \alpha_{htl,ref,cap} (\bar{n}_s \bar{q}_s^T)^{-\gamma_{htl,ref,cap}} \times (\gamma_{htl,ref,cap} \bar{n}_s + (1 - \gamma_{htl,ref,cap}) \eta_{crude,l} \rho_{ash,l}) \right] - \rho_{GGE} \mu_{GGE} \eta_{fuel} \eta_{crude,l} \rho_l \quad (C.22)\]

For profit- sharing in the Standalone Biorefineries cases, the profit-sharing is defined on the basis of biocrude equivalency, as MTDW does not apply to biocrude refineries. We start with the biocrude refinery:

\[365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{share,v} q_v^R = \left[ 365 \rho_{GGE} \mu_{GGE} \eta_{fuel} q_v^R \right. - \sum_{s:v:u:s=v} p_{sv} q_{sv}^T - \alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) - \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}}}{\delta} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \right] \quad (C.23)\]

\[\Rightarrow p_{share,v} = \rho_{GGE} \mu_{GGE} \eta_{fuel} - \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,op}}}{\delta} - \bar{\rho}_v - \alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \quad (C.24)\]

\[\Rightarrow \bar{\rho}_v = \frac{\sum_{s:v:u:s=v} p_{sv} q_{sv}^T}{\bar{q}_v^R} \quad (C.25)\]

Next, we consider the HTL plants and sum over them:

\[365 \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) p_{share,v}(s) q_{s(s)}^T = \left[ 365 \times \left( \sum_{j:s(j)=s} p_{j(j)}(s) q_{j(j)}^W + \sum_v \left[ p_{sv} - \frac{\alpha_{hour} c_{transp,crude} (x_s, x_v)}{m_{truck,crude}} \right] q_{sv}^T \right) \right. \left. - \alpha_{htl,op} \left( \sum_l q_{ls}^T \right)^{1 - \gamma_{htl,op}} \left( \frac{1 - (1 + \delta)^{-(T - T_{build})}}{\delta(1 + \delta)^{T_{build}}} \right) \right] - \frac{\alpha_{htl,cap} \left( \sum_l q_{ls}^T \right)^{1 - \gamma_{htl,cap}}}{\delta} \left( \frac{1 - (1 + \delta)^{-T_{build}}}{\delta} \right) \right] \quad (C.26)\]

\[p_{share,v} = \bar{\rho}_v + \bar{\rho}_v - \bar{c}_{transp,v} - \frac{1}{365 q_v^R} \sum_{s:v:s=v} \left[ \alpha_{htl,op} (\bar{q}_s^T)^{1 - \gamma_{htl,op}} \right. \left. - \frac{\alpha_{htl,cap} \left( \sum_l q_{ls}^T \right)^{1 - \gamma_{htl,cap}}}{\delta} \right] \quad (C.27)\]

\[\bar{\rho}_v \equiv \frac{\sum_{s:v:u:s=v} \bar{\rho}_s \bar{q}_s^T}{\sum_{s:v:u:s=v} \bar{\rho}_s \bar{q}_s^T} \quad (C.28)\]

\[q_v^R = \sum_{s:v:s=v} \bar{\rho}_s \bar{q}_s^T \quad (C.29)\]

Finally, we examine the waste producers and sum over them (assuming that all waste produced is disposed of):

\[p_{share,v}(s(j)) \eta_{crude,l} \rho_{ash,l} q_{j(j)(s)} = - \left( p_{j(j)(s)} + \frac{\alpha_{hour} c_{transp,l} (x_j, x_v)}{m_{truck,l}} \right) q_{j(j)(s)}^W + \left( q_{max,j(l)} - \sum_r q_{j(j)(s)}^W \right) p_{dispose,l(j)}^W \quad (C.31)\]

\[p_{share,v} = \frac{\sum_{s:v:s=v} \bar{c}_{transp,s} \bar{q}_s^T}{q_v^R} - \bar{\rho}_v \quad (C.32)\]

We end up with the following linear system

\[\begin{bmatrix} 1 & 1 & 0 \\ 1 & -1 & -1 \\ 1 & 0 & 1 \end{bmatrix} \begin{Bmatrix} p_{share,v} \\ \bar{\rho}_v \\ \bar{\rho}_v \end{Bmatrix} + \begin{bmatrix} p_{share,v} \\ \bar{\rho}_v \\ \bar{\rho}_v \end{bmatrix} \begin{bmatrix} \alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}} & \alpha_{ref,cap} (\bar{q}_v^R)^{1 - \gamma_{ref,cap}} - \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \end{bmatrix} \begin{Bmatrix} \alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}} & \alpha_{ref,cap} (\bar{q}_v^R)^{1 - \gamma_{ref,cap}} - \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \end{Bmatrix} \begin{Bmatrix} \alpha_{htl,cap} (\bar{q}_s^T)^{1 - \gamma_{htl,cap}} & \alpha_{ref,cap} (\bar{q}_v^R)^{1 - \gamma_{ref,cap}} - \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \frac{\alpha_{ref,cap} (q_v^R)^{1 - \gamma_{ref,cap}} (\frac{1 - (1 + \delta)^{-T_{build}}}{\delta})}{\delta} \end{Bmatrix} \begin{Bmatrix} \alpha_{htl,cap}

## Page 38

[17] Snowden-Swan LJ, Li S, Jiang Y, Thorson MR, Schmidt AJ, Seiple TE, Billing JM, Santosa DM, Hart TR, Fox SP, et al. Wet waste hydrothermal liquefaction and biocrude upgrading to hydrocarbon fuels: 2021 state of technology, Technical Report, Richland, WA (United States): Pacific Northwest National Lab(PNNL); 2022. [18] Snowden-Swan LJ, Zhu Y, Bearden MD, Seiple TE, Jones SB, Schmidt AJ, Billing JM, Hallen RT, Hart TR, Liu J, et al. Conceptual biorefinery design and research targeted for 2022: hydrothermal liquefaction processing of wet waste to fuels, Technical Report, Richland, WA (United States): Pacific Northwest National Lab(PNNL); 2017. https://www.osti.gov/biblio/1415710. [19] de Jong S, Hoefnagels R, Wetterlund E, Pettersson K, Faaij A, Junginger M. Cost optimization of biofuel production – the impact of scale, integration, transport and supply chain configurations. Appl Energy 2017;195:1055–70. https://doi.org/10.1016/j.apenergy.2017.03.109. https://www.sciencedirect.com/science/article/pii/S0306261917303513. [10] Sun O, Fan N. A review on optimization METHODS for biomass supply chain: MODELS and algorithms, sustainable issues, and challenges and opportunities. Process Integr Optim Sustain 2020;4:203–26. [11] Analysis WBJIR. Directory of waste processing & disposal sites; 2020. http://www.wastebusinessjournal.com/diartlas.htm. [12] Meyer DE. Costs associated with development and implementation of comprehensive nutrient management plans (cnmp), Technical Report, Natural Resources Conservation Service; 2003. [13] Peccia J, Westerhoff P. We should expect more out of our sewage sludge. Environ Sci Technol 2015;49:8271–6. https://doi.org/10.1021/acs.est.5b01931, pMID: 26107263. [14] Marufuzzaman M, Eksjoğlu SD, Hernandez R. Truck versus pipeline transportation cost analysis of wastewater sludge. Transp Res Part A Policy Pract 2015;74:14–30. https://doi.org/10.1016/j.tra.2015.02.001. https://www.sciencedirect.com/science/article/pii/S096585641500018X. [15] Health SCDO, Control E. How landfills work; 2019. https://scdhec.gov/environment/land-and-waste-landfills/how-landfills-work. [16] Trucks NWR. Rotopac; 2022. https://refusetrucks.scrantonmfg.com/pdf-docs/flyers/NWT.RotoPAC.M.pdf. [17] Administration USEL. Petroleum & other liquids; 2023. https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=pet&s=r1200__3&f=a. [18] Andreoli CV, Von Sperling M, Fernandes F. Sludge treatment and disposal. IWA Publishing; 2007. [19] Ruiz C, Conejo AJ, Fuller JD, Gabriel SA, Hobbs BF. A tutorial review of complementarity MODELS for decision-making in energy markets. EURO J Decis Process 2014;2:91–120.

