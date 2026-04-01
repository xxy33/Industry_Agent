## Page 1

Journal Pre-proofs

Is it worth generating energy with garbage? defining a carbon tax to encourage waste-to-energy cycles

Gustavo José Gonçalves Mollica, José Antonio Perrella Balestieri

PII: S1359-4311(19)35982-4
DOI: https://doi.org/10.1016/j.applthermaleng.2020.115195
Reference: ATE 115195

To appear in: Applied Thermal Engineering

Received Date: 28 August 2019
Revised Date: 8 February 2020
Accepted Date: 10 March 2020

Please cite this article as: G. José Gonçalves Mollica, J. Antonio Perrella Balestieri, Is it worth generating energy with garbage? defining a carbon tax to encourage waste-to-energy cycles, Applied Thermal Engineering (2020), doi: https://doi.org/10.1016/j.applthermaleng.2020.115195

This is a PDF file of an article that has undergone enhancements after acceptance, such as the addition of a cover page and metadata, and formatting for readability, but it is not yet the definitive version of record. This version will undergo additional copyediting, typesetting and review before it is published in its final form, but we are providing this version to give early visibility of the article. Please note that, during the production process, errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

© 2020 Published by Elsevier Ltd.

## Page 2

# IS IT WORTH GENERATING ENERGY WITH GARBAGE? DEFINING A CARBON TAX TO ENCOURAGE WASTE-TO-ENERGY CYCLES

Gustavo José Gonçalves Mollica\textsuperscript{1, a}

José Antonio Perrella Balestieri\textsuperscript{1,b, *}

\textsuperscript{1} Universidade Estadual Paulista (UNESP), Faculdade de Engenharia de Guaratinguetá, Avenida Ariberto Pereira da Cunha, 333, Guaratinguetá, SP, Brazil,

\textsuperscript{a} gustavo.mollica@unesp.br;

\textsuperscript{b} jose.perrella@unesp.br

*Corresponding author: Phone: +55 12-3123-2160

## ABSTRACT

The rising of municipal solid waste generation is a serious current problem, whose incorrect disposal leads to major impacts to human health and the environment. Waste-to-Energy systems have been some of the adopted solutions but they carry the burden of the emission of pollutant gases. To control such emissions, international agreements have introduced the concept of the carbon tax, i.e. a levy on carbon dioxide emissions imposed on energy systems. Considering the specificity of municipal solid wastes for their inclusion in the energy mix of the countries, this study aims to apply a carbon tax model in Waste-to-Energy plants to encourage the utilization of this particular waste. The proposed carbon tax utilizes the concept of exergy destruction from the second law of thermodynamics and is based on the cycle’s efficiency and the type of fuel to be burned. Hybrid-cycles associating gas turbines burning natural gas and an incinerator burning municipal solid wastes were compared to the conventional incineration steam cycle. One finding of this study is that the incineration cycle is less penalized in terms of \(CO_2\) emissions compared to the rates applied to hybrid-cycles in the same exergetic base, considering its attribution to the environmental liability destruction represented by the municipal solid waste. The sensitivity revealed that the municipal solid waste price significantly affects the incineration cycle and hybrid-cycles with the lowest gas turbine capacities and natural gas price variations influence large capacity hybrid-cycles.

**KEYWORDS:** Municipal solid waste; waste-to-energy systems; hybrid-cycles; incineration; carbon tax; exergetic penalty.

## Page 3

Nomenclature

B – exergy (kJ/s)
B* – exergy flow cost (kJ/s)
C<sub>CO<sub>2</sub></sub> – charge imposed on CO<sub>2</sub> emissions (USD/h)
C<sub>irr</sub>(x) – cost of destroyed exergy (USD/s).
c<sub>irr</sub> – unit cost of irreversibility produced by a component (USD/kJ)
C<sub>w</sub>(x) – cost of waste exergy (USD/s)
c<sub>w</sub> – unit cost of the irreversibility produced by a system component (USD/kJ)
f<sub>c</sub> – plant utilization factor (s/h)
G<sub>CO<sub>2</sub></sub> – mass flow of CO<sub>2</sub> emitted by the plant (kg/h)
I<sub>CO<sub>2</sub></sub> – CO<sub>2</sub> emission intensity (dimensionless)
I<sub>CO<sub>2</sub></sub> – CO<sub>2</sub> emission intensity of the plant (kg/kWh)
I<sub>CO<sub>2,0</sub></sub> – CO<sub>2</sub> emission intensity reference value (kg/kWh)
k* – unit exergy cost (dimensionless)
PE – inefficiency penalty (USD/h)
Δc<sub>el</sub> – increase in the price of electricity due to CET imposition (USD/kWh)

Abbreviations

CET – carbon exergy tax
LHV – lower heating value

Subscript

F, NG – fuel, natural gas
F, MSW – fuel, municipal solid waste
in – input
irr – irreversibility
Out – output
p – products
w – waste

## Page 4

1. Introduction

On December 11th, 1997, the Kyoto Protocol was signed, aiming mainly at reducing greenhouse gas (GHG) emissions by 5% in comparison to data from 1990. Twelve years have passed since its validation, and it is now in its second commitment period [1]. Such agreement was accountable for introducing two of the main GHG reduction mechanisms, i.e. the International Emissions Trading and the Clean Development Mechanism. In the International Emissions Trading, countries committed to achieving GHG emissions reduction were able to negotiate target surplus with each other. The Clean Development Mechanism allowed developed countries to implement projects aimed at reducing emissions in developing countries in exchange for certified emission reductions [1].

By anticipating the end of the Kyoto protocol in 2020, the United Nations Framework Convention on Climate Change (UNFCCC) Paris Agreement was signed on December 12th, 2015, aiming to mitigate the effects of climate change, and focused on maintaining the average global temperature increase below 2°C by the end of this century in comparison to pre-industrial ranges. In this context, the investment in innovative technologies and renewable fuels, e.g. biomass, increases. It is also important to discuss how to optimally deal with environmental problems, especially those concerning gaseous pollutants.

In the last decades, municipal solid waste (MSW) production has increased considerably, and it tends to increase even further in the upcoming years, which leads to the forecasting of the overall global urban MSW potential for Waste-to-Energy (WtE) that is estimated to increase from 1.9 EJ in 2013 to 11 EJ in 2050 [2]. Although WtE plants are less efficient than natural gas (NG) power plants, their implementation may add a significant amount of renewable energy in the energy mix of the countries

## Page 5

(e.g., 2.5 GW in the Brazilian energy mix [3]), although some anthropogenic CO₂ emissions may be present (20%, according to [4]).

Currently, there are multiple WtE technologies, such as incineration, anaerobic digestion, gasification, and pyrolysis. However, the predominant technology still consists on large-scale incineration on a moving grate and superheated steam generation that feeds a steam turbine operating in an incineration cycle [5]. Unlike other thermal plants, WtE plants achieve relatively low electricity conversion efficiency, i.e. ranging from 9% for old ones to 25% for new WtE plants [6]. Another factor that impairs the efficiency of these thermal power plants is that the temperature of flue gases in the stack must not be lower than ±200°C to reduce the risk of condensation of flue gas’ aggressive compounds.

The landfill gas is considered one of the major sources of anthropogenic methane emissions [7] and, as a consequence, an incineration facility is environmentally better than landfilling, although not financially advantageous in the same comparison [4]. The appropriateness of landfilling and incineration was previously and comparatively discussed in the literature [8–10] and is not the objective of this work.

Incineration is one of the found alternatives to the final disposition of non-recyclable materials, and countries like Japan landfill 3%, recycle 17% and incinerate 74% of produced MSW [11]. Incineration is one of the most traditional technologies for MSW processing to generate steam and, consequently, electricity, and can be used to efficiently reduce waste volume (80-90%) and mass (70-80%) [12]; therefore, the need to use landfills is reduced. Another aspect that is worth mentioning is that thermal incineration plants can be located near large centers, i.e. where the most substantial amount of waste is generated, cutting down transportation costs.

As aforementioned, there are advantages in municipal solid waste incineration, although not implemented or not often used due to some factors. Waste incineration is

## Page 6

not a novel idea and it has been applied in Europe since the end of the 19th century. There has been great public pressure against its use, mainly because the process of waste burning occurred without any concern for the kind of gases it generated, often associated to pollutants that are harmful to public health. Currently, there are constraints stipulated by governmental agencies regarding the level of pollutants emitted by thermal plants, and a considerable advance in technology to treat gases generated from solid waste combustion (e.g. to mitigate highly harmful compounds such as dioxin, furan, and NOx) is available.

Pavlas et al. [13] demonstrated that WtE plants may provide clean and reliable energy in cogeneration mode, contributing to primary energy savings in conventional utility systems. Eight compositions of proven technologies (reciprocating engine cogeneration, biomass-fired steam plant, biomass-fired organic Rankine power plant, and cogeneration-only plants) were compared to a 100 kt/year WtE plant with backpressure turbine. The environmental impact of WTE was quantified reveling that just for SOx emissions, WtE plant has comparatively higher values. In spite of this, the general public demonstrates difficulties in the acceptance of using such technology due to the known “Not In My Back Yard” (NIMBY) syndrome [14,15]. A very recent and holistic analysis of WtE incineration that contemplates all these questions is presented by Makarichi et al. [16]. The involvement of communities for sharing common responsibilities, the harmonization of WtE plants in the landscape through innovative architectural structures, the opening of WtE installations to the public, and the dissemination of scientific information for changing the public's perception of waste burning are relevant efforts for improving WtE acceptance.

Gas turbine integration with gasification [17] and with incineration [18,19] of MSW have been searched aiming at the increase of WtE efficiency. The system with a gas turbine integrated to an MSW incinerator is also known as ‘hybrid-cycles’, and it is the

## Page 7

object of the present work. According to Korobitsyn et al. [19], the low efficiency of WtE plants is due to some precautions that must be taken during their operation and that results from the aggressiveness of the flue gas generated during MSW incineration, such as the boiler rearrangement to avoid corrosion, the erosion and the slag formation. These precautions keep the generated superheated steam temperature at values that range from 400 to 450°C. The Zabalgarbi thermal power plant in Bilbao, Spain, is a commercial initiative of this sort [20].

The use of MSW to generate electricity in WtE thermal power plants has been proposed as an interesting alternative for its adequate disposal, whilst avoiding the use of fossil fuels [21] and consequent carbon dioxide emissions. Even with results like the ones from Bidart et al. [22], who identified an economic potential with a factor of two for WtE relatively to landfill gas-to-energy system in Chile, high investment and operating costs are incurred in MSW power generation. These factors lead countries, especially underdeveloped and developing countries, to prefer other waste disposal alternatives.

WtE may prove to be a cost-effective technology by assessing the levy of environmental taxes for power generation cycles by means of carbon taxes. The carbon tax is a form of a Pigouvian tax used as a charge imposed on the fuel costs related to the carbon content share of the fossil fuels used for energy production. The implementation of carbon taxes impacts the prices of fossil energy by raising them and, as a consequence, renewable energy alternatives to fossil fuels are promoted [23]. A possible way to stimulate alternative energies through the imposition of a carbon tax on fossil fuels is through the application of subsidies funded by these taxes, considering that the increase in the price of fossil fuel alone will not necessarily promote greater use of renewable energy.

## Page 8

WtE technologies may be benefited in a carbon trade market, in which the internalization of CO\(_2\) emissions may represent earnings for the MSW entrepreneurs. Different approaches, in which Life Cycle Analysis (LCA) models [24,25] assume more and more significant relevance, were proposed for environmental impact evaluation. The introduction of a tax on incineration processes in Sweden in 2006 was discussed to encourage material recycling [26]. More recently, new changes in legislation on waste management were reviewed in the different EU Member States in the context of the circular economy by considering incineration taxes and sanitary landfills [27].

Frangopoulos and Caralis [28] observed that there is no single and universally acknowledged method to physically and economically assess social and environmental impacts exerted by the construction and operation of energy systems and internalize environmental costs. Two decades after this publication, values of CO\(_2\) emission taxes for various countries obtained from the World Bank's recent survey reveal large numerical disparities among applied environmental taxes [29]. Values varied from 0.01 to 126.26 USD/tonne of CO\(_2\) (in Ukraine and Sweden, respectively), with several European countries setting their taxes in the range of 7 to 30 USD/tonne of CO\(_2\) and applied linearly for all the energy mix power generation technologies.

Academic efforts to better understand the introduction of environmental taxes have been made and the realization that they can hardly ever impact the energy system operation without penalizing the inefficiency of power generation plants started being acknowledged [30,31]. MSW is an environmental liability, considering that it must be necessarily disposed of in landfills or incinerated due to health issues. For reducing the amount of the anthropogenic CO\(_2\) generated from the hydrocarbons combustion process for generating energy, many countries have adopted carbon taxes based on political considerations (i.e., with the political influence of groups interested in the continued use

## Page 9

of fossil fuels) and defined by considering the cost to repair the damages caused in society by such emission [32].

Therefore, it is important to consider adequate conceptual frameworks for carbon taxes definition based on technical and environmental points of view (and reducing the political weight in the final decision), as well as better explaining how the proposed value is positioned in a very ample range of taxes under consideration nowadays. Models proposed for such analysis must adequately consider losses that occur in the power generation processes and that fuels must only be penalized for their anthropogenic carbon content.

At the beginning of the 21st century, in a world context of changing from coal to natural gas as the primary source of thermal power plants, a carbon exergy tax (CET) was proposed [33]. The original CET model considered the concept of destroyed exergy inside the system and the exergy rejected into the biosphere with the plant wastes for assigning a cost to the inefficient energy transformations activities. The application of the exergy destruction concept is relevant for the technological enhancement of equipment and processes by determining the location, the magnitude, and the source of thermodynamic inefficiencies in a thermal system [34]. The concept of destroyed exergy was recently applied to the technical and environmental evaluation of WtE systems [35,36].

The carbon exergy tax (CET) model [30] is based on the exergetic concept; however, it does not adequately encompasses the burning of renewable fuels in its original form. The CET model was then applied to renewable thermal power plants burning biomass (sugarcane bagasse) in comparison to a combined cycle gas turbine (CCGT) burning natural gas [37]. It was demonstrated that a modification of the original model adequately suited the environmental exergy tax on thermal cycles with CO₂ emissions, with neutral

## Page 10

emissions and with CO\(_2\) capture and storage, which were gradually and respectively reduced.

This work presents an analytical procedure for carbon tax assessment to encourage municipal with energy generation-associated solid waste destruction based on the exergy concept. The original CET model is capable of defining an individual cost for CO\(_2\) emissions based on the exergetic efficiency of power plants in order to penalize the most inefficient according to their destroyed exergy. Therefore, the original CET model is not adequate to calculate a carbon tax for the MSW burning, considering it was conceived to penalize fossil fuel burning, and MSW is intended to be destroyed. A modified CET model is presented to adequately consider WtE cycles burning MSW, to comply with environmental requirements for MSW elimination and, at the same time, to compute their corresponding carbon taxes, considering that, unlike fossil fuels, their incineration and subsequent elimination should be encouraged.

2. Fundamentals of the CET model

The conceptual framework associated to the CET model is the definition of exergy. The first law of thermodynamics is conservative, which means that one kind of energy is converted into another type of energy, and never destroyed. However, due to the irreversible nature of the processes, the energy’s initial potential would be destroyed/wasted by thermal losses resulting from the entropy variation, as stated by the second law of thermodynamics. Exergy is defined as the maximum amount of work that can be produced by a stream of matter, heat, or work, as it balances with a reference environment, whose benefits, as a metric for evaluating the environmental sustainability of processes, are being recognized [38].

## Page 11

For a given system, the exergy (B) consists of kinetic, potential, physical, and chemical terms. Kinetic and potential exergy correspond, respectively, to kinetic and potential energy. Specific physical exergy is calculated by subtracting the product that results from the reference temperature (in Kelvin) and the difference of enthalpies from the difference of entropies (considering one of the states as the reference one). Chemical exergy is calculated when a mass flow rate is taken from the restricted reference state to the dead state, in which there is a complete thermodynamic balance [39].

For better understanding, the original CET model is presented in a two-step sequence, detailed as follows: in the first step, exergetic unitary costs are calculated; in the second step, \( \text{CO}_2 \) emissions and the corresponding exergy tax are calculated, as well as their impact on the price of electricity.

2.1 Original CET model

For the first step, the exergetic unitary costs are calculated using the method proposed by Lozano and Valero [39] which establishes that, regardless of how complex a system might be, it may be represented by an incidence matrix \( A \) (\( n \times m \)) that interconnects 'n' subsystems with 'm' system flows, i.e. it represents the physical structure of the plant. Such matrix is structured according to the Proposition P1 intended in the exergetic cost method [40]:

- **Proposition P1** – the exergy cost is a conservative property that allows the writing of as many equations as subsystems that may make up the plant, \( A \cdot B^* = 0 \). This set of equations is stated by applying the exergetic cost balance to the 'n' subsystems of the plant's physical structure.

The concept of exergy is related to the concept of reversible work, i.e., the capacity for doing work, a physical property that is not conservative and that is reduced every time

## Page 12

any irreversible process occurs inside the analyzed control volume [39]. In its turn, the exergetic cost (B\*) is defined as the amount of exergy per unit of time required to produce that flow. As there will usually be more flows than subsystems, i.e. as matrix A \((n \times m)\) is not square, it is necessary to determine \((m-n)\) new equations in order to find the exergy costs of all system flows. This set of equations is structured in a matrix \(\bar{A} \cdot B^* = \bar{Y}^*\), similar to the one presented in Table 1, in which \(\bar{A}\) is the \((m \times m)\) modified incidence matrix, B\* is the vector of exergetic costs \((m \times I)\), and \(\bar{Y}^*\) is the vector of final product costs (that consists of zeros and exergy values, according to the propositions that follow).

In order to rigorously define the \((m-n)\) necessary equations, a procedure based on other propositions attributed to the exergetic cost method is presented [40]:

- **Proposition P2** - the exergy costs of the plant’s input flows (e.g. fuel, air) are the same as their exergies, allowing the calculation of as many equations as input flows of the plant.

- **Proposition P3** - all production process costs must be accounted for by calculating the final product cost. As for losses (L), the zero value should be attributed to the cost of such flows in plants. This proposition generates as many equations as the number of loss flows in the plant.

- **Proposition P4** uses the definitions of fuel and product, which may be divided into:

- (P4-a) If a subsystem output flow comprises the fuel of this subsystem, it may be stated that its unit exergy cost value will be the same as that of the input flow.

- (P4-b) If a product of multiple flows is present in a subsystem, the same unit exergy cost value will be attributed to all of them.

Table 1 presents the modified incidence matrix \(\bar{A}\) and vector \(\bar{Y}^*\) for the hybrid-cycle with PG 7241 (FA) gas turbine to illustrate one of the modeled cycles, in which the set of equations related to each one of the propositions is identified. The

## Page 13

incidence matrix definition is the first step for model design. The unit exergy cost of a given flow is defined according to the following equation (1).

\[
k^* = B^* / B
\]

(1)

Table 1 – Modified incidence matrix \(\bar{A}\) and vector \(\bar{Y}^*\) for hybrid-cycle with PG 7241 (FA) gas turbine

## Page 14

In the second step, the following variables are calculated for the establishment of the carbon tax CET:

- **Cost of destroyed exergy**: it is a way of assigning a weight to the irreversibility of the system according to the magnitude of wasted resources that can be determined by equation (2), for which the unit of \( C_{\text{irr}}(x) \) is (USD/s).

\[
C_{\text{irr}}(x) = \sum_{i=1}^{\text{NC}} c_{\text{irr},i} [B_{\text{in}}(x) - B_{\text{out}}(x)]_i = \sum_{i=1}^{\text{NC}} c_{\text{irr},i} B_{\text{irr},i} \tag{2}
\]

- **Cost of waste exergy**: this term concerns the exergy wasted on the environment in the form of pollutants, whose form is shown in equation (3), for which the unit of \( C_w(x) \) is (USD/s).

\[
C_w(x) = \sum_{r=1}^{\text{NC}} c_{w,i} B_{w,i}(x) \tag{3}
\]

\( c_w \) is the unit cost of the irreversibility produced by a system component (USD/kJ) and \( B_w \) is the exergy wasted by a system (kJ/s). In equation (2), the unit exergy cost of a product is considered, since losses are regarded as a potential product that was wasted. The cost of destroyed exergy together with wasted exergy comprises the inefficiency penalty (PE), whose unit is (USD/h), as described in equation (4), in which the plant utilization factor (\( f_c \)) indicates how long it has been used in a year. It was assumed that thermal power plants burning MSW operate for 7,600 hours a year [41], which means that \( f_c \) corresponds to 3,123 s/h.

\[
PE = f_c \{ C_{\text{irr}}(x) + C_w(x) \} \tag{4}
\]

- **\( CO_2 \) emission intensity**: this term considers the total amount of \( CO_2 \) emitted by the plant, not in absolute values, but as regards the exergy produced by the plant. This term is

## Page 15

represented as a dimensionless number by introducing the term \(I_{CO_2}^{*}\) according to equation (5).

\[
I_{CO_2}^{*} = \frac{I_{CO_2}}{I_{CO_{2,0}}} = \frac{B_p [kW]}{1 [kg] [kWh]} \tag{5}
\]

In this equation, the term \(I_{CO_2,0}\) was assumed by Borchiellini et al. [30] as being \(1 \frac{kg \text{ of } CO_2}{kWh}\).

Thus, it may be concluded that the higher \(I_{CO_2}^{*}\), the greater the environmental impact of the plant becomes due to \(CO_2\) emission, i.e. the greater the number of pollutants for lower production of exergy (kg/h).

• **The charge imposed on \(CO_2\) emissions**: this is the term that considers the penalty of inefficiency (PE) and the \(CO_2\) emission intensity in order to evaluate the amount of the charge imposed on \(CO_2\) emitted by the plant. Once \(C_{CO_2}\) is obtained, it is possible to calculate the CET price, which determines the cost per tonne of emitted \(CO_2\), according to equation (6).

\[
C_{CO_2} = I_{CO_2}^{*} \cdot PE \tag{6}
\]

• **Carbon exergy tax (CET)**: it is obtained by dividing the charge imposed on \(CO_2\) emissions by the amount of carbon emitted by the plant during a given period considered in the analysis, according to equation (7).

\[
CET = \frac{I_{CO_2}^{*} \cdot PE}{G_{CO_2}} \tag{7}
\]

After the CET calculation, the increase in the price of electricity \(\Delta c_{el}\) (USD/kWh) due to CET imposition, a concept introduced by Santarelli [33], is used to evaluate the

## Page 16

effect of CET on the cost of energy produced by the plant, as given in equation (8), in which \(W_{el}\) is the electric power generated by the plant (kW).

\[
\Delta c_{el} = \frac{\text{CET} \cdot G_{CO_2}}{W_{el}} \tag{8}
\]

2.2 Modified CET model

The CET model was originally proposed with the aim of levying a charge to thermal power plants on \(CO_2\) emissions based on the concept of the \(2^{nd}\) law of thermodynamics by focusing on environmental costs and punishing inefficient systems according to their exergy destruction [30]. In the original CET model, the cost of destroyed exergy within the system is proportional to the fuel cost, as the destruction exergy is equivalent to the fuel destruction.

The original method resulted in successful taxes when applied to power plants that burn fossil fuels such as natural gas and coal. However, the application of the CET model in its original formulation for WtE penalizes the use of MSW as a renewable fuel for which its destruction (by incineration) is the desired result.

Therefore, the original CET model was modified to be applied to the evaluation of WtE plants based on hybrid-cycles and the incineration cycle. As the fuel destruction is equivalent to its exergy destruction, the values of unit exergy costs concerning exergy destruction of MSW in the components of the thermal cycles were assumed as negative in the modified CET model - the change in the sign encourages the destruction of MSW (and its exergy).

3. First step CET model applied to hybrid-cycles and incineration cycle

## Page 17

In this section, the original CET model is applied to both the hybrid-cycle and the incineration cycle proposed by Balcazar et al. [41] for São José dos Campos, a Brazilian city of more than half a million inhabitants. The City Hall proposed the composting of organic waste and incineration of non-recyclable waste to waste management and just the last technology was analyzed.

The incineration cycle (Figure 1) burns MSW with the same mass flow rate and lower heating value as the hybrid-cycle by using a reheating steam turbine to improve thermal efficiency, applying mass and energy balances to the incineration cycle components, the thermodynamic properties, and the system mass flows (numbers 1 to 12) were determined, as shown in Table 2. Numbers 13 to 20 refer to exergy associated to the generated net electric power (13), mechanical drive (19) and to what is used for powering pumps (14 and 15); exergy losses in the condenser (16), in the exhaust gases at the chimney (18) and electric generator (20); and the exergy associated with the fuel input (17). Variables \(gr\) to \(gv\) correspond to intermediate points from inlet \(r\) to the outlet \(chr\) points.

Source: Modified from [41]. Figure 1 - Incineration cycle scheme with identification of components and flows

## Page 18

Table 2 - Mass flow rate and thermodynamic values of the incineration cycle selected points (the selected state points can be seen in Figure 1)

The hybrid-cycle shown in Figure 2 has been duly modified from its original reference with the inclusion of exergy flows. In this cycle, the gas turbines exhaust gases (which burns natural gas whose LHV is 50,000 kJ/kg [41]) are sent to the heat recovery steam generator (HRSG) in order to raise the temperature of the superheated steam generated in the incineration process. The numbers were slightly modified; however, they have correspondence with similar components in Figure 1. Municipal solid waste with LHV of 11,640 kJ/kg and a fixed mass flow rate of 4.48 kg/s is burnt in the incinerator [41].

## Page 19

Source: Modified from [41]. Figure 2 - Hybrid-cycle with the identification of components and flows

Four gas turbines were simulated in the hybrid-cycle, whose nominal values are presented in Table 3, and identified as PG7241(FA), Ansaldo AE64.3A, Hitachi H-25, 2xGT 10 and GT10 for their decreasing capacity (the Hitachi GT10 turbine was considered alone and doubled (2x) due to its low capacity of generating electricity on its own). By applying mass and energy balances for the components of this cycle, thermodynamic properties and mass flow rates for the four selected gas turbines in the hybrid-cycle (with numbers according to Figure 2) were depicted in Table 4. The exergy costs required for estimating CET are based on the thermoeconomic method [40].

## Page 20

Table 3 - Data on selected turbines

| Manufacturer | Model | \(\dot{W}_{\text{gt}}\) (kW) | HR (kJ/kWh) | \(\eta_{\text{gt}}\) (%) | \(\dot{m}_{\text{gas}}\) (kg/s) | \(T_{\text{exit}}\) (°C) |
|--------------|-------|------------------|-------------|---------------|-------------------|----------------|
| Hitachi Zosen | GT 10 | 4130             | 12219       | 29.46          | 15.6              | 566            |
| Hitachi      | H-25  | 31000            | 10345       | 34.80          | 94.5              | 564            |
| Ansaldo      | AE64.3A | 75000            | 10579       | 34.03          | 213.0             | 574            |
| Hitachi      | PG 7241(FA) | 171700 | 9875 | 36.46 | 455.0 | 599 |

Source: [41].

Table 4 - Hybrid-cycle design parameters for selected points (the selected state points can be seen in Figure 2)

In order to calculate the original CET concerning the incineration cycle, exergy values of mass flow rate, heat, and work were determined by using the Engineering Equation Solver (EES) software [42]. As presented in Figure 1, 27 equations to determine the exergy unit costs of the cycle need to be defined, in which Proposition P1 established 13 equations according to the exergetic balance of the 13 cycle components (Table 5), and the other equations were obtained through other propositions (Table 6).

## Page 21

The same procedure was applied to calculate the hybrid-cycle unit exergy costs. Following the procedure performed for the incineration cycle, Tables 7 and 8 present the equations obtained through Proposition P1 and other propositions, respectively, to the hybrid-cycle components shown in Figure 2.

| NC | Propositions | Equations |
|----|-------------|----------|
| 1  | 1           | \( B_{f}^{*} - B_{8}^{*} + B_{10}^{*} - B_{11}^{*} - B_{19}^{*} = 0 \) |
| 2  | 1           | \( B_{19}^{*} - B_{13}^{*} - B_{14}^{*} - B_{15}^{*} - B_{20}^{*} = 0 \) |
| 3  | 1           | \( B_{11}^{*} - B_{1}^{*} - B_{16}^{*} = 0 \) |
| 4  | 1           | \( B_{1}^{*} - B_{2}^{*} - B_{14}^{*} = 0 \) |
| 5  | 1           | \( B_{2}^{*} - B_{3}^{*} + B_{12}^{*} = 0 \) |
| 6  | 1           | \( B_{3}^{*} - B_{4}^{*} + B_{15}^{*} = 0 \) |
| 7  | 1           | \( B_{r}^{*} - B_{17}^{*} - B_{gr}^{*} = 0 \) |
| 8  | 1           | \( B_{6}^{*} - B_{7}^{*} + B_{gr}^{*} - B_{gs}^{*} = 0 \) |
| 9  | 1           | \( B_{8}^{*} - B_{9}^{*} + B_{gs}^{*} - B_{gt}^{*} = 0 \) |
| 10 | 1           | \( B_{5}^{*} - B_{6}^{*} + B_{gt}^{*} - B_{gu}^{*} = 0 \) |
| 11 | 1           | \( B_{4}^{*} - B_{5}^{*} + B_{gu}^{*} - B_{gv}^{*} = 0 \) |
| 12 | 1           | \( B_{gv}^{*} - B_{18}^{*} - B_{chr}^{*} = 0 \) |
| 13 | 1           | \( B_{9}^{*} - B_{10}^{*} - B_{12}^{*} = 0 \) |

Table 5 - Equations derived from Proposition 1 for the incineration cycle

## Page 22

Table 6 - Supplementary equations for the incineration cycle

| Components                  | Auxiliary equations                                                                 | Description                                                                 | Proposition |
|-----------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------|------------|
| Steam Turbine              | \( B_8^* - \frac{B_8}{B_7} B_7^* = 0 \)                                                | Steam flow through the steam turbine - 1st flow.                                | 4a         |
|                             | \( B_{11}^* - \frac{B_{11}}{B_{10}} B_{10}^* = 0 \)                                      | Steam flow through the steam turbine - 2nd flow.                                    | 4a         |
|                             | \( B_{20}^* = 0 \)                                                                   | Generator irreversibility                                                      | 3          |
| Steam turbine generator     | \( B_{14}^* - \frac{B_{14}}{B_{13}} B_{13}^* = 0 \)                                      | Net Power ST/Power required by the pump                                      | 4b         |
|                             | \( B_{15}^* - \frac{B_{15}}{B_{14}} B_{14}^* = 0 \)                                      | Pumps power                                                                    | 4b         |
| Condenser                   | \( B_{16}^* = 0 \)                                                                   | Condenser heat exchange                                                   | 3          |
|                             | \( B_r^* = B_r \)                                                                  | MSW, fuel                                                                  | 2          |
| Waste incineration chamber | \( B_{17}^* = 0 \)                                                                  | Exergy destroyed in the combustion chamber                                | 3          |
| Superheater of incinerator A | \( B_{gr}^* - \frac{B_{gr}}{B_{gs}} B_{gs}^* = 0 \)                                    | Hot flow superheater A                                                          | 4a         |
| Superheater of incinerator A | \( B_{gt}^* - \frac{B_{gt}}{B_{gs}} B_{gs}^* = 0 \)                                    | Hot flow superheater B                                                          | 4a         |
| Incinerator evaporator     | \( B_{gu}^* - \frac{B_{gt}}{B_{gu}} B_{gt}^* = 0 \)                                      | Hot flow evaporator                                                          | 4a         |
| Flue-gas stack              | \( B_{18}^* = 0 \)                                                                   | Stack loss                                                                  | 3          |
| Splitter                   | \( B_{chr}^* = 0 \)                                                                   |                                                                          |            |
| Splitter                   | \( B_{12}^* - \frac{B_{12}}{B_{10}} B_{10}^* = 0 \)                                      | Splitter's exit flows                                                          | 4b         |

## Page 23

Table 7 - Equations derived from Proposition 1 for the hybrid-cycle.

## Page 24

Table 8 - Complementary hybrid-cycle equations.

| Component                                      | Auxiliary Equations                                                                 | Description | Proposition |
|--------------------------------------------------|----------------------------------------------------------------------------------------|-------------|-------------|
| Gas turbine cycle (GTC) compressor                 | $B_0^* = B_0$                                                               | Air to compressor | 2           |
| Gas turbine cycle combustion chamber           | $B_c^* = B_c$                                                               | NG fuel to gas turbine cycle | 2           |
| Gas turbine                                      | $B_{cg}^* - \frac{B_{cg}}{B_{cp}}B_{cp}^* = 0$                             | $W_{\text{net, GT}}$ and $W_{\text{compressor}}$ | 4b          |
| Gas turbine generator                            | $B_{gg}^* - \frac{B_{gg}}{B_{gs}}B_{gs}^* = 0$                             | Gases flowing through GT | 4a          |
| HRSG superheater                                | $B_{21}^* = 0$                                                               | Generator irreversibility | 3           |
| HRSG evaporator                                 | $B_{gg}^* - \frac{B_{gg}}{B_{gs}}B_{gs}^* = 0$                             | Superheater hot flow | 4a          |
| HRSG stack                                      | $B_{24}^* = 0$                                                               | Evaporator hot flow | 4a          |
| Steam turbine                                    | $B_{chc}^* = 0$                                                               | Losses to the biosphere | 3           |
| Steam turbine                                    | $B_{13}^* - \frac{B_{13}}{B_{11}}B_{11}^* =$                             | Steam flowing through ST | 4a          |
|                                                      | $B_{12}^* - \frac{B_{12}}{B_{11}}B_{11}^* = 0$                             | Generator irreversibility | 3           |
|                                                      | $B_{19}^* = 0$                                                               | Generator products - $W_{\text{netST}}$ e $W_{\text{pumps}}$ | 4b          |
| ST generator                                    | $B_{18}^* - \frac{B_{18}}{B_{16}}B_{16}^* = 0$                             | Losses to the environment | 3           |
|                                                      | $B_{17}^* - \frac{B_{17}}{B_{16}}B_{16}^* = 0$                             | Losses to the environment | 3           |
| Condenser                                      | $B_{22}^* = 0$                                                               | MSW fuel to the incinerator | 2           |
| Condenser                                      | $B_{23}^* = 0$                                                               | Superheater hot flow | 4a          |
| Waste combustion chamber                         | $B_r^* = B_r$                                                               | Evaporator hot flow | 4a          |
| Superheater of incinerator                      | $B_{gr}^* - \frac{B_{gr}}{B_{gs}}B_{gs}^* = 0$                             | Losses to the environment | 3           |
| Superheater of incinerator                      | $B_{gt}^* - \frac{B_{gt}}{B_{gs}}B_{gs}^* = 0$                             | Flows after splitter | 4b          |
| Incinerator stack                                | $B_{25}^* = 0$                                                               | Losses to the environment | 3           |
| Splitter                                        | $B_{chr}^* = 0$                                                               | Flows after splitter | 4b          |

## Page 25

4. Second step CET modeling of hybrid-cycles and incineration cycle

To propose an appropriate carbon tax for WtE cycles by modifying the original CET model, certain fundamental factors must be defined. For the hybrid-cycle configuration, which burns both natural gas in the gas turbine and MSW in the incinerator, it is necessary to consider the cost of these two fuels in the CET model. The unit cost values of fuels were assumed as \(C_{F, NG}=4.5 \cdot 10^{-6} \text{ USD/kJ}\) [30] for natural gas and \(C_{F, MSW}=1.59 \cdot 10^{-6} \text{ USD/kJ}\) for municipal solid waste. This last value was estimated by considering a gate fee of 18.50 USD/tonne, an approximate value if compared to gate fee values imposed in Brazil: according to [43], it is within the range of 15 to 20 USD/ton, while [44] mention 22.5 USD/tonne.

The mass value of \(CO_2\) produced by the oxidation of 1 kg of carbon (\(\alpha\)) is obtained by a stoichiometric calculation of carbon combustion, in which 1 mole of C and 1 mole of \(O_2\) result in 1 mole of \(CO_2\). Thus, by considering the molecular mass of carbon (12 g/mol) and oxygen (16 g/mol), \(\alpha = 3.667 \frac{\text{kgCO}_2}{\text{kgC}}\) is obtained for natural gas. Although this is the percentage of carbon dioxide released into the atmosphere when burning 1 kg of carbon, the incinerated MSW is composed of a heterogeneous mixture of materials containing either anthropogenic and non-anthropogenic carbon (or biogenic carbon). Thus, only part of this \(CO_2\) influences climate change and should consequently be penalized by carbon exergy taxes. An evaluation considered by Balcazar et al. [41] concerning MSW, whose organic material content exceeds 50%, allowed estimating that the percentage of fossil carbon is 33%, which is consistent with values suggested in the literature [45]. Thus, the value of \(\alpha = 1.211 \frac{\text{kgCO}_2}{\text{kgC}} = \text{was considered for MSW}\).

The percentage by mass of carbon in the fuel [C] was estimated for MSW from the composition stated by [41] as being around

## Page 26

1.5381C + 0.0390H + 0.0013S + 0.4018O + 0.1761H₂O, which resulted in [C]MSW = 0.656; for natural gas; with an estimated composition for methane (CH₄), it was estimated [C]NG = 0.750.

As the original CET model was conceived for single fossil fuels, in the modified CET model, the calculation of destroyed exergy (ΣC\text{irr}) and waste exergy (ΣC\text{w}) must take into account that the hybrid-cycle burns two different fuels, natural gas in the gas turbine, and municipal solid waste in the incineration boiler. Two possible criteria of cost allocation were considered in this analysis to identify the one that would best fit the modified CET model. The partitioned criterion, in which the cost of the MSW was attributed to the incineration-related equipment and the cost of natural gas was attributed to the others; the weighted criterion, in which a single cost, weighted by the cost of each fuel multiplied by its lower heating value, was assumed for all equipment.

Tables 9 and 10 present the results obtained by considering weighted costs for the incineration cycle and for the hybrid-cycle based on gas turbine PG7241(FA), respectively, that are the extreme values in terms of natural gas consumption (no consumption and higher value). The highlighted values correspond to the flows related to MSW processing, and on which the suggested changes in the sign of destroyed and waste exergies will run the CET model adequately reflect the environmental taxes to be levied.

## Page 27

Table 9 - Cost of destroyed and waste exergies in the incineration cycle for weighted costs

| NC | \(k_{e,i}\) | \(c_{irr}\) (USD/kJ) | \(B_c\) (kW) | \(B_s\) (kW) | \(C_{irr}\) (USD/s) | \(k_p\) | \(c_w\) (USD/kJ) | \(B_w\) (kW) | \(C_w\) (USD/s) |
|----|-----------|-----------------|------------|------------|-----------------|------|-----------------|------------|------------|
| 1  | 5.24      | 8.33.10⁻⁶       | 22038       | 20765       | 1.06.10⁻²       | 5.73 | 9.11.10⁻⁶      |            |            |
| 2  | 5.73      | 9.11.10⁻⁶       | 11011       | 10461       | 0.005009        | 6.03 | 9.59.10⁻⁶      |            |            |
| 3  | 5.02      | 7.98.10⁻⁶       | 1060        | 13          | 8.35.10⁻³       | 394.95 | 6.28.10⁻⁴      |            |            |
| 4  | 347.03    | 5.52.10⁻⁴       | 15363       | 15          | 3.93.10⁻⁴       | 362.25 | 5.76.10⁻⁴      |            |            |
| 5  | 10.71     | 1.70.10⁻⁵       | 920         | 366         | 9.43.10⁻³       | 26.94 | 4.28.10⁻⁵      |            |            |
| 6  | 22.80     | 3.62.10⁻⁵       | 456         | 441         | 5.58.10⁻⁴       | 23.60 | 3.75.10⁻⁵      |            |            |
| 7  | -1.00     | -1.59.10⁻⁶      | 62577       | 29432       | -5.27.10⁻²      | 2.13 | 3.38.10⁻⁶      |            |            |
| 8  | -3.10     | -4.92.0⁻⁶      | 39408       | 38296       | -5.47.10⁻³      | 5.42 | 8.61.10⁻⁶      |            |            |
| 9  | -2.95     | -4.69.10⁻⁶      | 34639       | 33689       | -4.46.10⁻³      | 5.02 | 7.98.10⁻⁶      |            |            |
| 10 | -3.38     | -5.38.10⁻⁶      | 26317       | 23882       | -1.31.10⁻²      | 5.96 | 9.48.10⁻⁶      |            |            |
| 11 | -2.79     | -4.43.10⁻⁶      | 14347       | 12952       | -6.17.10⁻³      | 12.41 | 1.97.10⁻⁵      |            |            |
| 12 | 0.00      | 0.00          | 9732        | 8035        | 0.00           | 5.42 | 8.61.10⁻⁶      | 8035       | 6.92.10⁻²     |
| 13 | 5.02      | 7.98.10⁻⁶       | 10592       | 10592       | -3.19.10⁻⁶      | 5.02 | 7.98.10⁻⁶      |            |            |

\(\Sigma C_{irr} = -0.04754\) \(\Sigma C_w = 0.06919\)

Table 10 - Cost of destroyed and waste exergies in the hybrid-cycle PG7241(FA) for weighted costs

## Page 28

5. Discussion of results

As seen in Figure 3, the original (dashed line) and the modified (continuous line) CET model were applied to the hybrid-cycles and the incineration cycle, resulting in higher values of the original CET in comparison to the modified CET for both allocating cost criteria (partitioned in blue, and weighted in green). The original CET is higher for incineration cycle in comparison to hybrid-cycles (except for GT10 and 2xGT10 in the partitioned criterion) and the difference among the original and modified CET values, for both allocation cost criteria, increases clockwise, being associated with the reduction of the cycle’s capacity (from PG7241(FA) gas turbine to incineration). Efficiency, as well as the consumption of natural gas, is also reduced.

Figure 3 - Original CET, modified CET, and thermal efficiency of each configuration

## Page 29

It can also be seen in Fig 3 that for the hybrid-cycle with PG7241(FA) gas turbine, original and modified CET models present exactly equal values for the partitioned criterion (27.85 USD/tonne<sub>CO2</sub>) and very close CET values for original and modified CET for the weighted costs allocation criterion (26.62 USD/tonne<sub>CO2</sub> and 24.43 USD/tonne<sub>CO2</sub>, respectively). For the incineration cycle, the calculated carbon taxes are the same for both costs allocation criteria; however, they represent very distinct values, i.e., 55.85 USD/tonne<sub>CO2</sub> for the original CET and 6.52 USD/tonne<sub>CO2</sub> for the modified CET, indicating that original CET imposes a disproportional penalty on the incineration cycle, considering its utility for destroying MSW.

By comparing the behavior of cost assignments, the partitioned situation revealed CET values that are higher (or equal) than the values obtained with the weighted assignment for all the cycles, both the original and the modified CET model. According to the results of the modified CET model, weighted costs seem to represent the criterion to be adopted because CO<sub>2</sub> emission rates are reduced with less use of natural gas in the configurations (clockwise, except for Ansaldo AE64.3A), contrarily to the behavior of partitioned criterion. Hence, just weighted allocation cost is consistent with the modified CET model. Tables 11 and 12 present the values of calculated parameters by considering the original CET model and the modified weighted model, respectively.

## Page 30

Table 11 - Parameters of the original CET model by assigning weighted costs to the configurations under analysis.

| Parameters | PG7241(FA) | Ansaldo AE64.3A | Hitachi H-25 | 2xGT-10 | GT-10 | incineration |
|-------------|------------|----------------|--------------|----------|-------|-------------|
| \(C_{\text{irr}}\) (USD/s) | 1.30 | 0.79 | 0.35 | 0.20 | 0.16 | 0.12 |
| \(C_{\text{w}}\) (USD/s) | 0.72 | 0.41 | 0.21 | 0.11 | 0.089 | 0.07 |
| PE (USD/h) | 6294.72 | 3549.02 | 1745.36 | 964.23 | 767.77 | 579.11 |
| \(G_{\text{CO2}}\) (kg/h) | 101489 | 54312 | 29589 | 18092 | 15452 | 12813 |
| \(B_{\text{p}}\) (kW) | 236483 | 108614 | 51322 | 22004 | 16086 | 10369 |
| \(I_{\text{CO2}}^*\) | 0.43 | 0.50 | 0.58 | 0.82 | 0.96 | 1.23 |
| \(C_{\text{CO2}}\) (USD/h) | 2701 | 1774 | 1006 | 792 | 737 | 716 |
| \(\Delta_{\text{cel}}\) (USD/kWh) | 0.0114 | 0.0163 | 0.0196 | 0.0360 | 0.0458 | 0.0690 |

Table 12 - Parameters of modified CET model by assigning weighted costs to the configurations under analysis.

It is important to evaluate the economic impact of the \(CO_2\) emission tax from the parameter \(\Delta c_{\text{el}}\), which represents the increase in the electricity cost from CET imposition. Figure 4 illustrates this parameter for the CET values calculated for assigning weighted costs and for carbon tax (CT) values of 20, 25, 30, and 35 USD/tonne of \(CO_2\), which represent examples of burning fossil fuels taxes charged in some countries, mainly the

## Page 31

European ones [29]. A gate fee of 18.50 USD/tonne of MSW was considered in the calculations.

Figure 4 - Variation in electricity costs due to the imposition of environmental taxes (MSW gate fee of 18.50 USD/tonne)

According to the results, the application of a CT of 35 USD/tonne of \(CO_2\) for incineration imposes an increase of 0.0433 USD/kWh in the generated electric power, a value that is reduced to 0.0081 USD/kWh by applying the CET of 6.52 USD/tonne\(_{CO_2}\), i.e., a reduction of 81.3%. For the hybrid-cycles, in the configuration with higher power capacity (PG7142(FA) gas turbine), the application of a CT of 35 USD/tonne of \(CO_2\) results in an increase of 0.0150 USD/kWh in the generated electric power, that is reduced to 0.0105 USD/kWh by applying the CET of 24.43 USD/tonne\(_{CO_2}\).

In terms of electricity cost variations due to the imposition of environmental taxes, the higher capacity hybrid cycles carbon tax obtained by applying the CET weighted cost model is consistent with the carbon tax of 25 and 30 USD/tonne of \(CO_2\). In the same sense, the CET weighted cost model is consistent with the tax of 20 USD/tonne of \(CO_2\).

## Page 32

for cycles of lower capacity. For incineration cycles, CET weighted cost model is the carbon tax with the lowest variation in electricity costs due to the imposition of environmental taxes, revealing the appropriateness of such technology considering its attribution to the environmental liability destruction represented by the municipal solid waste. This result is essential in the discussion of the imposition of a carbon tax over WtE thermal processes as a way to stimulate alternative energies through the imposition of a carbon tax over fossil fuels.

A sensitivity analysis is presented in Figure 5, which evaluates the impact of the MSW price variation; and in Figure 6, concerning the impact of natural price variation on the analyzed cycles. MSW price significantly affects incineration cycle and hybrid-cycle configurations with the lowest gas turbine capacities (12% for 2xGT10, 17.7% for GT10 and 48.6% for incineration). The opposite occurs for natural gas price variation (the incineration cycle does not burn natural gas).

Figure 5 - Effect of the unit cost of MSW on modified weighted CET

## Page 33

Figure 6 - Effect of the unit cost of natural gas on modified weighted CET

6. Conclusion

The development of environmental tax models that better represent the reality of renewable energy sources is necessary for electrical and thermal energy generated by advanced thermal cycles to be able to make its production worthwhile, whereas, at the same time minimizing fossil fuel use and preserving natural resources. A Pigouvian tax model based on the destroyed and lost exergies is then proposed, which is consistent with what is expected from the environmental problem related to municipal solid waste. The model’s conceptual framework, the CET model, was obtained in the literature. Due to the MSW processing specificities, it was adequately modified to adapt to solid waste destruction, as well as to consider its association to fossil fuels in hybrid cycles, for which some criteria needed to be proposed.

## Page 34

The second law of thermodynamics and the concept of exergy is acknowledged herein as a technically appropriate measure to weigh the environmental and energy costs generated by penalizing exergy destruction. In this respect, the modified CET model is quite adequate for such analyses due to its proper conceptual basis, mainly considering the weighted criterion for allocating costs due to the joint burning of fossil and renewable fuels.

An important finding presented herein is that the use of a well-calibrated model for carbon taxes definition for different power plants, and not a single tax linearly applied for every kind of power generating systems, will not only encourage MSW burning but also displace significant penalties imposed on other fuels. The modified CET model aimed at assigning a value to the MSW destruction has led to significant results. It has been proven that penalizing an incineration WtE thermal power station for its anthropogenic CO₂ emissions in attribution to environmental liability destruction represented by the MSW is significantly lower than the rates applied to hybrid-cycles in the same exergy base, or those burning fossil fuels alone.

Acknowledgment

The second author is indebted to the financial support of the Program of Research and Development of the Electricity Sector Regulated by ANEEL (grant number PD-0553-0022/2012) and the financial support provided by PETROBRAS, Brazil, as well as to the National Council for Scientific and Technological Development (CNPq) for his productivity grant (number 301853/2018-5).

## Page 35

References

[1] United Nations, UNFCCC Process - KP Introduction, (2018). https://unfccc.int/process/the-kyoto-protocol.

[2] OECD/IEA, Annex I: Municipal solid waste potential in cities, (2016) 1–9. http://www.iea.org/media/etp/etp2016/AnnexI_MSWpotential_web.pdf.

[3] E.T. de F. Ferreira, J.A.P. Balestieri, Comparative analysis of waste-to-energy alternatives for a low-capacity power plant in Brazil, Waste Manag. Res. 36 (2018) 247–258. doi:10.1177/0734242X17751849.

[4] B. Assamoi, Y. Lawryshyn, The environmental comparison of landfilling vs incineration of MSW accounting for waste diversion, Waste Manag. 32 (2012) 1019–1030. doi:10.1016/j.wasman.2011.10.023.

[5] L. Branchini, Waste-to-Energy: advanced cycles and new design concepts for efficient power plants, Springer Berlin Heidelberg, Heidelberg, 2015.

[6] T. Jamasb, R. Nepal, Issues and options in waste management: A social cost-benefit analysis of waste-to-energy in the UK, Resour. Conserv. Recycl. 54 (2010) 1341–1352. doi:10.1016/j.resconrec.2010.05.004.

[7] A. Kumar, S.R. Samadder, A review on technological options of waste to energy for effective management of municipal solid waste, Waste Manag. 69 (2017) 407–422. doi:10.1016/j.wasman.2017.08.046.

[8] W.P.Q. Ng, H.L. Lam, P.S. Varbanov, J.J. Klemeš, Waste-to-Energy (WTE) network synthesis for Municipal Solid Waste (MSW), Energy Convers. Manag. 85 (2014) 866–874. doi:10.1016/j.enconman.2014.01.004.

[9] S.T. Tan, W.S. Ho, H. Hashim, C.T. Lee, M.R. Taib, C.S. Ho, Energy, economic and environmental (3E) analysis of waste-to-energy (WTE) strategies for municipal solid waste (MSW) management in Malaysia, Energy Convers. Manag. 102 (2015) 111–120. doi:10.1016/j.enconman.2015.02.010.

[10] F. Cucchiella, I. D’Adamo, M. Gastaldi, Sustainable waste management: Waste to energy plant as an alternative to landfill, Energy Convers. Manag. 131 (2017) 18–31. doi:10.1016/j.enconman.2016.11.012.

[11] J. Song, Y. Sun, L. Jin, PESTEL analysis of the development of the waste-to-energy incineration industry in China, Renew. Sustain. Energy Rev. 80 (2017) 276–289. doi:10.1016/j.rser.2017.05.066.

## Page 36

[12] T.R. Ayodele, A.S.O. Ogunjuyigbe, M.A. Alao, Life cycle assessment of waste-to-energy (WtE) technologies for electricity generation using municipal solid waste in Nigeria, Appl. Energy. 201 (2017) 200–218. doi:10.1016/j.apenergy.2017.05.097.

[13] M. Pavlas, M. Tou, L. Bebar, P. Stehlik, Waste to energy - An evaluation of the environmental impact, Appl. Therm. Eng. 30 (2010) 2326–2332. doi:10.1016/j.applthermaleng.2009.10.019.

[14] A. a Rentizelas, A.I. Tolis, I.P. Tatsiopoulos, Combined Municipal Solid Waste and biomass system optimization for district energy applications., Waste Manag. 34 (2014) 36–48. doi:10.1016/j.wasman.2013.09.026.

[15] C. Achilles, C. Vlachokostas, N. Moussiopoulos, G. Banias, G. Kafetzopoulos, A. Karagiannidis, Social acceptance for the development of a waste-to-energy plant in an urban area, Resour. Conserv. Recycl. 55 (2011) 857–863. doi:10.1016/j.resconrec.2011.04.012.

[16] L. Makarichi, W. Jutidamrongphan, K. anan Techato, The evolution of waste-to-energy incineration: A review, Renew. Sustain. Energy Rev. 91 (2018) 812–821. doi:10.1016/j.rser.2018.04.088.

[17] S. Soltani, S.M.S. Mahmoudi, M. Yari, M.A. Rosen, Thermodynamic analyses of a biomass integrated fired combined cycle, Appl. Therm. Eng. 59 (2013) 60–68. doi:10.1016/j.applthermaleng.2013.05.018.

[18] S. Otoma, Y. Mori, A. Terazono, T. Aso, R. Sameshima, Estimation of energy recovery and reduction of CO2 emissions in municipal solid waste power generation, Resour. Conserv. Recycl. 20 (1997) 95–117. doi:10.1016/S0921-3449(97)00012-8.

[19] M.. Korobitsyn, P. Jellema, G.. Hirs, Possibilities for gas turbine and waste incinerator integration, Energy. 24 (1999) 783–793. doi:10.1016/S0360-5442(99)00034-1.

[20] M. Bianchi, L. Branchini, A. De Pascale, Combining waste-to-energy steam cycle with gas turbine units, Appl. Energy. 130 (2014) 764–773. doi:10.1016/j.apenergy.2014.03.028.

[21] L.A. Ruth, Energy from municipal solid waste: A comparison with coal combustion technology, Prog. Energy Combust. Sci. 24 (1998) 545–564. doi:10.1016/S0360-1285(98)00011-2.

## Page 37

[22] C. Bidart, M. Fröhling, F. Schultmann, Municipal solid waste and production of substitute natural gas and electricity as energy alternatives, Appl. Therm. Eng. 51 (2013) 1107–1115. doi:10.1016/j.applthermaleng.2012.10.021.

[23] K. Zhang, Q. Wang, Q.M. Liang, H. Chen, A bibliometric analysis of research on carbon tax from 1989 to 2014, Renew. Sustain. Energy Rev. 58 (2016) 297–310. doi:10.1016/j.rser.2015.12.089.

[24] A. Karapekmez, I. Dincer, Comparative efficiency and environmental impact assessments of a solar-assisted combined cycle with various fuels, Appl. Therm. Eng. 164 (2020) 114409. doi:10.1016/j.applthermaleng.2019.114409.

[25] C. Mukherjee, J. Denney, E.G. Mbonimpa, J. Slagley, R. Bhowmik, A review on municipal solid waste-to-energy trends in the USA, Renew. Sustain. Energy Rev. 119 (2020) 109512. doi:10.1016/j.rser.2019.109512.

[26] J. Sahlin, T. Ekvall, M. Bisaillon, J. Sundberg, Introduction of a waste incineration tax: Effects on the Swedish waste flows, Resour. Conserv. Recycl. 51 (2007) 827–846. doi:10.1016/j.resconrec.2007.01.002.

[27] J. Malinauskaite, H. Jouhara, D. Czajczyńska, P. Stanchev, E. Katsou, P. Rostkowski, R.J. Thorne, J. Colón, S. Ponsá, F. Al-Mansour, L. Anguilano, R. Krzyżyńska, I.C. López, A. Vlasopoulos, N. Spencer, Municipal solid waste management and waste-to-energy in the context of a circular economy and energy recycling in Europe, Energy. 141 (2017) 2013–2044. doi:10.1016/j.energy.2017.11.128.

[28] C.A. Frangopoulos, Y.C. Caralis, A method for taking into account environmental impacts in the economic evaluation of energy systems, Energy Convers. Manag. 38 (1997) 1751–1763. doi:10.1016/s0196-8904(96)00187-2.

[29] C. Mardones, N. Baeza, Economic and environmental effects of a CO2tax in Latin American countries, Energy Policy. 114 (2018) 262–273. doi:10.1016/j.enpol.2017.12.001.

[30] R. Borchiellini, a. F. Massardo, M. Santarelli, Analytical procedure for carbon tax evaluation, Energy Convers. Manag. 41 (2000) 1509–1531. doi:10.1016/S0196-8904(99)00184-3.

[31] a. F. Massardo, M. Santarelli, R. Borchiellini, Carbon exergy tax (CET): its impact on conventional energy system design and its contribution to advanced systems utilisation, Energy. 28 (2003) 607–625. doi:10.1016/S0360-

## Page 38

5442(02)00179-2.

[32] J.K. Boyce, Carbon Pricing: Effectiveness and Equity, Ecol. Econ. 150 (2018) 52–61. doi:10.1016/j.ecolecon.2018.03.030.

[33] M.G.L. Santarelli, Carbon exergy tax: a thermo-economic method to increase the efficient use of exergy resources, Energy Policy. 32 (2004) 41–427. doi:10.1016/S0301-4215(02)00310-5.

[34] T.K. Ibrahim, M.K. Mohammed, O.I. Awad, A.N. Abdalla, F. Basrawi, M.N. Mohammed, G. Najafi, R. Mamat, A comprehensive review on the exergy analysis of combined cycle power plants, Renew. Sustain. Energy Rev. 90 (2018) 835–850. doi:10.1016/j.rser.2018.03.072.

[35] A.B. Trindade, J.C.E. Palacio, A.M. González, D.J. Rúa Orozco, E.E.S. Lora, M.L.G. Renó, O.A. del Olmo, Advanced exergy analysis and environmental assesment of the steam cycle of an incineration system of municipal solid waste with energy recovery, Energy Convers. Manag. 157 (2018) 195–214. doi:10.1016/j.enconman.2017.11.083.

[36] M.L.N.M. Carneiro, M.S.P. Gomes, Energy, exergy, environmental and economic analysis of hybrid waste-to-energy plants, Energy Convers. Manag. 179 (2019) 397–417. doi:10.1016/j.enconman.2018.10.007.

[37] V.F. Fonseca Filho, J.A. Matelli, J.A. Perrella Balestieri, Carbon exergy tax applied to biomass integrated gasification combined cycle in sugarcane industry, Energy. 103 (2016) 715–724. doi:10.1016/j.energy.2016.02.161.

[38] H.S. Yi, J.L. Hau, N.U. Ukldwe, B.R. Bakshi, Hierarchical thermodynamic metrics for evaluating the environmental sustainability of industrial processes, Environ. Prog. 23 (2004) 302–314. doi:10.1002/ep.10049.

[39] S. de Oliveira, Exergy: production, cost and renewability, Springer-Verlag, London, 2013. doi:10.1007/978-1-4471-4165-5.

[40] M.A. Lozano, A. Valero, Theory of the exergetic cost, Energy. 18 (1993) 939–954. doi:10.1016/0360-5442(93)90006-Y.

[41] J.G.C. Balcazar, R.A. Dias, J.A.P. Balestieri, Analysis of hybrid waste-to-energy for medium-sized cities, Energy. 55 (2013) 728–741. doi:10.1016/j.energy.2013.02.003.

[42] S.A. Klein, Engineering Equation Solver (EES), (2017).

[43] S.G. Ribeiro, WTE: The Redeemer of Brazil’s waste legacy?, Waste Manag.

## Page 39

World. (2011) 1. https://waste-management-world.com/a/wte-the-redeemer-of-brazils-waste-legacy.

[44] M.M.V. Leme, M.H. Rocha, E.E.S. Lora, O.J. Venturini, B.M. Lopes, C.H. Ferreira, Techno-economic analysis and environmental impact assessment of energy recovery from Municipal Solid Waste (MSW) in Brazil, Resour. Conserv. Recycl. 87 (2014) 8–20. doi:10.1016/J.RESCONREC.2014.03.003.

[45] K.T. Osman, Soil degradation, conservation and remediation, Springer, Dordrecht, 2014.

## Page 40

DEFINING A CARBON TAX TO ENCOURAGE WASTE-TO-ENERGY

CYCLES

Gustavo José Gonçalves Mollica\textsuperscript{1,a}

José Antonio Perrella Balestieri\textsuperscript{1,b,}

\textsuperscript{1} Universidade Estadual Paulista (UNESP), Faculdade de Engenharia de Guaratinguetá, Avenida Ariberto
Pereira da Cunha, 333, Guaratinguetá, SP, Brazil,

\textsuperscript{a} gustavo.mollica@unesp.br
\textsuperscript{b} jose.perrella@unesp.br
*Corresponding author: Phone: +55 12-3123-2160

Highlights

- Carbon taxes affect the prices of fossil energy and stimulates renewable sources.
- A carbon tax was modeled for hybrid- and incineration cycles burning solid wastes.
- Destroyed exergy is taken into account in the Carbon Exergy Tax model.
- The Carbon Exergy Tax encourages the desirable destruction of solid wastes.

