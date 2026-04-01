## Page 1

Surrogate Reaction Mechanism for Waste Incineration and Pollutant Formation

Corinna Netzer, \(^*\) Tian Li, and Terese Lovás

Cite This: Energy Fuels 2021, 35, 7030–7049

ACCESS | Metrics & More | Article Recommendations | Supporting Information

ABSTRACT: The incineration of municipal solid waste (MSW) is an attractive technology to generate thermal energy and reduce landfill waste volume. To optimize primary measures to ensure low emission formation during combustion, numerical models that account for varying waste streams and their impact on nitrogen oxide (NO\(_x\)) formation are needed. In this work, the representation of the fuel by surrogate species is adopted from liquid fuel and biomass combustion and applied to solid waste devolatilization and combustion. A surrogate formulation including biomass components, protein, inorganics, and plastic species is proposed, and a comprehensive description of the heterogeneous and homogeneous reactions is developed. The presented work combines and extends available schemes from the literature for woody and algae biomass, coal, and plastic pyrolysis. The focus is set on the prediction of fuel NO\(_x\) and its precursors, including cyclic nitrogen-containing hydrocarbons. Additionally, the interaction of NO\(_x\) with sulfur and chloride species is accounted for, which are typically released during the devolatilization of MSW. The model allows for predicting thermogravimetric analysis measurement of waste fractions and different waste mixtures. The proposed kinetic mechanism well reproduces NO\(_x\) formation from ammonia and hydrogen cyanide and its reduction under selective non-catalytic reduction conditions. The chemical model is successfully applied to predict the released gas composition along a grate-fired fuel bed using a stochastic reactor network.

1. INTRODUCTION

Municipal solid waste (MSW) emergence is increasing worldwide and is predicted to grow further in the future.\(^1\) Therefore, efficient waste stream management has become more important from an economic and environmental point of view. Thanks to its benefits over landfills, the capacities of MSW treatment by incineration are growing in China\(^2\) and Europe. For the European market, this development is addressed and supported by the European Landfill Directive.\(^3\) In waste-to-energy (WtE) plants, heat and power is generated from wastes, while at the same time, the mass and volume of the waste that must be landfilled are reduced. Further, the incineration process reduces environmental risks compared to landfills, e.g., by reducing the emission of greenhouse gas methane (CH\(_4\)).\(^4\) However, just as with every combustion process, waste incineration emits harmful substances. Nitrogen oxides (NO\(_x\)) are of significant concern because they act as an acid rain precursor and in the formation of photochemical smog.\(^5\) MSW contains a wide variety of materials, e.g., food and other organic wastes, different papers, plastics, metals, and composite materials. During combustion of this diverse mixture, corrosive or poisonous species, such as sulfur oxides (SO\(_x\)), hydrochloric acid (HCl), and dioxins, are emitted besides typical combustion byproducts and emissions. These emissions are strictly regulated, and flue gases are cleaned according to regulations before released into the atmosphere. To fulfill the rules, primary measures reduce the formed emissions during combustion by control of the operating conditions, such as air staging or reburning, and secondary measures, i.e., cleaning of the flue gases after the combustion, are commonly applied nowadays. Thanks to their high effectiveness, secondary measures are advantageous, but their operation is expensive. Therefore, the additional use of primary measures is still important. To improve primary measures or develop a new low emission methodology, the complex emission formation and their determining factors have to be further investigated. Emission and precursor measurements are carried out to gain further insights. Still, as a result of the large size of waste incineration plants and limited access to the furnaces, species concentration measurements are usually limited to a certain range of the fuel bed and some single selected points in the flue gas. For example, Jepsen et al.\(^6\) and Bojer et al.\(^7\) reported species measurements above the grate of full-scale WtE plants using water-cooled probes with a length of up to 6 m. Jepsen et al.\(^6\) measured major combustion products and fuel NO\(_x\) precursors at four

Special Issue: In Memory of Mario Costa

Received: October 17, 2020
Revised: February 1, 2021
Published: February 11, 2021

\(^1\) https://dx.doi.org/10.1021/acs.energylef.0c03485
\(^2\) Energy Fuels 2021, 35, 7030–7049

## Page 2

points along the grate, and Bojer et al.7 detailed corrosive species at five incidences. Razmjo0 et al.8 presented species concentrations within the fuel bed of a comparable small plant and woody residues.

Numerical modeling can help extend the available data by a comprehensive analysis of the combustion process of the combustion chamber. Detailed studies with a focus on \(\text{NO}_x\) are, e.g., presented by Jell et al.9 and Frank et al.10 To investigate the \(\text{NO}_x\) emission formation, it is clear that the emission chemistry has to be mathematically described and implemented into numerical simulations, starting from devolatilization in the fuel bed to \(\text{NO}_x\) precursor formation, throughout the entire process to the conditions in aftertreatment units.

The devolatilization kinetics of MSW are usually determined by thermogravimetric (TG) analysis, which measures the weight loss under pyrolysis conditions, and differential thermogravimetric (DTG) analysis, from which reaction rate parameters can be found. The rate of mass conversion can be determined by11

\[\frac{d\alpha}{dt} = A \exp \left( \frac{-E_a}{RT} \right) (1 - \alpha)^n\]

where \(A\) is the frequency factor, \(E_a\) is the activation energy, \(T\) is the temperature, \(R\) is the universal gas constant, \(\alpha\) is the mass conversion rate, and \(t\) is the time. For the kinetic rate estimation, different approaches are proposed.11 Examples are the nonlinear least squares algorithm,12 the Avrami–Eroffev equation,13 and the modified integral Coats–Redfern method for non-isothermal reaction conditions.14 Typically, the reaction parameters are determined for a specific waste sample or material, such as juice cartons, wood type, or paper quality. Their decomposition is then described by a global heterogeneous decomposition step and global cracking or decomposition pathways, including tar, gases, and char.11 This approach is widely used for \(\text{MSW}^{12-20}\) but lacks the flexibility to describe and interchange the solid fuel composition to predict changes in released gas and tar species compositions and emission precursors as a function of varying waste streams. The use of surrogate species and a corresponding detailed chemistry scheme can overcome this descriptive character and direct simulations toward predictive results. The concept of surrogate species is well-established in liquid fuel combustion. In extreme cases, only one surrogate species, e.g., \(n\)-heptane, represents the hundreds to thousands of different diesel fuel species. The underlying idea is that the surrogate fuel aims to represent the main chemical and physical properties of the true fuel to emulate its combustion behavior. In liquid fuel combustion, this concept is not only used to replicate the commercial fuel in numerical simulations but also to design standard and reference test fuels. In comparison to liquid fuel combustion, solid fuels and, specifically, waste streams are characterized by the variation and heterogeneity of the materials, and consequently, an even larger number of elements and species have to be considered in a modeling approach. The concept of a surrogate fuel has been successfully applied to represent woody biomass by Ranzi and co-workers21-23 and Anca-Couce and co-workers24,25 and algae biomass by Debiagi et al.26 The potential and need for the use of surrogate species in solid fuel combustion are not limited to the solid-phase description but is also needed for the released gas and tar species, as highlighted by Zindaricic et al.27 for the simulation of sewage sludge and Mehrabian et al.28 for biomass simulation. Often, the released gas mixture is represented by syngas or mixtures with up to \(C_2\) species, which are much smaller than expected tar species in solid fuel combustion and, consequently, have different activation energies and ignition delay times and might not include intermediate species that are potential emission precursors. To model MSW, the surrogate blend should represent the main combustion characteristics of the fuel. Desirable properties are (1) the composition according to the ultimate component analysis (UCA), (2) the lower heating value (LHV), and (3) a range of representative tar species, including aromatic and nitrogen-containing species. The UCA composition represents the contents of carbon, hydrogen, and oxygen, which make up most of any waste mixture. Their ratio can be correlated to the lower heating value of the fuel and, therefore, the heat release. According to the UCA, one can also assign nitrogen and corrosive species to the surrogate. The nitrogen content is considered a key characteristic because the dominating \(\text{NO}_x\) formation pathway is fuel \(\text{NO}_x\).5 The mass contribution of the corrosive species, such as sulfur and chlorine species, is negligible in waste streams. Still, their formation and corrosive characteristics may lead to an upper temperature limit in the waste incineration plants, e.g., in the superheaters, for protective measures. Therefore, the release of corrosive species is linked to the electrical efficiency of plants. Further, sulfur and chlorine have been shown to limit or catalyze the further oxidation of \(\text{CO}^{29,30}\) and interact with \(\text{NO}_x\) chemistry by their impact on the formation of \(\text{H}_2\), \(\text{O}\), and \(\text{OH}\) radicals.31-33 They are also involved in joint reaction pathways, nitrosyl chloride formation,34,35 and reactions between \(\text{SO}_x\) and \(\text{NO}_x\) species.36 These findings suggest that the mathematical description of the gas phase in WtE plants should include those species.

The description of the fuel through a surrogate blend also enables the use of a more detailed description of the gas phase, including tar species. As introduced by Ranzi and co-workers21-23 for biomass, in such a combination, the gas-phase species and reactions are described by species up to \(C_{11}\) and hundreds of reactions. This degree of detail of intermediate species allows for the introduction of models that describe species formation based on available intermediate species, precursors, and the local radical pool. In WtE applications, most \(\text{NO}_x\) is emitted as nitrogen monoxide (\(\text{NO}\)), which is formed during combustion, and later under atmospheric conditions oxidized to mainly \(\text{NO}_2\), with small amounts of \(\text{N}_2\text{O}\).9 \(\text{NO}\) can be produced by different mechanisms and species. Fuel \(\text{NO}_x\) is a product of \(\text{NO}_x\) precursors, such as ammonia (\(\text{NH}_3\)) and hydrogen cyanide (\(\text{HCN}\)). The precursors are released during devolatilization and further oxidized to \(\text{N}_2\) or \(\text{NO}\) depending upon the local temperature and stoichiometry. Additionally, some \(\text{NO}\) can be released directly by the solids in a first initiating step.5,6 Thermal \(\text{NO}_x\) contributes less because the local temperatures over the fuel bed of waste incineration plants are usually too low for the thermal \(\text{NO}_x\) window of \(1400-1800 \text{K}\);5 hence, thermal \(\text{NO}_x\) is mainly formed in local hot spots caused by the secondary air injection further up the combustion chamber.9 To a small amount, \(\text{NO}_x\) is formed by the \(\text{N}_2\text{O}\) mechanism37 or via NCN, which is a result of the \(\text{CH}\) radical break up of the triple bond of \(\text{N}_2\) molecules (prompt \(\text{NO}_x\)).38 Several detailed gas-phase mechanisms that offer a description of the different \(\text{NO}_x\) formation mechanisms are available in the

## Page 3

literature. Respecting the conditions above the fuel bed, they capture the \(\text{NO}_x\) formation during reburning, staged combustion, and in selective non-catalytic reduction (SNCR) units. However, those schemes do not include corrosive species that can impact the \(\text{NO}_x\) formation in the free broad of a WtE plant.

In this work, to the best knowledge of the authors, a surrogate formulation for MSW is presented for the first time. The model consists of a comprehensive description of the devolatilization and heterogeneous and homogeneous reactions for solid waste incineration. The model is based on available reports for biomass components from the literature and extended by knowledge to plastic and coal pyrolysis. Furthermore, a method for the surrogate formulation is proposed. The gas-phase chemistry model aims to include representative tar species and \(\text{NO}_x\) formation, including models for fuel \(\text{NO}_x\) and interaction reactions with sulfur and chlorine species. The manuscript is structured as follows: first, the selected surrogate species are presented and validated individually. The introduction and validation of species and submodels are split into sections for biomass species, products from reactions with inorganic components, and plastic species. Second, the methodology to formulate surrogate mixtures is presented and validated against composite materials and MSW mixtures. Third, the gas-phase chemistry compilation, including submodels and a model reduction strategy, is discussed. In the last step, the developed reaction scheme is employed to predict the species release along a grate-fired fuel bed of a typical waste incineration plant. For this simulation, a reactor network approach consisting of stochastic reactors that account for solid, pore, and gas-phase kinetics and inhomogeneity within the fuel bed is applied. The prediction is validated against data from the literature for \(\text{NO}_x\) and its precursors, sulfur, and chlorine species. Before the paper is concluded, the limitations and potentials of the presented approach are discussed.

2. CHEMICAL MODEL

MSW is a heterogeneous mixture of food and other organic waste, different types of paper and cardboard, various plastic components, inorganic species, metals, and composites of those materials. The aim of the developed chemical model for MSW incineration is to describe the gas release of this heterogeneous fuel mixture, the reactions of released gases, and emission formation in the gas phase. The emphasis is on \(\text{NO}_x\) chemistry, including thermal, fuel, and prompt \(\text{NO}_x\) pathways and their interaction with sulfur and chlorine species. The solid-phase scheme combines reaction schemes for woody biomass and algae pyrolysis, including reaction products from inorganic species and metalplastics (gaseous species captured in the solid structure), coal conversion, and single plastic species. Metals and glass are neglected because they contribute little to the heat release. Chlorine species with up to 9000 mg/L\(^{45}\) and sulfur species with up to 130 mg/L\(^{45}\) are only present in small amounts in MSW, but their species are linked to \(\text{NO}\) chemistry\(^{31-36}\) and, therefore, need consideration. Hence, the included elements are carbon (C), oxygen (O), hydrogen (H), nitrogen (N), chlorine (Cl), sulfur (S), and silicon (Si) (ash).

The developed chemical model is based on the scheme by Ranzi et al.,\(^{22}\) which provides the modeling of devolatilization of woody biomass and the subsequent reactions in the gas phase. The heterogeneous reaction scheme is extended with nitrogen-containing species to model fuel \(\text{NO}_x\) formation from biomass and plastic components, by a plastic containing chlorine, and species that account for the release of sulfur- and nitrogen-containing products of heterogeneous reactions with inorganics. The gas-phase mechanism is correspondingly extended to contain \(\text{NO}_x\) and \(\text{NO}_x\) precursor chemistry (NH\(_3\) and HCN) and cyclic nitrogen-containing species, sulfur, and chlorine chemistry. The model components are chosen according to the following criteria: (1) well-validated in the literature, (2) a small absolute number of species and reactions, and (3) if possible, from the same research group for consistency. The extension for the solid-phase description is presented, followed by the proposed surrogate formulation and the gas-phase scheme.

2.1. Heterogeneous Reactions. A MSW mixture can be divided into material fractions. The fractions considered in the presented model are food and organic wastes, textiles, papers and cardboard, plastics, and inorganic components. Food and organic leftovers are modeled using surrogate species for woody biomass and protein.

Food waste, such as vegetables and fruits, meat, and other organic waste (e.g., resulting from landscaping and gardening, wood chips, and wooden consumer goods) include to a large extent the basic modules of plants, which are cellulose, hemicellulose, and lignin. Green biomass, fruits, seeds, and meat also contain protein, starches, sugars, and lipids. From this group, only proteins are included in the model. Starches, sugars, and lipids have the same concentrations in a MSW mixture as the wood components mentioned above. Still, they do not release significantly different tar and gas species but mainly oxygen-containing tar species, small aromatic species, and typical pyrolysis products (H\(_2\), CH\(_4\), and C\(_2\)H\(_4\))\(^{26}\) nor do they contribute to critical phenomena, such as the fuel \(\text{NO}_x\) formation from nitrogen-containing species, such as, e.g., protein. Textiles and papers are bio-derived materials that contain to a large extent wooden fibers. Hence, woody biomass surrogate species can also represent these materials. Plastics release a significant amount of aromatic species and have different functional groups than bio-derived streams. They typically do not include oxygen or, if so, only in little amounts but can consist of nitrogen or chlorine functional groups depending upon their application purpose. The model consists of the most common plastics in MSW streams [polyethylene (PE), polypropylene (PP), and polystyrene (PS)] but also polyamide (PA) and polyvinyl chloride (PVC) to model fuel \(\text{NO}_x\) and chlorine release, respectively. Inorganic waste components are not directly modeled in the presented scheme, but their product gases of heterogeneous reactions are included. In this way, e.g., the sulfur content of a MSW mixture can be modeled. Modern products and wastes are often composites. For example, newspapers, including mainly wood fibers and inorganic components in the printing ink, and packaging or wrappings, have several layers made of paper, plastics, metals, and glue. The surrogate concept assumes that those materials can be represented by a mixture of the previously mentioned surrogate species that capture the overall combustion behavior, release representative tar species, and mimic the emission characteristic of those materials.

The presented mathematical description of the waste surrogate is based on simplified single- and multi-step reactions to describe devolatilization. Still, the model is based on the concept of experimentally derived apparent reaction rates, but instead of determining these apparent

## Page 4

reaction rates for a specific MSW mixture, the rates describe the decomposition of single surrogate species. This concept allows for the combination of the surrogate species to represent any waste mixture flexibly. Consequently, the solid-phase scheme consists of a much lower number of species and reactions than that of the detailed gas-phase model, which follows kinetic measurements and fundamental rate estimations for elementary reactions. The main aim of the developed surrogate and solid-phase model is to model the mass conversion from solid to gas phase accurately and to provide representative key characteristics of the released gases, which are different tar types, nitrogen- and oxygen-containing and aromatic species, other functional groups following the concept of group contribution methods, and emission precursors (NH₃, HCN, sulfur, and chlorine species). All surrogate species and their primary purpose in the surrogate model are listed in Table 1.

2.1.1. Biomass Surrogate Species. For the biomass fraction, the reaction scheme by Ranzi et al., which includes 18 species and 23 reactions, builds the base and is adopted here entirely and unchanged. The included surrogate components are cellulose (CELL), hemicellulose (HCE), and lignin species with different C/H/O ratios denoted LIGC, LIGH, and LIGO. Further, gaseous species trapped in the solid phase (metaplastics), G(CO), G(CO₂), G(COH₂) and G(H₂), char (Cₛ), and moisture (H₂Oₛ), are comprehended. The nitrogen content in biomass wastes is represented by the suggested surrogate species for algae pyrolysis by Debiagi et al. From this scheme, the protein PROT (C₄₀₀H₉₀O₁₅₀N₈₆) is chosen because it releases a larger amount of NH₃ than HCN, which corresponds to the ratio found in MSW mixtures. For this implementation, the set of metaplastics is extended by G(NH₃) and G(HCN). The reactions are given in Table 2. Please note that the reactions by Debiagi et al. are included in the table.

Table 2. Protein Species and Reactions Included in the Solid-Phase Mechanism

| reaction | A (s⁻¹) | n | Ea (kJ/mol) |
|----------|--------|----|-----------|
| PROT → 5PROT₂ + 27NH₃ + 7HCN + 20.75G(H₂) + 21.5CH₄ + 70C₂H₄ + 23.5H₂O + 0.5NO + 0.5pyrole + 0.5pyridine + 0.5C₅H₄O₂ | 1.00 × 10⁴ | 0.00 | 64.9 |
| PROT₂ → 27char + 2charN + 1.0833C₆H₆ + 3G(NH₃) + 1.5G(CO) + 22H₂O + 0.5pyrole + 0.5pyridine + 0.5C₅H₄O₂ + 0.5NO | 1.00 × 10³ | 0.00 | 62.8 |

aReactions and rates by Debiagi et al.

Table 1. Solid Surrogate Species

| species | description | reference reactions | reference reaction rates |
|---------|-------------|---------------------|-------------------------|
| cellulose, CELL | biomass component | Ranzi et al. | Ranzi et al. |
| hemicellulose, HCE | biomass component | Ranzi et al. | Ranzi et al. |
| lignin, LIGO | lignin rich in oxygen | Ranzi et al. | Ranzi et al. |
| lignin, LIGH | lignin rich in hydrogen | Ranzi et al. | Ranzi et al. |
| lignin, LIGC | lignin rich in carbon | Ranzi et al. | Ranzi et al. |
| protein, PROT | nitrogen content in biomass | Debiagi et al. | Debiagi et al. |
| CO₂i | release of CO₂ from inorganics | Debiagi et al. | Debiagi et al. |
| NH₃i | release of NH₃ from inorganics | Debiagi et al. | Debiagi et al. |
| (H₂S SO₂ COS) | release of H₂S, SO₂, and COS | | |
| polyethylene, PE | typical plastic species | Wu et al. | Wu et al. |
| polypropylene, PP | typical plastic species | Wu et al. | Wu et al. |
| polystyrene, PS | high release of aromatics | Wu et al. | Wu et al. |
| polyamide, PA | fuel NO from plastics | Herrera et al. | Herrera et al. |
| polyvinyl chloride, PVC | release of HCl | Wu et al. | Wu et al. |
| H₂O(S) | moisture content | Ranzi et al. | Ranzi et al. |
| ash | ash content fuel | Ranzi et al. | Ranzi et al. |

aThe term "inorganic species" here means representative surrogate species that account for the release of product gases of heterogeneous reactions of inorganic species with the gas phase. The inorganic species themselves and their reactions are not included in the model description.

al.26 include the species TARN (C₁₃H₁₅O₃N₄) that is assumed to be an equimolar combination of C₄H₅N, C₅H₄ON, and C₄H₆O₂N₂. For the oxygen-containing species, no suitable gas-phase chemistry is available in the literature. However, for the representation of nitrogen-containing tar species released during coal pyrolysis, pyridine and pyrrole are suggested. From liquid fuel combustion, detailed reaction schemes for both species are available in the literature, for pyridine (C₅H₅N) by Alzueta et al. and for pyrrole (C₄H₅N) by Wu et al. Toward the use of those gas-phase mechanisms, TARN is replaced here by

\[
\text{TARN} = \text{HCN} + \text{NO} + \text{pyrrole} + \text{pyridine} + \text{C}_3\text{H}_4\text{O}_2
\]

(2)

To balance the stoichiometry, HCN and NO are chosen because they are present in the decomposition reactions for proteins and C₃H₄O₂. C₃H₄O₂ is employed because it is present in the gas-phase mechanism by Ranzi et al., so that no other gas-phase reactions have to be added to represent the ketone group, following the concept of group contribution theories. This reformulation of the decomposition reaction of TARN results in a 35% decrease in the heat of combustion of the product mixture. However, because only 0.09 mol of TARN is formed per mole of PROT, this reduction is considered acceptable here.

The mass loss under thermogravimetry (TG) conditions is validated against experiments available in the literature for all biomass surrogate species. For this comparison, the stochastic gasification module available within LOGEresearch version 1.0.52 and introduced by Weber et al. is employed. In this model, the reactor volume is discretized into non-dimensional virtual packages, called stochastic particles. Each of the stochastic particles contains a certain amount of solid mass, pore gas in the solid, and bulk gas. During a stochastic mixing step, the bulk gas of randomly selected particles is mixed to their mean. Heat can be transferred from the reactor walls, which serve as boundary conditions, and between solid particles. The heat transfer coefficients are calculated using Nusselt laws. In each time step, the chemistry is integrated.

## Page 5

within each of the stochastic particles. In this chemistry step, the devolatilization reactions, surface reactions, and gas-phase kinetics are solved. The solid mass is reduced using the reaction source rates of drying, devolatilization, and heterogeneous reactions. According to the calculated mass loss, the representative diameters of the solid particles are updated. For a detailed discussion and the solved set of equations, the reader is referred to Weber et al. \(^{53}\) and Netzer et al. \(^{54}\) For the chemistry model validation, a set of simulations for each surrogate species is carried out. For these simulations, the solid mass is set to consist of one surrogate species only. The temperature within the reactor is initialized by 300 K, and the wall temperature is initialized by 2000 K. In the model, the bulk gas and solid mass are heated by radiation from the wall and heat transfer between random selected stochastic particles. The heating results in a fixed rate of 12.5 K/min. For the simulations, reactors with a volume of 1 L are chosen. The initial solid mass is set to 10 mg, and the air flow rate is set to 1.15 g/s. During the simulation, the initialized surrogate species will be transformed as specified in the reaction mechanism; e.g., HCE first transforms to HCE\(_1\) and HCE\(_2\), which then result in tar and gas species, metaplastics, and char. For the tree lignin surrogate species, their equimolar weighted sum, denoted by “sum LIG” in Figure 1c, is compared to the measurement rather than the single surrogate species. Figure 1 shows that, for all biomass surrogate species, the weight loss (actual mass over initial mass, \(w/w_0\)) is predicted well compared to the experiments.

2.1.2. Inorganic Surrogate Species. To account for the gas products from heterogeneous reactions of inorganic species, the model for CO\(_2\) and NH\(_3\) release of algae biomass by Debiagi et al. \(^{26}\) is added to the reaction set. For MSW waste, a more considerable amount of NH\(_3\) is usually released than NO. \(^{6,9}\) This ratio is reflected in the model by changing the species G(NH\(_3\) NO) in the scheme by Debiagi et al. \(^{26}\) to account only for NH\(_3\) release. The new species is denoted with NH\(_3\)i, and released NH\(_3\) can form NO in the gas phase downstream. The reaction rate is adopted unchanged. In analogy, a compound to model the release of sulfur species is formulated in this work using knowledge from coal pyrolysis and combustion. In coal, sulfur is bonded in inorganic, mostly FeS\(_2\), and organic structures. The amount of inorganic bonded sulfur is 50–70% larger than the organic amount. \(^{55}\) During pyrolysis and combustion conditions, FeS\(_2\) is reduced through heterogeneous reactions at low temperatures (600–650 K) by O\(_2\), at temperatures of >750 K by H\(_2\), at temperatures of >1050 K by CO, and at temperatures of >1250 K by C atoms. \(^{55}\)

\[
\text{FeS}_2 + \text{O}_2 \rightarrow \text{FeS} + \text{FeSO}_4 + \text{Fe}_2(\text{SO}_4)_3 + \text{Fe}_2\text{O}_3 + \text{SO}_2
\]

\[
\text{FeS}_2 + \text{H}_2 \rightarrow \text{FeS} + \text{H}_2\text{S}
\]

\[
\text{FeS}_2 + \text{CO} \rightarrow \text{FeS} + \text{COS}
\]

\[
\text{FeS}_2 + \text{C} \rightarrow \text{Fe} + \text{CS}_2
\]

As a result of the small amount of sulfur in coal (<3 wt %) and waste mixtures (<1.5 wt % \(^{56}\)), all sulfur is in the developed reaction scheme modeled by a surrogate species and the iron-containing species are not included. In analogy to the species CO\(_2\)i and NH\(_3\)i, the species (H\(_2\)S SO\(_2\) COS)i is formulated. In a two-step reaction pathway from this species, SO\(_2\), H\(_2\)S, and organic COS are released to the gas phase. Duan et al. \(^{57}\) measured released sulfur species from coal in nitrogen (N\(_2\)) and carbon dioxide (CO\(_2\)) atmospheres and found for different temperatures (973–1273 K) an increasing

## Page 6

Table 3. Surrogate Species Representing Gas Products from Inorganic Species Reactions

| reaction | A (s⁻¹) | n | Ea (kJ/mol) |
|----------|---------|----|------------|
| CO₂⁽²⁶⁾ → CO₂ | 1.00 × 10⁷ | 0.00 | 159.0 |
| NH₃⁽²⁶⁾ → NH₃ | 2.50 × 10¹⁰ | 0.00 | 116.3 |
| (H₂S SO₂ COS) i → (H₂S COS) i + SO₂ | 1.00 × 10⁵ | 0.00 | 100.0 |
| (H₂S COS) i → H₂S + COS | 1.00 × 10³ | 0.00 | 60.0 |

trend in released SO₂, H₂S, and COS. It should be noted that, even though oxygen is not present in either pyrolysis atmospheres, SO₂ is found in the product gases. The total amount of those species is within ±2% in mass yield, similar to each other. Therefore, in the present model, the species are assumed to be released in the same amount and CS₂ is omitted. As a result of the findings and assumptions, the release of sulfur species is formulated as

\[
(H_2S SO_2 COS) i \rightarrow (H_2S COS) i + SO_2 \tag{7}
\]

\[
(H_2S COS) i \rightarrow H_2S + COS \tag{8}
\]

The reaction rates are set to replicate the measurement by Zhou et al., as shown in Figure 2, and they are given in Table 3. For comparison, Figure 2 also shows the predicted mass loss for CO₂i and NH₃i and will be further discussed in the Application section. Figure 2b shows the mass yield of the released sulfur and nitrogen species from coal. Coal is modeled here by the mixture NH₃i = 1.56, CO₂i = 0.04, (H₂S SO₂ COS) i = 4.0, Cₛ = 74.96, G(CO) = 7.63, G(COH₂) = 7.41, and G(H₂) = 4.39 in mass percentage to fulfill the UCA measurement reported by Duan et al. In the experiment, the mass yield of coal pyrolysis in a CO₂ atmosphere was measured. HCN was measured and reported, while in the model, NH₃ is released.

2.1.3. Plastic Surrogate Species. The plastic fraction is modeled to contain the most common plastic species in MSW, i.e., polyethylene (PE), polypropylene (PP), polystyrene (PS), and polyvinyl chloride (PVC). A polyamide (PA) species, here polycaprolactam also called nylon 6, is chosen to account for nitrogen-containing compounds. The main structural groups of the included plastics are shown in Figure 3. TG measurements show that these plastics can be divided into two groups. The first group includes PE, PP, PS, and PA. These plastics are devolatilized over a relatively short interval of 100 K with no solid residue. In contrast, the second group, which includes halogenated plastics, in this work, PVC only, has a more complex devolatilization behavior over a broader range of temperatures, with a double-step weight loss and residue formation. Detailed chemical considerations describing the pyrolysis of plastics, including radical formation, propagation, and determination reactions, and different polymer structures are available for PE, PS, PP, and PVC. However, such models are very complicated and not feasible to be incorporated in this work. Hence, for the first group of plastics (PE, PP, PS, and PA), a one-step devolatilization reaction is formulated using the concept of apparent reaction rates that replicates the gas release from experiments on a global level. While reaction rates for these apparent one-step reactions are available in the literature, models for their stoichiometry are not reported. Therefore, their decomposition reactions are formulated using measurements from literature and, if possible, gas-phase species in the reaction scheme by Ranzi et al. to keep the total number of species and reactions to a minimum. Various tar and gas species are released from plastics as a function of the devolatilization temperature. Generally, the released tar fraction (>C₅) contains between 70 and 99 wt% aromatic species and between 0.5 and 22 wt% non-aromatic species. About 80 wt% C₅-C₉ species are constituting the major part, while larger species are about 20 wt%. In experiments, the identified hydrocarbons are benzene, toluene, naphthalene, their methyl appearance, and cycloalkanes and alkanes up to C₁₀. The gas fraction contains among others about 8 wt% methane (CH₄), 10 wt% ethane (C₂H₆), 10 wt% ethene (C₂H₄), 30 wt% C₃ species, 20 wt% C₄ species, 10 wt% C₅ species, and 10 wt% C₆ species. The reactions in the presented model are formulated to represent those ratios of tar and gas species. Their formulation represents a general

Figure 2. Model predictions of the solid mass loss for the inorganic species and mass yield in coal pyrolysis: (a) measured mass loss of sulfur in fixed-bed pyrolysis of raw Bowman’s coal at different temperatures by Zhou et al. and (b) experimental results for pyrolysis yields of sulfur-containing species in a CO₂ atmosphere by Duan et al.

## Page 7

Table 4. Pyrolysis Products in Weight Percentage

|    | literature |    |    | model formulation |    |
|---|---|---|---|---|---|
|    | tar    | gas    | solid    | tar    | gas    | solid    |
| PE    | 51–95    | 5–24.2    | 0–7.5    | 65    | 33    | 2    |
| PS    | 89.5–90    | 2.5–10    | 0–4    | 89    | 10    | 1    |
| PP    | 48–92    | 4–49.5    | 0.12–13    | 49    | 50    | 1    |
| PA    | 30.9–40.8    | 40.1–63.8    | 0    | 60    | 39    | 1    |
| PVC    | 12.3–12.79    | 58–87, including HCl | 30    | 12    | 74    | 13    |

aData for PE, PS, PP, and PVC are from Anuar Sharuddin et al., and data for PA are taken from Michal et al. (PA-6 and PA-7 at 1043 K).

composition under the assumption that larger tar species are fast enough broken up to be negligible. Consequently, species such as toluene, styrene, and larger alkanes are neglected to keep the size of the mechanism low, given that their consideration needs a detailed set of gas-phase reactions. However, following the concept of group contribution methods, their structural groups (methyl group and aromatic ring) are represented using species included in the gas-phase scheme. The main included species are small hydrocarbons \( \text{C}_2\text{H}_4 \), \( \text{CH}_4 \), and \( \text{I-C}_5\text{H}_{10} \) and aromatic species benzene (\( \text{C}_6\text{H}_6 \)) and naphthalene (\( \text{C}_{10}\text{H}_8 \)). Furthermore, the cyclic nitrogen-containing species pyridine (\( \text{C}_5\text{H}_5\text{N} \)) and pyrrole (\( \text{C}_4\text{H}_5\text{N} \)) are included to model PA. Further, HCl is included to model the decomposition pathway of PVC. Small species [HCN, NO, \( \text{H}_2 \), and char (\( \text{C}_5 \))] are used to align the stoichiometry. Their speciation represents the known ratio of released tar (oil), gas, and solid fractions from pyrolysis experiments summarized by Anuar Sharuddin et al. given in Table 4. For this derivation, all species with a molecular mass larger than \( \text{C}_6\text{H}_6 \) are considered to be tar. Char represents the solid phase, and all remaining species are assigned to gas species. Note that, in the devolatilization reactions, the same product composition is released for all temperatures and equivalence ratios. Still, the tar species are cracked and oxidized following the detailed gas-phase reactions for the local conditions.

PE is known to release aromatic species and small hydrocarbons. Here, they are modeled by benzene (\( \text{C}_6\text{H}_6 \)) and naphthalene (\( \text{C}_{10}\text{H}_8 \)) and by the structural main group \( \text{C}_2\text{H}_4 \) of PE and methane, respectively. The presented model does not distinguish between high-density polyethylene (HDPE) and low-density polyethylene (LDPE). They differ in the number of links between the polymer chains and, therefore, properties, such as density, ductility, or tenacity. However, their main polymer chain (\( \text{CH}_2-\text{CH}_2 \)_n and stoichiometry are the same. For the formulation of the speciation reaction, five units (\( n = 5 \)) of the structural element of PE (\( \text{CH}_2-\text{CH}_2 \)_n are used.

\[
(\text{CH}_2-\text{CH}_2)_5 \rightarrow 0.25\text{C}_2\text{H}_4 + 2.25\text{CH}_4 + 0.75\text{C}_6\text{H}_6 + 0.25\text{C}_{10}\text{H}_8 + 1.75\text{H}_2 + 0.25\text{C}_5 \quad (9)
\]

Gases released by PS have the highest amount of tar species and the lowest amount of gas (Table 4) as a result of the phenyl constellation in its structural group (\( \text{CHC}_6\text{H}_5-\text{CH} \)_n (Figure 3). In the scheme, this is modeled by a higher amount of benzene and naphthalene compared to PE and 2-methyl-2-butene (\( \text{I-C}_5\text{H}_{10} \)) instead of methane.

\[
(\text{CHC}_6\text{H}_5-\text{CH}_2)_5 \rightarrow 0.5\text{I-C}_5\text{H}_{10} + 0.6\text{C}_2\text{H}_4 + 3\text{C}_6\text{H}_6 + 1.8\text{C}_{10}\text{H}_8 + 0.1\text{H}_2 + 0.3\text{C}_5 \quad (10)
\]

In addition to the aromatic species, PP produces \( n \)-propyl (\( \text{CHCHCH}_3 \)) and 2-methyl-2-butene to represent species with a methyl group (\( \text{CHCH}_3-\text{CH}_2 \)_n.

\[
(\text{CHCH}_3-\text{CH}_2)_5 \rightarrow 0.5\text{I-C}_5\text{H}_{10} + 1.25\text{CH}_4 + 0.5\text{C}_6\text{H}_6 + 0.5\text{C}_{10}\text{H}_8 + 4\text{H}_2 + \text{CHCHCH}_3 + 0.25\text{C}_5 \quad (11)
\]

The amide group in PA includes nitrogen and oxygen atoms that are not present in the previously discussed plastics. From experiments, it is known that, under pyrolysis conditions, nylon 6 releases mainly caprolactam (\( \text{C}_6\text{H}_{11}\text{NO} \)). For the same reasons as discussed for the protein species, this cyclic component is represented by pyridine (\( \text{C}_5\text{H}_5\text{N} \)) and pyrrole (\( \text{C}_4\text{H}_5\text{N} \)) in the model. This assumption is introduced to keep the gas-phase chemistry scheme reasonably small and aim for the release of fuel \( \text{NO}_x \) precursors. Because pyridine and pyrrole do not contain oxygen, additional species from the gas-phase mechanism by Ranzi et al. are chosen: ketene (\( \text{CH}_2\text{CO} \)) representing the ketone group as well as CO and NO to balance the stoichiometry. The functional group (\( \text{NH}-[\text{CH}_2]_5-\text{CO} \)_n is decomposed into

\[
(\text{NH}-[\text{CH}_2]_5-\text{CO})_5 \rightarrow 2\text{C}_4\text{H}_5\text{N} + \text{C}_5\text{H}_5\text{N} + \text{CO} + 4\text{H}_2 + 2\text{CH}_2\text{CO} + 5.53\text{CH}_4 + 2\text{NO} + \text{C}_6\text{H}_6 + 0.5\text{C}_5 \quad (12)
\]

The reaction rates measured by Wu et al. for PE, PP, and PS and Herrera et al. for PA are employed. The discussed reactions for plastics and their rates are summarized in Table 5. The same simulations as introduced for the biomass species are performed using stochastic reactors and initializing only one surrogate species. The predicted weight loss captures the measured TG curves well in Figure 4. Note that the plastics are modeled with a single decomposition reaction and that, in the setup of the gasification module, it is solved for the steady-state solution for the set temperature. Hence, the model setup does not account for the dependency upon the heating rate.

PVC has a more complex decomposition behavior than the previously discussed plastics. In the first step, during the dehydrochlorination, HCl and solid polyene structures are released. During this process, benzene, naphthalene, and phenanthrene \( \text{C}_{14}\text{H}_{10} \) are released in addition to HCl. In the second step, the polyene molecules rearrange in the melt, form char residues, and release tar species. In this step,

## Page 8

Table 5. Decomposition Reaction Plastic Species\(^a\)

| reaction | \(A\) (s\(^{-1}\)) | \(n\) | \(E_a\) (kJ/mol) |
|----------|----------------|-----|----------------|
| PE → 0.25C\(_2\)H\(_4\) + 2.25CH\(_4\) + 0.75C\(_6\)H\(_6\) + 0.25C\(_{10}\)H\(_8\) + 1.75H\(_2\) + 0.25C\(_S\) | 1.20 × 10\(^{12}\) | 0.63 | 206.3 |
| PS → 0.5I-C\(_3\)H\(_{10}\) + 0.6C\(_2\)H\(_4\) + 3C\(_6\)H\(_6\) + 1.8C\(_{10}\)H\(_8\) + 0.1H\(_2\) + 0.3C\(_S\) | 5.00 × 10\(^{10}\) | 0.50 | 172.0 |
| PP → 0.5I-C\(_3\)H\(_{10}\) + 1.25CH\(_4\) + 0.5C\(_6\)H\(_6\) + 0.5C\(_{10}\)H\(_8\) + 4H\(_2\) + CHCHCH\(_3\) + 0.25C\(_S\) | 6.30 × 10\(^{10}\) | 0.90 | 216.8 |
| PA → 2pyrrole + pyridine + CO + 4H\(_2\) + 2CH\(_3\)CO + 5.53CH\(_4\) + 2NO + C\(_6\)H\(_6\) + 0.5C\(_S\) | 1.50 × 10\(^{11}\) | 0.82 | 210.8 |
| PVC → 0.9PVC\(_1\) + 0.1PVC\(_2\) | 1.00 × 10\(^{10}\) | 0.00 | 129.7 |
| PVC\(_1\) → PVC\(_3\) + SHCl | 1.50 × 10\(^{12}\) | 1.50 | 163.6 |
| PVC\(_2\) → 0.4PVC\(_3\) + C\(_6\)H\(_6\) + SHCl | 1.50 × 10\(^{15}\) | 0.00 | 190.0 |
| PVC\(_3\) → 2C\(_2\)H\(_4\) + 0.25C\(_{10}\)H\(_8\) + 3.5C\(_S\) | 4.80 × 10\(^{16}\) | 0.00 | 266.9 |

\(^a\)Reaction rates according to Wu et al.\(^46\) and Herrera et al.\(^47\)

alkanes, species with one aromatic ring (e.g., toluene, xylene, and styrene), and polyaromatic hydrocarbons (PAHs) are found in measurements.\(^59,61,66\) A one-step reaction cannot describe this behavior as for the other plastics. Anthony\(^66\) proposed a five-step mechanism

\[
\begin{align*}
\text{A} \rightarrow \text{B} + \text{HCl} & \quad (13) \\
\text{B} \rightarrow \text{C} & \quad (14) \\
\text{B} \rightarrow \text{volatiles} & \quad (15) \\
\text{C} \rightarrow \text{D} + \text{volatiles} & \quad (16) \\
\text{D} \rightarrow \text{volatiles} & \quad (17)
\end{align*}
\]

and Wu et al.\(^46\) proposed a four-step mechanism

\[
\begin{align*}
\text{A} \rightarrow \text{C} + \text{gas} & \quad (18) \\
\text{B} \rightarrow \text{C} + \text{gas} & \quad (19) \\
\text{C} \rightarrow \text{gas} & \quad (20) \\
\text{C} \rightarrow \text{char} & \quad (21)
\end{align*}
\]

Hereby, A, B, C, and D are different solid species. The two proposed reaction schemes are combined in this work. In the first step, PVC is split into PVC\(_1\) and PVC\(_2\), representing A and B in the scheme of Wu et al.\(^46\) and in an analogy of the hemicellulose decomposition of Ranzi et al.\(^{21,22}\)

\[
\text{PVC} \rightarrow 0.9\text{PVC}_1 + 0.1\text{PVC}_2 \quad (22)
\]

Equations 13, 14, 15, 18, and 19 are combined to account for the dehydrochlorination. PVC\(_1\) and PVC\(_2\) both undergo dehydrochlorination, forming a solid residue, which is dehalogenated and named here PVC\(_3\). During this step, PVC\(_1\) frees HCl and PVC\(_2\) additionally C\(_6\)H\(_6\).

\[
\text{PVC}_1 \rightarrow \text{PVC}_3 + \text{SHCl} \quad (23)
\]

\[
\text{PVC}_2 \rightarrow 0.4\text{PVC}_3 + \text{C}_6\text{H}_6 + \text{SHCl} \quad (24)
\]

The solid residue PVC\(_3\) decomposes in the next step into an alkene (C\(_2\)H\(_4\)), the two aromatic-ring containing naphthalene, and char (C\(_S\)). For this step, equations 16, 20, and 21 are combined.

\[
\text{PVC}_3 \rightarrow 2\text{C}_2\text{H}_4 + 0.23\text{C}_{10}\text{H}_8 + 3.5\text{C}_S \quad (25)
\]

The further oxidation of char is accounted for in the biomass scheme by Ranzi et al.\(^22\) The reaction rates by Wu et al.\(^46\) are adopted for the PVC decomposition steps. Figure 5 shows the predicted weight reduction and the mass release rate of the

Figure 4. TG experimental curves at 1 K/min (H1), 2 K/min (H2), and 5.5 K/min (H3) for low-density polyethylene, polypropylene, and polystyrene by Wu et al.\(^46\) and at 10 K/min for nylon 6 by Bockhorn et al.\(^65\) Model predictions show the solid mass loss of the corresponding initialized surrogate species (given in the legends) over the temperature range of 500–1000 K.

## Page 9

Table 6. Components of Biomass and Waste Fuels and Their Surrogates

| Component | C   | H   | O   | N   | Cl   | S   | ash | moisture | LHV  |
|-----------|-----|-----|-----|-----|------|-----|-----|---------|-------|
| birch     | 50.2| 7.5 | 39.9| 0.5 | 0.5  | 0.3 | 6.5 | 18.5    |       |
| surrogate | 51  | 6.1 | 40.6| 1.2 | 1.1  | 0.3 | 6.5 | 17.6    |       |
| spruce    | 47.4| 6.3 | 46.2| 0.7 | 0.2  | 0.2 | 6.9 | 17.9    |       |
| surrogate  | 43.9| 5.7 | 42.7| 0.5 | 0.2  | 0.2 | 6.9 | 16.6    |       |
| oil shale (OS) | 12.1| 2.4 | 14.4| 0.6 | 1.6  | 68.8|       |       |       |
| surrogate  | 12.5| 1.7 | 14.5| 0.7 | 1.7  | 68.8|       | 14.9   |       |
| newspaper (NP) | 51.1| 5.9 | 41.9| 0.1 | 0.2  | 8.1 | 1.0 | 17.8    |       |
| surrogate  | 51.8| 6.1 | 41.6| 0.3 | 0.2  | 8.1 | 1.0 | 19.3    |       |
| cardboard (CB) | 48.6| 6.2 | 45  | 0.1 | 0.1  | 8.4 |       | 16.9    |       |
| surrogate  | 44.5| 5.6 | 41.2| 0.1 | 0.1  | 8.4 |       | 16.6    |       |
| paper sludge (PS) | 16.5| 1.6 | 20.2| 0.7 | 1.4  | 59.6|       | 12.7    |       |
| surrogate  | 16.5| 1.6 | 20.2| 0.7 | 1.4  | 59.6|       | 12.7    |       |
| MSW1     | 42.0| 5.7 | 36.6| 1.2 | 7.9  | 0.2 | 7.6 | 18.5    |       |
| surrogate  | 41.3| 5.6 | 31.6| 1.0 | 13.7 | 0.2 | 6.6 | 18.5    |       |
| MSW2     | 44.7| 6.0 | 33.72| 1.7 | 7.5  | 0.7 | 6.7 | 19.5    |       |
| surrogate  | 47.5| 5.8 | 29.4| 1.5 | 12.8 | 0.6 | 5.8 | 19.5    |       |
| MSW3     | 31.2| 4.4 | 18.4| 1.1 | 0.7  | 0.2 | 16.6| 27.5    | 13.5    |
| surrogate  | 31.1| 4.4 | 18.4| 1.1 | 0.7  | 0.2 | 16.6| 27.5    | 13.4    |

*Values in wt% and LHV in MJ/kg. Values for MSW1 and MSW2 are recalculated to account for chlorine.

gas-phase species. Both predictions align well with the TG measurements and with the reported release ranges by Anthony. HCl is released over 520–660 K; benzene is released over 550–650 K; and toluene and alkanes are released over 660–830 K.

2.2. Surrogate Formulation. A linear least squares fit is applied to optimize the surrogate composition toward UCA measurements to compose the surrogates. The optimization toward the UCA composition is beneficial, first, because the lower heating value (LHV) is correlated to the elementary composition, which is important for the heat released during combustion, and second, because the amount of sulfur and chlorine directly give the amount of necessary (H₂S SO₂ COS) and PVC, respectively, while the other species can be used to fit the amount of carbon, hydrogen, and nitrogen. For the least squares fit, the species mass fractions \(Y_i\) are required to fulfill \(0 \leq Y_i \leq 1\) and \(\sum Y_i = 1\). For the fit, some of the surrogates are merged to control their ratio. The biomass species are combined (Bio₁, Bio₂, and Bio₃) using the corner points in the C–H space mixing triangle proposed by Cuoci et al. An equal contribution of the nitrogen content from protein and inorganics in biomass is assumed (Bioₙ). Further,

## Page 10

Table 7. Surrogate Specification Corresponding to Table 6

|    | birch | spruce | OS | NP | CB | PS | MSW1 | MSW2 | MSW3 |
|------|-------|--------|----|----|----|----|-------|-------|-------|
| CELL  | 0.3043| 0.3196 | 0.1501 | 0.3041 | 0.4254 | 0.0992 | 0.2898 | 0.2231 | 0.124 |
| HCE   | 0.2029| 0.2131 | 0.1001 | 0.2027 | 0.2836 | 0.0661 | 0.1932 | 0.1488 | 0.0827 |
| LIGC  | 0.0754| 0.0591 | 0.0782 | 0.0404 | 0.0176 | 0.0011 | 0.0070 |       |       |
| LIGH  | 0.3017| 0.2363 | 0.0209 | 0.1617 | 0.0001 | 0.0025 | 0.0164 |       |       |
| LIGO  |       |        | 0.0919 | 0.0704 | 0.0018 | 0.0116 |       |       |       |
| PROT  | 0.0157| 0.0035 | 0.0097 | 0.0039 | 0.0015 | 0.0097 | 0.0060 | 0.0128 |       |
| NH\(_3\)i | 0.0157| 0.0035 | 0.0097 | 0.0039 | 0.0015 | 0.0097 | 0.0060 | 0.0128 |       |
| CO\(_2\)i |       | 0.0939 | 0.0133 |       | 0.1081 | 0.0292 | 0.0617 | 0.0951 |       |
| (H\(_2\)S SO\(_2\) COS)\(_i\) | 0.0163 | 0.0287 | 0.0034 | 0.002 | 0.0234 | 0.0026 | 0.0085 | 0.0033 |       |
| PE    |       |        |       |       |       |       | 0.0165 | 0.0648 | 0.1222 |
| PS    |       |        |       |       |       |       | 0.0001 | 0.0006 |       |
| PVC   |       |        |       |       |       |       | 0.2057 | 0.1922 | 0.012 |
| PA    |       |        |       |       |       |       | 0.0356 | 0.0270 | 0.0891 |
| PP    |       |        |       |       |       |       | 0.0041 | 0.0162 | 0.0305 |
| H\(_2\)O\(_S\) | 0.065 | 0.069 | 0.05\(^b\) | 0.01 | 0.01\(^b\) | 0.2\(^b\) | 0.13\(^b\) | 0.13\(^b\) | 0.275 |
| ASH   | 0.003 | 0.002 | 0.6883 | 0.081 | 0.084 | 0.5957 | 0.0760 | 0.0666 | 0.166 |

\(^a\)All values are in mass fraction on a wet basis. \(^b\)Denotes assumed values.

because PE and PP have the same H/C ratio yet PE is more commonly found in waste mixtures, \(^5\)e.g., bottles and bags, their ratio is preset here to 80:20, because a linear square fit would always result in a ratio of 50:50.

\[
\text{Bio}_1 = 0.6\text{CELL} + 0.4\text{HCE} \tag{26}
\]

\[
\text{Bio}_2 = 0.2\text{LIG}_C + 0.8\text{LIG}_H \tag{27}
\]

\[
\text{Bio}_3 = 0.2\text{LIG}_C + 0.8\text{LIG}_O \tag{28}
\]

\[
\text{Bio}_N = 0.5\text{PROT} + 0.5\text{NH}_3\text{ji} \tag{29}
\]

\[
\text{plastic}_1 = 0.8\text{PE} + 0.2\text{PP} \tag{30}
\]

The remaining surrogate species are directly used as grid points (or matrix entries) for the interpolation: CO\(_2\)i, (H\(_2\)S SO\(_2\) COS)\(_i\), PS, PVC, PA, and PP. The used grid points and represented areas are shown in Figure 6 for the mass ratio of hydrogen/carbon, oxygen/carbon, and nitrogen/carbon.

In addition to the fit of the elementary balance of the fuel, its ash and moisture contents known from proximate analyses are directly adopted. In case a biomass-derived fuel is considered (e.g., woody biomass or paper), all plastic species are excluded. The maximum content of plastic or biomass fraction is set here to 80 wt% to ensure a heterogeneous blend for waste mixtures. Examples of compiled surrogates are given in Table 6. The elementary composition of the surrogates represents well UCA of solid fuels for biomass (birch, spruce, and oil shale), paper-based mixtures (newspaper, cardboard, and paper sludge), and MSW. The LHV of surrogates is predicted within ±1.5 MJ/kg. The corresponding compositions of the surrogates are given in Table 7. If the references do not include the moisture content, typical values are assumed and denoted in the table. In case further information on the solid fuels are available, they are superimposed on the linear least squares fit, e.g., for MSW\(_1\) and MSW\(_2\), and the PVC amount of the waste mixture is known to be 24.6 and 23.3 wt% and set according to the surrogate composition (before the addition of ash and moisture contents).

Figure 7 shows the prediction of the stochastic reactor model against the TG curves using the surrogates from Tables 6 and 7 as well as their mixtures. The validation experiments cover biomass components (panels a and e of Figure 7), papers and their mixtures (panels b, c, and f of Figure 7), textile components (Figure 7d), and MSW and their blends (panels e and f of Figure 7). The weight loss of birch and spruce is well-predicted for low temperatures, while the final residue is slightly overpredicted (Figure 7a). However, the trend is kept well, which means that a delayed decomposition and higher residue with reference to birch is predicted for spruce. The decomposition of the newspaper is well-reproduced by the model. Its equal-weighted mixture with PVC shows a two-step decomposition as in the experiment but shifted slightly (Figure 7b). Milk and juice cartons are composite materials of cardboard, polyethylene, wax layers, and aluminum foil. \(^15\) Milk cartons are modeled here by 90 wt% cardboard (Table 7) and 10 wt% PE, and juice cartons are modeled here by a mixture of 75 wt% cardboard, 20 wt% PE, and 5 wt% ash, instead of aluminum. Under low temperatures, the final residues of both carton types are well-predicted. However, the two-step decomposition seen in the experiments cannot be reproduced (Figure 7c). A possible explanation is that the only species in the surrogate set with a two-step decomposition is PVC, which is not included in the surrogate formulations for milk or juice cartons. The weight loss prediction of a textile component (modeled here as 90 wt% CELL and 10 wt% ash) replicates well the TG measurement of cotton fibers and the textile structure of a sweater.

In panels e and f of Figure 7, the weight loss prediction of MSW and their mixture with oil shale (OS) and paper sludge (PS) are provided. The MSW surrogates and their blends with paper sludge and oil shale are predicted in good agreement with the measurements. This validation shows that the weight loss rate and residue formation of various materials and complex waste mixtures can be well-predicted using the suggested surrogate species and decomposition scheme. These comparisons show that the formulated surrogates can reasonably well replicate the mass loss for single fractions of MSW (e.g., paper or textiles), biomass species and mixtures, and complex MSW mixtures.

2.3. Gas-Phase Reactions. Similar to the heterogeneous scheme, the secondary gas-phase reactions are also built from the biomass reaction scheme by Ranzi et al. \(^22\) An extension is

## Page 11

made by models that account for fuel \(NO_x\) thermal \(NO_x\) and prompt \(NO_x\) as well as sulfur and chlorine combustion. All included subsets are listed in Table 8. During the compilation and selection of reactions, thermodynamic, and transport data, a strict hierarchy is followed to keep the performance of the base mechanism. If a reaction and its reaction rates or species are present in the base mechanism, these data are adopted for the developed mechanism. If the reaction and species are new, the data from the highest ranked mechanism in Table 8 are used. Rank here means the appearance in descending order.

All selected subsets result in a detailed reaction scheme of 272 species and 3885 reactions. The model is reduced using the necessity analysis and reduction tools available in LOGEResearch to save computational cost during the analysis of solid fuel conversion. Promising candidates for removal are identified by a low necessity \(N\); here, \(N > 0.001\). In the present model, the tar and gas species released by the solid surrogate and their further decomposition reactions are of special interest. Therefore, during the mechanism reduction, the speciation of each tar species and small hydrocarbons, directly released by the surrogate species, are compared against the detailed scheme and their corresponding reference scheme within each reduction step. If the removal of a certain species introduces a significant deviation from the detailed scheme, it is reintroduced. Additionally, the NO formation pathways are reviewed in every reduction step and validated against the literature measurements. The final scheme consists of 188 species and 3207 reactions and is described in the following. Pressure-dependent reactions (PLOG) are set to their reaction rates at atmospheric pressure as a result of the targeted application.

The biomass mechanism by Ranzi et al. includes successive decomposition reactions of the released tar and gas species and their combustion reactions. It has pathways for typically formed species during solid fuel combustion, such as the previously discussed species released by the heterogeneous reaction model. Furthermore, known important intermediate species are included, e.g., furan (C4H4O). Details can be

Figure 7: TG experimental curves for (a) birch and spruce at 10 K/min by SINTEF, (b) newspaper (NP) and its blend with PVC (50 wt% each) at 10 K/min by SINTEF, (c) juice carton (JC) and milk carton (MC) at 10 K/min by SINTEF, (d) cotton fibers and cotton sweater at 10 K/min by SINTEF, (e) oil shale (OS), MSW, and their mixture (50 wt% each) at 20 K/min by Fan et al., and (f) paper sludge (PS), MSW, and their blend (50 wt% each) at 20 K/min by Fang et al. Model predictions show the solid mass loss of the corresponding initialized surrogate mixtures over the temperature range of 500–1000 K. The surrogate compositions are given in Table 7.

## Page 12

Table 8. Included Mechanism and Selected Sub-models for the Gas-Phase Mechanism

| reference | included species subset | description |
|-----------|------------------------|-------------|
| Ranzi et al.22 | full mechanism | oxidation of tar species and small hydrocarbons |
| Glarborg et al.39 | NH₃ subset | NO and NO precursor chemistry |
|           | amine subset | |
|           | cyanide subset | |
|           | CH₃CN subset | |
|           | nitro and nitroso | |
|           | hydrocarbon subset | |
|           | amino hydrocarbon subset | |
| Alzueta et al.48 | pyridine subset | oxidation of pyridine and formation of NO precursors |
| Wu et al.49 | pyrrole subset | oxidation of pyrrole and formation of NO precursors |
| Pelucchi et al.69 | chlorine subset | chlorine gas-phase chemistry |
| Roesler et al.34 | reactions for NO/HCl coupling | chlorine NO chemistry |
| Glarborg and Marshall30 | CO/S₂ subset | sulfur gas-phase chemistry |
|           | S subset, including H₂S | |
| Glarborg et al.36 | reactions for SOₓ-NOₓ interactions | sulfur NO chemistry |

found in the works by Ranzi and co-workers.21,76 During the mechanism compilation, the performance of this mechanism is ensured in terms of the good prediction of ignition delay times (Figure 8) and speciation of small hydrocarbons for tar decomposition (Figure 9). In Figure 9b, a deviation of formed C₂H₂ between the reference mechanisms and the newly compiled scheme can be seen. This deviation results because of the introduction of the pyridine and pyrrole mechanisms (discussed in the following) and their interaction, e.g., in the acrylonitrile (CH₂CHCN) and acrylonitril (CHCHCN) subsets.48,49

The mechanism is extended to account for NOₓ precursors as well as the formation and transformation of NOₓ. Several subsets from the mechanism by Glarborg et al.39 are introduced. This mechanism is selected because it targets the modeling of nitrogen chemistry in combustion and can be considered state-of-the-art. All included subsets are listed in Table 8. The introduction of the subsets enables the fuel NOₓ prediction from HCN and NH₃ and the interaction of nitrogen species with the hydrocarbon chemistry. Nitrogen-containing hydrocarbons with two C atoms or less, C₂₅H₄Nₓ, are covered by this scheme. The NO formation of the reference mechanism and the developed reaction schemes from N₂O and NNH (Figure 10a), from HCN (Figure 10b), and from NH₃ (Figure 10c) align well. The thermal NOₓ and prompt NOₓ predictions are shown in panels d and e of Figure 10. The thermal NOₓ prediction reproduces well the reference mechanism and the experiment. However, prompt NOₓ is underpredicted. The CH₄ chemistry and the radical pool differ between the mechanisms because the reactions by Ranzi et al.22 are adopted for this work. Given the small absolute values of the experiment and the little contribution to

(a) IDT of different CH₄ / H₂ mixtures in O₂/AR at Φ=0.5, 20 atm by Zhang et al.70

(b) IDT of C₂H₂ for varying Φ in O₂/AR at 1.18 to 1.21 bar by Eiteneer et al.71

(c) IDT of C₂H₄ for varying Φ in O₂/AR at 1.17 bar by Mathieu et al.72

(d) IDT of a H₂/Cl₂ mixture in air at Φ=0.3 by Lifshitz and Schechner.73

Figure 8. Ignition delay time prediction of the developed reaction scheme versus experiments and reference reaction mechanisms.70-73

## Page 13

(a) \(C_2H_4\) and \(C_2H_6\) formation from \(CH_4\) at \(\Phi = 0.1\) and 1 atm in a \(N_2\) atmosphere by Dagaut et al.74

(b) \(CH_4\) and \(C_2H_2\) formation from 1700 ppm \(C_2H_4\) at \(\Phi = 0.5\) and 1 atm in a \(N_2\) atmosphere by Cong et al.75

(c) Decomposition of \(C_6H_6\) at \(\Phi = 0.1\) and 1 atm in a \(N_2\) atmosphere.

(d) Decomposition of \(C_{11}H_{12}O_4\) at \(\Phi = 0.1\) and 1 atm in a \(N_2\) atmosphere.

(e) Formation of \(CH_4\), \(H_2\) and \(CH_2HO\) by \(I-C_5H_{10}\) at \(\Phi = 0.1\) and 1 atm in a \(N_2\) atmosphere.

(f) Formation of \(CH_4\), \(H_2\) and \(CH_2O\) by \(C_9H_{10}O_2\) at \(\Phi = 0.1\) and 1 atm in a \(N_2\) atmosphere.

Figure 9. Speciation of small hydrocarbons and selected \(>C_5\) species compared to the reference mechanism by Ranzi et al.22 Selected are two species released from the plastic surrogates (\(C_6H_6\) and \(I-C_5H_{10}\)) and two from the biomass model (\(C_{11}H_{12}O_4\) and \(C_9H_{10}O_2\)).74,75

NO formation from the prompt \(NO_x\) mechanism in waste combustion, the prediction is considered acceptable here. Further, the predicted NO reduction under selective non-catalytic reduction (SNCR) conditions for thermal \(deNO_x\) rapere \(NO_x\) and \(NO_x\) out is investigated. Small deviations between the mechanism by Glarborg et al.39 and the presented scheme are visible, caused by a different radical pool. However, the general agreement and comparison to the experiments align well.

To model the thermal breakup of pyrrole and pyridine, reactions for their initiation and H abstraction reactions as well as reactions for \(C_3-C_5H_xN_x\) species and their interaction with other gas-phase species are needed within the model. Therefore, the pyridine decomposition by Alzueta et al.48 and additional pathways for pyridine decomposition and the pyrrole subset by Wu et al.49 are added. The HCN formation under pyrolysis conditions by the two molecules is shown in Figure 11. The HCN formation prediction results from the pyrrole and pyridine subset in the combination of reactions

## Page 14

(a) NO and \(\mathrm{N}_2\mathrm{O}\) formation in a mixture of 17.4mol% CO, 82mol% air, 0.69-0.25mol% \(\mathrm{H}_2\) (decreasing with increasing temperature) at 1 atm by Steele et al. \(^{77}\)

(b) NO formation from HCN in a mixture of 337 ppm HCN, 2.6mol% \(\mathrm{O}_2\), 3.1mol% \(\mathrm{H}_2\mathrm{O}\) in \(\mathrm{N}_2\) at 1 atm by Glarborg et al. \(^{78}\)

(c) NO formation from \(\mathrm{NH}_3\) in an stoichiometric mixture of 2513 ppm \(\mathrm{CH}_4\), 468 ppm \(\mathrm{NH}_3\) and 5040 ppm \(\mathrm{O}_2\) in \(\mathrm{N}_2\) atmosphere by Mendiara et al. \(^{79}\)

(d) Thermal NO formation in a mixture of 2mol% \(\mathrm{H}_2\), 6mol% \(\mathrm{O}_2\) and 92mol% \(\mathrm{N}_2\) at 2560 K and 2 bar by Bowman et al. \(^{80}\)

(e) Prompt NO formation in \(\mathrm{CH}_4\)/air mixtures at 1 atm by Bartok et al. \(^{81}\)

(f) SNCR conditions at 1 atm with \(\mathrm{NH}_3\) (Thermal \(\mathrm{DeNO}_x\)) by Duo et al. \(^{82}\) with cyanuric acid (RapeReNO\(_x\)) by Caton et al. \(^{83}\) and with urea (\(\mathrm{NO}_x\mathrm{Out}\)) by Alzueta et al. \(^{84}\)

from the model by Glarborg et al., \(^{39}\) which shows that the schemes link well together.

The model by Pelucchi et al. \(^{69}\) that accounts for the high-temperature chemistry of HCl and \(\mathrm{Cl}_2\) is selected to predict further interaction with the gas phase of released HCl from PVC. This scheme accounts for the interaction of chlorine with \(\mathrm{OH}\), \(\mathrm{O}\), and \(\mathrm{H}\) radicals, affecting the oxidation and reduction of the gas species and combustion products (CO and \(\mathrm{CO}_2\)). Furthermore, the subset for \(\mathrm{NO/HCl}\) coupling by

## Page 15

Figure 11. Predicted HCN formation by pyridine and pyrrole in argon at 1 atm against the model by Wu et al. and experiments by Zhao et al.  

Roesler et al. is added to link \(\mathrm{NO}_x\) and chlorine chemistry directly.  

\[\mathrm{NOCl} + \mathrm{Cl} = \mathrm{NO} + \mathrm{Cl}_2 \quad (31)\]  

\[\mathrm{NOCl} + \mathrm{H} = \mathrm{NO} + \mathrm{HCl} \quad (32)\]  

\[\mathrm{NOCl} + \mathrm{O} = \mathrm{ClO} + \mathrm{NO} \quad (33)\]  

\[\mathrm{ClO} + \mathrm{NO} = \mathrm{NO}_2 + \mathrm{Cl} \quad (34)\]  

\[\mathrm{HNO} + \mathrm{Cl} = \mathrm{HCl} + \mathrm{NO} \quad (35)\]  

\[\mathrm{HONO} + \mathrm{Cl} = \mathrm{HCl} + \mathrm{NO}_2 \quad (36)\]  

The model prediction of the CO reduction with the presence of HCl and the synergic impact of NO and HCl on its reduction are shown in Figure 12. For both experiments, the impact on CO chemistry by chlorine species is kept by the model.  

Likewise, reactions for the sulfur-containing gas species released by inorganics are implemented. The main sulfur mechanism is taken from Glarborg and Marshall, which is extended by \(\mathrm{SO}_x\) and \(\mathrm{NO}_x\) interaction reactions by Glarborg et al.  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (37)\]  

\[\mathrm{SO}_2 + \mathrm{NO}_2 = \mathrm{SO}_3 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{NO} \quad (38)\]  

\[\mathrm{SO} + \mathrm{NO}_2 = \mathrm{SO}_2 + \mathrm{

## Page 16

model and the measurements in terms of absolute numbers and range along the fuel bed.

The release of sulfur species is shown in Figure 16. From the experiment, the concentrations of sulfur and \( \text{SO}_2 \) are available. In the simulation, \( \text{SO}_2 \) is overpredicted because released \( \text{H}_2\text{S} \) and \( \text{COS} \) undergo further decomposition and oxidation, which result in \( \text{SO}_2 \) formation. However, in comparison to total released sulfur, the model prediction agrees in both magnitude and range of sulfur species.

The HCl release predicted using MSW1 and MSW3 are shown in Figure 17. The fuel bed range over which HCl is released is reproduced for both surrogates; however, the

Figure 15. Validation of the model prediction of released NO and \( \text{NO}_x \) precursors against measurements and an empirical model from the literature.

Figure 13. Model validation for the oxidation of \( \text{COS} \) and \( \text{CO} \) in the presence of \( \text{SO}_2 \) and \( \text{NO}_{2}^{29,87} \)

Figure 14. Illustration of the model approach for the fuel bed simulations.

Figure 15. Validation of the model prediction of released NO and \( \text{NO}_x \) precursors against measurements and an empirical model from the literature.

model and the measurements in terms of absolute numbers and range along the fuel bed.

The release of sulfur species is shown in Figure 16. From the experiment, the concentrations of sulfur and \( \text{SO}_2 \) are available. In the simulation, \( \text{SO}_2 \) is overpredicted because released \( \text{H}_2\text{S} \) and \( \text{COS} \) undergo further decomposition and oxidation, which result in \( \text{SO}_2 \) formation. However, in comparison to total released sulfur, the model prediction agrees in both magnitude and range of sulfur species.

The HCl release predicted using MSW1 and MSW3 are shown in Figure 17. The fuel bed range over which HCl is released is reproduced for both surrogates; however, the

## Page 17

Figure 16. Validation of the predicted release of sulfur-containing species against measurements of SO₂ and sulfur by Bojer et al.7

Figure 17. Validation of the predicted release of HCl against measurements by Bojer et al.7 for two different surrogates listed in Table 7.

absolute amount differs significantly. MSW1 has a high amount of PVC (20.6 wt %), whereas the amount of PVC in MSW3 is 1.2 wt %. This difference in the surrogate composition correlates directly to the released amount of HCl. Hence, for MSW1, HCl released is overpredicted but well-predicted for MSW3.

In summary, the developed reaction model and the fuel bed model can plausibly predict the release of emissions and their precursors. This prediction is sensitive to the used surrogate and, thus, the elementary composition of the waste mixture.

4. COMMENT ON LIMITATIONS AND POTENTIAL OF THE SURROGATE MODEL

As previously mentioned, the solid-phase description is based on single- and multi-step reactions that are of a global character. Particularly, the complex decomposition behavior of PE, PP, PS, and PA is simplified using a one-step reaction using experimentally obtained apparent reaction rates. Those experimentally obtained global reaction rates do not include the devolatilization only. They include all fundamental steps from the change within the melt, e.g., radical formation and changes in the molecular structure and morphology, and the release of large species (with carbon chains of >10 molecules). Further, the composition of the plastic species (eqs 9–12 and 22–25) are formulated to represent the typical range of released tar and gas as well as the solid residue. In devolatilization equations, the ratio is fixed, while in experiments, the ratio of these fractions and the included species vary. The variations are small compared to the biomass surrogate species and PVC that decompose over a significantly larger temperature range. It is assumed here to be negligible in the context of a surrogate model. In experiments, hundreds of different gas species can be measured during the thermal conversion of biomass, plastics, and waste mixtures. This variety cannot be reflected in a mathematical description for the simulations of engineering applications. Therefore, the released gas species have to be considered representative, and it has to be noted that this is not a fundamental description of a waste mixture. For example, chlorine is released from PVC in the model, while in WtE plants, e.g., food waste includes table salt (NaCl) that contributes to chlorine release. The origin of chlorine is not reflected in the model, while the overall released amount into the free board of a WtE can still be correctly represented by the model. The released gases of solid fuel combustion include tar species with large carbon chains of \(C_{10}\) and larger. Their general combustion behavior is modeled using smaller tar species with well-established reaction kinetics. This approach is indeed one of the fundamental assumptions of the concept of reference fuels, again, referring to liquid fuels, e.g., as complex diesel fuels represented by \(n\)-heptane, and the reference fuel for the octane number estimation is a blend of \(n\)-heptane and iso-octane, even though those fuels include species with \(>C_{20}\) and aromatic species. In summary, a surrogate model aims to represent the key characteristic of a combustion process, while some (also fundamental phenomena) are not included in the model.

On the other side, using a surrogate model enables the formulation of a representative waste mixture for numerical investigations of a fuel that varies day by day and even hour by hour. Consequently, waste fuels are not as clearly specified as certain wood types, coal from a particular mine, or even transportation fuels. In comparison to the state-of-the-art practice to determine apparent kinetics for whole MSW mixtures or their fractions, a surrogate model overcomes the limitation of descriptive characteristics and moves toward a predictive description. Such models improve both the solid-phase description and the representation of tar species and emission precursors in the gas phase. As demonstrated in the Application section, the model can predict the release of key species compared to experiments and empirical models. In future work, the introduced model assumptions should be further validated using additional data from different waste incineration plants. The model should also be improved regarding the representative tar species, e.g., using caprolactam for the devolatilization of PA and the development of corresponding gas-phase chemistry.

In liquid fuel combustion, surrogates have been successfully used to represent liquid fuels for investigations such as the complex soot formation but also to generate reference fuels for experiments and engineering applications. With regard to waste management, different wastes may be mixed before burned in a WtE plant. In future work, the presented model should be used to study the effect of such mixing, aiming to optimize pollutant formation and thermal efficiency. In this way, the plant operation at predefined and optimum conditions could be maintained. Furthermore, the knowledge of changing waste fractions and their tendency to form emissions could be used for the control system to react faster to chaining emission formation.

5. CONCLUSION

A comprehensive kinetic model for the devolatilization of MSW is developed. The proposed model describes the MSW

## Page 18

solid fuel by the use of surrogate species, which include biomass species (cellulose, hemicellulose, and lignin species), protein, inorganic components that release \(\text{CO}_2\), nitrogen species (\(\text{NH}_3\) and \(\text{NO}\)), sulfur species (\(\text{SO}_2\), \(\text{H}_2\text{S}\), and \(\text{COS}\)), plastic species (PE, PS, PP, PA, and PVC), metallastics, and char. A method for the surrogate formulation is presented and validated against TG measurements. A gas-phase mechanism for biomass is extended to account for fuel \(\text{NO}_x\) pathways, the combustion of pyrrole and pyridine as pyrolysis products of PA, and sulfur and chlorine combustion, which are pyrolysis products of PVC and inorganic species.

The formulation of the surrogate blend is based on the combination of a single surrogate species using a linear least squares fit. The mixture is fit to the elementary composition of UCA measurements of the analyzed solid fuel and its lower heating value. A good representation of the UCA guarantees a similar heat release in the model compared to the modeled application and a comparable amount of elements and their containing species that form gaseous emissions (N, S, and Cl).

The proposed heterogeneous reaction model can predict the weight loss of TG measurements for waste fractions, such as wood, textile, paper, and plastics, as well as different MSW mixtures. The developed gas-phase mechanism includes the description of tar and gas combustion, fuel \(\text{NO}_x\) precursors (HCN and \(\text{NH}_3\)), cyclic nitrogen hydrocarbons, and sulfur and chlorine interactions. All targeted \(\text{NO}_x\) formation and reduction pathways as well as operating conditions can be reproduced by the model. The developed reaction mechanism is applied in a reactor network model to simulate waste combustion in a grate-fired furnace. It shows good agreement with experiments and empirical devolatilization models.

Future work will address the validation toward varying operating conditions, such as primary air supply, flue gas recirculating, and temperatures. Furthermore, the model will be used to predict emissions in the free board of WtE plants, and critical kinetic pathways for the emission formation and reduction will be identified. On the basis of this analysis, the model will be used to develop measures for minimal fuel \(\text{NO}_x\) formation in grate-fired plants.

### ASSOCIATED CONTENT

#### Supporting Information

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acs.energyfuels.0c03485.

- Waste surrogate heterogeneous reactions (TXT)
- Waste surrogate gas-phase mechanism (TXT)
- Waste surrogate gas-phase thermodynamics (TXT)
- Waste surrogate gas-phase transportation (TXT)

### AUTHOR INFORMATION

**Corresponding Author**

Corinna Netzer – Department of Energy and Process Engineering, Norwegian University of Science and Technology, 7491 Trondheim, Norway; \(\circledcirc\) orcid.org/0000-0002-4445-7243; Email: corinna.netzer@ntnu.no

**Authors**

Tian Li – Department of Energy and Process Engineering, Norwegian University of Science and Technology, 7491 Trondheim, Norway; RISE Fire Research, 7092 Tiller, Norway; \(\circledcirc\) orcid.org/0000-0002-4248-8396

**Terese Lovas – Department of Energy and Process Engineering, Norwegian University of Science and Technology, 7491 Trondheim, Norway**

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.energyfuels.0c03485

**Notes**

The authors declare no competing financial interest.

### ACKNOWLEDGMENTS

The authors acknowledge the financial support by the Knowledge-Building Project GrateCFD (267957), funded by Statkraft Varme AS, EGE Oslo, Vattenfall AB, Hitachi Zosen Inova AG, Returkraft AS, and LOGE AB, together with the Research Council of Norway through the ENERGIx Program. UNINET Sigma2 and NTNU HPC Group provided high-performance computational resources.

### REFERENCES

1. Kaza, S.; Yao, L.; Bhada-Tata, P.; Woerden, F. V. What a Waste 2.0—A Global Snapshot of Solid Waste Management to 2050; World Bank Publications: Washington, D.C., 2018.
2. Lu, J.-W.; Zhang, S.; Hai, J.; Lei, M. Status and perspectives of municipal solid waste incineration in China: A comparison with developed regions. Waste Manage. 2017, 69, 170–186.
3. European Environmental Agency. Annual Report 2009 and Environmental Statement 2010; European Environmental Agency: Copenhagen, Denmark, 2010.
4. Bogner, J.; Pipatti, R.; Hashimoto, S.; Diaz, C.; Mareckova, K.; Diaz, L.; Kjeldsen, P.; Monni, S.; Faaij, A.; Gao, Q.; Zhang, T.; Abdelrafie Ahmed, M.; Sutamihardja, R. T. M.; Gregory, R. Mitigation of global greenhouse gas emissions from waste: Conclusions and strategies from the Intergovernmental Panel on Climate Change (IPCC) Fourth Assessment Report. Working Group III (Mitigation). Waste Manage. Res. 2008, 26 (1), 11–32.
5. Garlborg, P.; Jensen, A.; Johnsson, J. Fuel nitrogen conversion in solid fuel fired systems. Prog. Energy Combust. Sci. 2003, 29, 89–113.
6. Jepsen, M. S.; Jensen, P. A.; Clausen, S.; Fateev, A.; Garlborg, P.; Norman, T. Measurements of the \(\text{NO}_x\) precursors and major species concentrations above the grate at a waste-to-energy plant. Fuel 2018, 222, 475–484.
7. Bojer, M.; Jensen, P.; Dam-Johansen, K.; Madsen, O.; Lundtorp, K. Release of Corrosive Species above the Grate in a Waste Boiler and the Implication for Improved Electrical Efficiency. Energy Fuels 2010, 24, 5696–5707.
8. Razmjoo, N.; Sefidari, H.; Strand, M. Measurements of temperature and gas composition within the burning bed of wet woody residues in a 4 MW moving grate boiler. Fuel Process. Technol. 2016, 152, 438–445.
9. Jell, S.; von Raven, R.; Spliethoff, H. Untersuchung der Stickoxidminderung in der thermischen Müllverwertung. Proceedings of 29th Deutscher Flammentag, German Section of the Combustion Institute; Ruhr-Universität Bochum, Bochum, Germany, Sept 17–18, 2019; Paper IKV06.
10. Frank, A.; Castaldi, M. CFD analysis of municipal solid waste combustion using detailed chemical kinetic modelling. Waste Manage. Res. 2014, 32, 745–754.
11. Chhabra, V.; Shastri, Y.; Bhattacharya, S. Kinetics of Pyrolysis of Mixed Municipal Solid Waste-A Review. Procedia Environ. Sci. 2016, 35, 513–527.
12. Šorum, L.; Grönli, M.; Hustad, J. Pyrolysis characteristics and kinetics of municipal solid wastes. Fuel 2001, 80, 1217–1227.
13. Zheng, J.; Jin, Y. Q.; Chi, Y.; Wen, J. M. g; Jiang, X. G.; Ni, M. J. Pyrolysis characteristics of organic components of municipal solid waste at high heating rates. Waste Manage. 2009, 29, 1089–1094.

## Page 19

(14) Singh, S.; Wu, C.; Williams, P. T. Pyrolysis of waste materials using TGA-MS and TGA-FTIR as complementary characterisation techniques. J. Anal. Appl. Pyrolysis 2012, 94, 99–107.  
(15) SINTEF Energy Research. Characterisation of MSW for Combustion Systems; SINTEF Energy Research: Trondheim, Norway, 2001; Technical Report STF-TR-A-5395.  
(16) Grammelis, P.; Basinas, P.; Malliopoulou, A.; Sakellaropoulos, G. Pyrolysis kinetics and combustion characteristics of waste recovered fuels. Fuel 2009, 88, 195–205.  
(17) Fan, Y.; Yu, Z.; Fang, S.; Lin, Y.; Lin, Y.; Liao, Y.; Ma, X. Investigation on the co-combustion of oil shale and municipal solid waste by using thermogravimetric analysis. Energy Convers. Manage. 2016, 117, 367–374.  
(18) Fang, S.; Yu, Z.; Lin, Y.; Hu, S.; Liao, Y.; Ma, X. Thermogravimetric analysis of the co-pyrolysis of paper sludge and municipal solid waste. Energy Convers. Manage. 2015, 101, 626–631.  
(19) Font, R.; Marcilla, A.; García, A.; Caballero, J.; Conesa, J. Kinetic models for the thermal degradation of heterogeneous materials. J. Anal. Appl. Pyrolysis 1995, 32, 29–39.  
(20) Seo, M. W.; Kim, S. D.; Lee, S. H.; Lee, J. G. Pyrolysis characteristics of coal and RDF blends in non-isothermal and isothermal conditions. J. Anal. Appl. Pyrolysis 2010, 88, 160–167.  
(21) Ranzi, E.; Cuoci, A.; Faravelli, T.; Frassoldati, A.; Migliavacca, G.; Pierucci, S.; Sommariva, S. Chemical Kinetics of Biomass Pyrolysis. Energy Fuels 2008, 22, 4292–4300.  
(22) Ranzi, E.; Pierucci, S.; Aliprandi, P.; Stringa, S. Comprehensive and Detailed Kinetic Model of a Traveling Grate Combustor of Biomass. Energy Fuels 2011, 25, 4195–4205.  
(23) Debiagi, P.; Pecchi, C.; Gentile, G.; Frassoldati, A.; Cuoci, A.; Faravelli, T.; Ranzi, E. Extractives Extend the Applicability of Multistep Kinetic Scheme of Biomass Pyrolysis. Energy Fuels 2015, 29, 6544–6555.  
(24) Anca-Couce, A.; Mehrabian, R.; Scharler, R.; Obernberger, I. Kinetic scheme of biomass pyrolysis considering secondary charring reactions. Energy Convers. Manage. 2014, 87, 687–696.  
(25) Anca-Couce, A. Reaction mechanisms and multi-scale modelling of lignocellulosic biomass pyrolysis. Prog. Energy Combust. Sci. 2016, 53, 41–79.  
(26) Debiagi, P. E. A.; Trinchera, M.; Frassoldati, A.; Faravelli, T.; Vinu, R.; Ranzi, E. Algae characterization and multistep pyrolysis mechanism. J. Anal. Appl. Pyrolysis 2017, 128, 423–436.  
(27) Zindarčič, A.; Seljak, T.; Katrašnik, T. Surrogate model for improved simulations of small-scale sludge incineration plants. Fuel 2020, 280, 118422.  
(28) Mehrabian, R.; Shiehnejadhesar, A.; Scharler, R.; Obernberger, I. Multi-physics modelling of packed bed biomass combustion. Fuel 2014, 122, 164–178.  
(29) Dagaut, P.; Lecomte, F.; Mieritz, J.; Glarborg, P. Experimental and kinetic modeling study of the effect of NO and SO₂ on the oxidation of CO-H₂ mixtures. Int. J. Chem. Kinet. 2003, 35, 564–575.  
(30) Glarborg, P.; Marshall, P. Oxidation of Reduced Sulfur Species: Carbonyl Sulfide. Int. J. Chem. Kinet. 2013, 45, 429–439.  
(31) Chang, W.; Karra, S.; Senkan, S. A computational study of chlorine inhibition of CO flames. Combust. Flame 1987, 69, 113–122.  
(32) Björkman, E.; Strömberg, B. Release of Chlorine from Biomass at Pyrolysis and Gasification Conditions. Energy Fuels 1997, 11, 1026–1032.  
(33) Wei, X.; Han, X.; Schnell, U.; Maier, J.; Wörner, H.; Hein, K. R. G. The Effect of HCl and SO₂ on NOₓ Formation in Coal Flames. Energy Fuels 2003, 17, 1392–1398.  
(34) Roesler, J. F.; Yetter, R. A.; Dryer, F. L. Kinetic interactions of CO, NOₓ and HCl emissions in postcombustion gases. Combust. Flame 1995, 100, 495–504.  
(35) Zhao, J.; Wei, X.; Li, T.; Li, S. Effect of HCl and CO on nitrogen oxide formation mechanisms within the temperature window of SNCR. Fuel 2020, 267, 117231.  
(36) Glarborg, P.; Kubel, D.; Dam-Johansen, K.; Chiang, H.-M.; Bozzelli, J. W. Impact of SO₂ and NO on CO oxidation under post-flame conditions. Int. J. Chem. Kinet. 1996, 28, 773–790.  
(37) Malte, P.; Pratt, D. Measurement of atomic oxygen and nitrogen oxides in jet-stirred combustion. Symp. (Int.) Combust., [Proc.] 1975, 15, 1061–1070.  
(38) Miller, J. A.; Bowman, C. T. Mechanism and modeling of nitrogen chemistry in combustion. Prog. Energy Combust. Sci. 1989, 15, 287–338.  
(39) Glarborg, P.; Miller, J. A.; Ruscic, B.; Klippenstein, S. J. Modeling nitrogen chemistry in combustion. Prog. Energy Combust. Sci. 2018, 67, 31–68.  
(40) Li, T.; Skreiberg; Lovås, T.; Glarborg, P. Skeletal mechanisms for prediction of NOₓ emission in solid fuel combustion. Fuel 2019, 254, 115569.  
(41) Shrestha, K. P.; Eckart, S.; Elbaz, A. M.; Giri, B. R.; Fritsche, C.; Seidel, L.; Roberts, W. L.; Krause, H.; Mauss, F. A comprehensive kinetic model for dimethyl ether and dimethoxymethane oxidation and NOₓ interaction utilizing experimental laminar flame speed measurements at elevated pressure and temperature. Combust. Flame 2020, 218, 57–74.  
(42) Faravelli, T.; Bozzano, G.; Colombo, M.; Ranzi, E.; Dente, M. Kinetic modeling of the thermal degradation of polyethylene and polystyrene mixtures. J. Anal. Appl. Pyrolysis 2003, 70, 761–777.  
(43) Frassoldati, A.; Faravelli, T.; Ranzi, E. Kinetic modeling of the interactions between NO and hydrocarbons at high temperature. Combust. Flame 2003, 135, 97–112.  
(44) Cuoci, A.; Frassoldati, A.; Faravelli, T.; Ranzi, E. Formation of soot and nitrogen oxides in unsteady counterflow diffusion flames. Combust. Flame 2009, 156, 2010–2022.  
(45) Baawain, M.; Al-Mamun, A.; Omidvarborna, H.; Al-Amri, W. Ultimate composition analysis of municipal solid waste in Muscat. J. Cleaner Prod. 2017, 148, 355–362.  
(46) Wu, C.-H.; Chang, C.-Y.; Hor, J.-L.; Shih, S.-M.; Chen, L.-W.; Chang, F.-W. On the thermal treatment of plastic mixtures of MSW: Pyrolysis kinetics. Waste Manage. 1993, 13, 221–235.  
(47) Herrera, M.; Matuschek, G.; Kettrup, A. Main products and kinetics of the thermal degradation of polyamides. Chemosphere 2001, 42,

## Page 20

(58) Zhou, Q.; Hu, H.; Liu, Q.; Zhu, S.; Zhao, R. Effect of Atmosphere on Evolution of Sulfur-Containing Gases during Coal Pyrolysis. Energy Fuels 2005, 19, 892–897.  
(59) Mehl, M.; Marongiu, A.; Faravelli, T.; Bozzano, G.; Dente, M.; Ranzi, E. A kinetic modeling study of the thermal degradation of halogenated polymers. J. Anal. Appl. Pyrolysis 2004, 72, 253–272.  
(60) Faravelli, T.; Pinciroli, M.; Pisano, F.; Bozzano, G.; Dente, M.; Ranzi, E. Thermal degradation of polystyrene. J. Anal. Appl. Pyrolysis 2001, 60, 103–121.  
(61) Marongiu, A.; Faravelli, T.; Bozzano, G.; Dente, M.; Ranzi, E. Thermal degradation of poly(vinyl chloride). J. Anal. Appl. Pyrolysis 2003, 70, 519–553.  
(62) López, A.; de Marco, I.; Caballero, B.; Laresgoiti, M.; Adrados, A. Influence of time and temperature on pyrolysis of plastic wastes in a semi-batch reactor. Chem. Eng. J. 2011, 173, 62–71.  
(63) Anuar Sharuddin, S. D.; Abnisa, F.; Wan Daud, W. M. A.; Aroua, M. K. A review on pyrolysis of plastic wastes. Energy Convers. Manage. 2016, 115, 308–326.  
(64) Michal, J.; Mitera, J.; Kubat, J. Major Pyrolysis and Thermovidative Products from Certain Polyamides. Fire Mater. 1981, 5, 1–5.  
(65) Bockhorn, H.; Donner, S.; Gernsbeck, M.; Hornung, A.; Hornung, U. Pyrolysis of polyamide 6 under catalytic conditions and its application to reutilization of carpets. J. Anal. Appl. Pyrolysis 2001, 58–59, 79–94.  
(66) Anthony, G. M. Kinetic and chemical studies of polymer cross-linking using thermal gravimetry and hyphenated methods. Degradation of polyvinylchloride. Polym. Degrad. Stab. 1999, 64, 353–357.  
(67) Cuoci, A.; Faravelli, T.; Frassoldati, A.; Granata, S.; Migliavacca, G.; Pierucci, S.; Ranzi, E.; Sommariva, S. A General Mathematical Model of Biomass Devolatilization. Note 2. Detailed Kinetics of Volatile Species. Proceedings of the 30th Meeting on Combustion, Italian Section of the Combustion Institute; Ischia, Italy, June 20–22, 2007.  
(68) FEC Consultants. Forestry Waste Firing of Industrial Boilers; FEC Consultants: Oldham, U.K., 1990; ETSU-B-1178.  
(69) Pelucchi, M.; Frassoldati, A.; Faravelli, T.; Ruscic, B.; Glarborg, P. High-temperature chemistry of HCl and Cl2. Combust. Flame 2015, 162, 2693–2704.  
(70) Zhang, Y.; Huang, Z.; Wei, L.; Zhang, J.; Law, C. Experimental and modeling study on ignition delays of lean mixtures of methane, hydrogen, oxygen, and argon at elevated pressures. Combust. Flame 2012, 159, 918–931.  
(71) Eiteneer, B.; Frenklach, M. Experimental and modeling study of shock-tube oxidation of acetylene. Int. J. Chem. Kinet. 2003, 35, 391–414.  
(72) Mathieu, O.; Goulier, J.; Gourmel, F.; Mannan, M.; Chaumeix, N.; Petersen, E. Experimental study of the effect of CF3I addition on the ignition delay time and laminar flame speed of methane, ethylene, and propane. Proc. Combust. Inst. 2015, 35, 2731–2739.  
(73) Lifshitz, A.; Schechner, P. The mechanism of the H2 + Cl2 reaction: Ignition behind reflected shocks. Int. J. Chem. Kinet. 1975, 7, 125–142.  
(74) Dagaut, P.; Boettner, J.; Cathonnet, M. Methane Oxidation: Experimental and Kinetic Modeling Study. Combust. Sci. Technol. 1991, 77, 127–148.  
(75) Cong, T.; Bedjanian, E.; Dagaut, P. Oxidation of Ethylene and Propene in the Presence of CO2 and H2O: Experimental and Detailed Kinetic Modeling Study. Combust. Sci. Technol. 2010, 182, 333–349.  
(76) Ranzi, E.; Dente, M.; Goldaniga, A.; Bozzano, G.; Faravelli, T. Lumping procedures in detailed kinetic modeling of gasification, pyrolysis, partial oxidation and combustion of hydrocarbon mixtures. Prog. Energy Combust. Sci. 2001, 27, 99–139.  
(77) Steele, R. C.; Malte, P. C.; Nicol, D. G.; Kramlich, J. C. NOx and N2O in lean-premixed jet-stirred flames. Combust. Flame 1995, 100, 440–449.  

(78) Glarborg, P.; Miller, J. A. Mechanism and modeling of hydrogen cyanide oxidation in a flow reactor. Combust. Flame 1994, 99, 475–483.  
(79) Mendiara, T.; Glarborg, P. Ammonia chemistry in oxy-fuel combustion of methane. Combust. Flame 2009, 156, 1937–1949.  
(80) Bowman, C. T. Investigation of Nitric Oxide Formation Kinetics in Combustion Processes: The Hydrogen-Oxygen-Nitrogen Reaction. Combust. Sci. Technol. 1971, 3, 37–45.  
(81) Bartok, W.; Engleman, V.; Goldstein, R.; Valle, E. D. Basic kinetic studies and modeling of nitrogen oxide formation in combustion progresses. AIChE Symp. Ser. 1972, 68 (126), 30–38.  
(82) Duo, W. Kinetic studies of the reactions involved in selective non-catalytic reduction of nitric oxide. Ph.D. Thesis, Technical University of Denmark, Kongens Lyngby, Denmark, 1990.  
(83) Caton, J. A.; Siebers, D. L. Comparison of Nitric Oxide Removal by Cyanuric Acid and by Ammonia. Combust. Sci. Technol. 1989, 65, 277–293.  
(84) Alzueta, M. U.; Rojel, H.; Kristensen, P. G.; Glarborg, P.; Dam-Johansen, K. Laboratory Study of the CO/NH3/NO/O2 System: Implications for Hybrid Reburn/SNCR Strategies. Energy Fuels 1997, 11, 716–723.  
(85) Zhao, Q.; Wang, X.; Tan, H.; Si, J.; Niu, Y.; Xu, T. Copyrolysis of Pyridine and Pyrrole as Nitrogenous Compounds Model of Coal. Asian J. Chem. 2010, 22, 6998–7004.  
(86) Roesler, J. F.; Yetter, R. A.; Dryer, F. L. Detailed Kinetic Modeling of Moist CO Oxidation Inhibited by Trace Quantities of HCl. Combust. Sci. Technol. 1992, 85, 1–22.  
(87) Glarborg, P.; Marshall, P. Oxidation of Reduced Sulfur Species: Carbonyl Sulfide. Int. J. Chem. Kinet. 2013, 45, 429–439.

