## Page 1

Design and optimization of poly-generation system for municipal solid waste disposal

Qingyu Lei\textsuperscript{a}, Shuai Zhang\textsuperscript{a}, Yongchao Li\textsuperscript{b}, Xin Ding\textsuperscript{a}, Yuqi Wang\textsuperscript{a}, Lan Zheng\textsuperscript{a}, Le Wu\textsuperscript{a,c, *}

\textsuperscript{a} School of Chemical Engineering, Northwest University, Xi'an, 710069, China
\textsuperscript{b} Shaanxi Environmental Protection Industry Research Institute Co., Ltd, Xi'an, 710026, China
\textsuperscript{c} Shanghai Engineering Research Center of Solid Waste Treatment and Resource Recovery, Shanghai Jiao Tong University, Shanghai, 200240, China

ABSTRACT

Existing disposal methods of MSW are costly and have led to other environmental pollution. A poly-generation system (PGS) integrating the pyrolysis, incineration and anaerobic digestion processes is proposed to lower the treatment cost of MSW by the internal supplies of auxiliary fuel oil, electricity, steam, and hydrogen. A mixed integer nonlinear programming is developed to obtain the optimal feed ratio and achieve the balance between supply and demand of the PGS by minimizing the total annual cost. Electricity balance scenario and gasoline balance scenario are proposed to illustrate the PGS model. The total annual cost of the electricity balance scenario is 95,122.23 CNY/h and the one of the gasoline balance scenario is 15,699.66 CNY/h. Electricity balance scenario shows a larger economic advantage with about 79,710.97 CNY/h due to the relatively lower fuel yield of pyrolysis. Operating cost of the PGS can be reduced by the comparison of subsidy proportion between PGS and traditional incineration treatment. Considering the internal supplies of auxiliary fuel and electricity, PGS is capable to reduce the MSW treatment cost and improve the MSW resource utilization.

1. Introduction

As the economy is booming, and the urbanization is accelerating, a large considerable amount of municipal solid waste (MSW) has been produced (Zhang et al., 2011), hindering the development of society. Since much MSW have been produced, green mountains and clear water are increasingly far away from us, and seriously affecting people's production and lives. As China's economy and urbanization are developing in the environment-friendly and sustainable directions, MSW should be harmlessly treated and fully utilized.

MSW treatment methods primarily consist of sanitary landfill, incineration, and composting (Ding et al., 2021). Landfill method is generally in a land disposal site with filling, bulldozing, compaction, covering and compaction of MSW in accordance with the engineering technical specifications and sanitation requirements (Raga and Cossu, 2018). There are 644 landfill treatment plant in China, and 33.1% of MSW is treated by landfill harmless (NBSC, 2021). Landfill method has been recognized as the simplest and cheapest method for the harmless disposal of MSW, while it still shows several disadvantages (e.g., explosion hazard, vegetation destruction, dust and groundwater pollution). MSW is considered a resource, and it would be wasted if all landfilled (Bjerg et al., 2014). Incineration is to burn MSW in a controlled manner to generate electricity and discharge a smaller amount of less dangerous components. The advantage of incineration is that is can reduce MSW and achieve the harmless utilization of MSW (Islas et al., 2019). Incineration power generation has been extensively adopted by governments. There are 463 incinerators in China, and 62.3% of MSW is treated by incineration (NBSC, 2021). Incineration requires significant investment costs and is capable of producing dioxins, fly ash, and bottom ash (Bakalar et al., 2021). Cai et al. (2022) investigated the formation mechanism of dioxin during the incineration process of mineralized waste and proposed three dioxin reduction methods. Composting technology has the advantages of low energy consumption, low treatment cost and high level of industrialization. Compost is capable of producing ammonia, hydrogen sulfide, pungent odors, and greenhouse gas emissions (Wang et al., 2022). The above conventional MSW disposal methods all have problems of high cost, low efficiency, environmental pollution (Ramachandra et al., 2018), as well as heavy dependence on government subsidies (Sun et al., 2021). The unitary treatment may not be a better way to utilize MSW since it has a relatively complex composition. Accordingly, it is urgent to effectively utilize the resource of MSW and reduce the cost of MSW disposal.

\textsuperscript{*} Corresponding author. School of Chemical Engineering, Northwest University, Xi'an, 710069, China.
E-mail address: lewu@nwu.edu.cn (L. Wu).

https://doi.org/10.1016/j.jclepro.2022.133611
Received 15 February 2022; Received in revised form 29 July 2022; Accepted 9 August 2022
Available online 14 August 2022
0959-6526/© 2022 Elsevier Ltd. All rights reserved.

## Page 2

Novel MSW treatment technologies have been developed (e.g., MSW anaerobic digestion to produce hydrogen and MSW pyrolysis conversion into liquefied bio-fuel) (Sipra et al., 2018). Anaerobic digestion has been considered an ideal method for kitchen waste disposal to prepare hydrogen and methane (Núñez Fernández et al., 2013). Hydrogen exhibits high energy density, and it is renewable and pollution-free (Akobi et al., 2016). Hydrogen is the most ideal substitute for fossil fuels. Solowski et al. (2020) conducted over 200 papers on efficient and environment-friendly processes for the production of hydrogen and methane through anaerobic digestion. Hydrogen production from kitchen waste shows the advantages of repeatability and low production cost, which has aroused wide attention (Yue et al., 2021). Kitchen waste accounts for the largest proportion of MSW. Zhang et al. (2015)'s study showed that co-digestion of food waste and fresh leachate can be anaerobic digestion Pyrolysis is an emerging MSW treatment for decomposing complex organic substances into fragments with solid residues (Zhang et al., 2020). Pyrolysis can be classified as flash pyrolysis, fast pyrolysis, medium speed pyrolysis, slow pyrolysis and microwave assisted pyrolysis in accordance with different temperature ranged and heating rated (Lu et al., 2020). Pyrolysis technology is capable of transforming MSW into bio-oil or bio-char (Chen et al., 2020), and it provides excellent cleanliness and high value clean gas and fuel. Roy and Dutta (2019) summarized the latest progress and technical challenges of plastic pyrolysis process and proposed the economic and environmental feasibility of pyrolysis treatment of plastic waste. The pyrolysis process shows some disadvantages (e.g., complex process, low pyrolysis efficiency, and high cost) (Wan Mahari et al., 2021). The above novel treatment technologies provide new insights into waste treatment plants, whereas there are still problems of high investment cost and high operation cost.

To further reduce the cost of MSW treatment, a poly-generation system (PGS) is proposed in this study, consisting of pyrolysis process for fuel production, incineration process for power generation, as well as anaerobic digestion process for hydrogen production. In the PGS, the pyrolysis process of MSW requires electricity and hydrogen, the incineration process requires auxiliary fuel, while the anaerobic digestion process requires electricity. In the incineration process, the fuel produced by the pyrolysis process can serve as the auxiliary fuel. The electricity generated by the incineration process can be employed in the pyrolysis process and the anaerobic digestion process, while the hydrogen from the anaerobic digestion process is applied to the hydrotreatment (HDT) unit of the pyrolysis process. The PGS may be a potential low-cost waste disposal method through the internal supply of auxiliary fuel, electricity, and hydrogen. However, how to obtain the optimal proportion of MSW feed in the respective sub-process and coordinate the balance relationship of auxiliary fuel, electricity, and hydrogen in the PGS remains unclear. The selection of the optimal pyrolysis technology from fast pyrolysis and catalytic pyrolysis, the optimal incineration technology from fluid bed and grade incinerator, and the optimal separation technology for hydrogen and methane from PSA and membrane should be also discussed.

This study is organized as follows. In Section 2, a method of the PGS for the disposal of MSW is introduced, and the process flow of the respective sub-process is further described. In Section 3, the mathematical model is introduced, and a mixed integer non-linear programming is proposed to design and optimize the PGS and obtain the optimal feed ratio of the respective sub-process and the internal supply of auxiliary fuel, electricity and hydrogen. In Section 4, gasoline balance and electricity balance scenarios are introduced, and then the effects of key parameters on the economic performance of the PGS are discussed by sensitivity analysis. In Section 5, the main research results and prospects for the future research are concluded.

2. Problem statement

Since MSW has the problems of large production and complex composition, high value products (e.g., gasoline, gas, heat, and electricity) can be produced with MSW as raw materials by combining pyrolysis, incineration, and anaerobic digestion technologies in the PGS for fine utilization and high value conversion of MSW. The proposed PGS is capable of converting MSW to economic resources, while converting MSW to energy. A sustainable MSW management system is proposed, which can reduce the cost of MSW treatment and optimize the process of MSW treatment.

Fig. 1 presents the block flow chart of the PGS. It is assumed that MSW has been preliminarily classified into plastic waste, plants waste, clothes waste, and kitchen waste before getting involved in the PGS. All the MSW is involved in the PGS. MSW can be converted into bio-oil, biogas, and bio-char products in the pyrolysis process. Subsequently, the bio-oil is further purified and separated in HDT units to produce gasoline and diesel. The gasoline synthesized through the HDT can serve as the auxiliary fuel for the incineration process, while the extra gasoline and diesel products can be sold as commercial fuels. In the incineration process, MSW is combusted to produce high-temperature flue gas, which is subsequently employed to generate electricity in generator and generate steam in a waste heat boiler. The electricity generated can be exploited to power pyrolysis and anaerobic digestion processes, and the surplus electricity and steam can be considered products. Hydrogen and methane are produced during the anaerobic digestion process, which are subsequently separated in a membrane separator or PSA to obtain pure hydrogen and methane. The separated hydrogen can be applied to the HDT unit of pyrolysis process for gasoline production, and methane can be sold as a product.

It is assumed that the following parameters are known, including operating conditions, utility consumptions, and product yield of the respective sub-process, price of all utilities, all products and MSW subsidy, capital investment of the process in the reference case. On that basis, a MINLP is built to obtain the optimal technology of sub-process, the optimal feed ratio of the respective sub-process, as well as the optimal internal balance of gasoline, electricity and hydrogen of the respective sub-process with the minimized total annual cost (TAC).

3. Mathematical model

3.1. Total annual cost

The minimum TAC is taken as the objective function. The TAC consists of total capital cost, total operating cost, as well as MSW subsidy. It can be calculated by Eq. (1).

\[
TAC = \sum_{i,j} z_{i,j,l} P_{i,j,l}^b - \sum_{i,j} z_{i,j,l} TOC_{i,j,l} - AF \sum_{i,j} z_{i,j,l} TCC_{i,j,l} / \text{AOT}
\]

(1)

TAC represents the PGS total annual cost, in CNY/h; AF denotes annualized factor, \( y^{-1} \). \( P_{i,j,l}^b \) represents government subsidy, CNY/t (MSW). TCC\(_{i,j,l}\) denotes the total capital cost of PGS, in CNY. CNY is the abbreviation of China Yuan. TOC\(_{i,j,l}\) is the PGS total operating cost, in CNY/h; AOT is annual operating time, h/y. \( z_{i,j,l} \) denotes the binary variable, 0 or 1. The subscripts \( i, j \) and \( l \) are the sets of the pyrolysis processes (fast pyrolysis or catalytic pyrolysis), incineration processes (grate incinerators or fluidized bed incinerator) and anaerobic digestion processes (PSA or membrane separation). The superscripts \( b \) denote the MSW subsidies.

The equation as shown below can be used to calculate the annualized factor (Smith, 2016)

\[
AF = t(1 + t)(1 + t)^n / ((1 + t)^n - 1)
\]

(2)

\( t \) indicates the interest rate; \( n \) denotes the number of years.

3.1.1. Capital costs

In this study, the total capital investment is considered to assess the

## Page 3

total cost of production process. In the PGS, the total capital cost comprises the capital costs of pyrolysis, incineration, and anaerobic digestion. It can be calculated by Eq. (3).

\[
\text{TCC}_{i,j,l} = \text{CC}_l^{\text{pv}} + \text{CC}_l^{\text{in}} + \text{CC}_l^{\text{ad}}
\]  

(3)

\(\text{CC}_l^{\text{pv}}\) represents the pyrolysis capital cost, in CNY; \(\text{CC}_l^{\text{in}}\) is the incineration capital cost, in CNY; \(\text{CC}_l^{\text{ad}}\) denotes the anaerobic digestion capital cost, in CNY. The superscripts py, in, ad, denote the pyrolysis process, incineration process, anaerobic digestion process.

3.1.1.1. Pyrolysis process. The capital cost of pyrolysis process primarily covers the investments of pyrolysis and HDT process. The investment in pyrolysis process considers the investment in the fast pyrolysis process or the catalytic pyrolysis process, which is calculated by Eq. (4) (Gebreslassie et al., 2013).

\[
\text{CC}_l^{\text{pv}} = \text{CC}_l^{\text{py.bcap}} \left( \frac{\text{CC}_l^{\text{py.capa}}}{\text{CC}_l^{\text{py.bcap}}} \right)^{0.6}
\]  

(4)

\(\text{CC}_l^{\text{py.bcap}}\) is the pyrolysis process base capital cost, in CNY; \(\text{CC}_l^{\text{py.capa}}\) is the pyrolysis process capacity, in t/h; \(\text{CC}_l^{\text{py.bcap}}\) is the pyrolysis daily processing capacity, in t/h; The superscripts bcap, capa, bapa denote the base capital cost, process capacity, daily processing capacity.

3.1.1.2. Incineration process. The capital investment of incineration process involves MSW combustion process, generator and waste heat boiler. Incineration process investment considers the grate incineration process, or fluidized bed incineration process capital investment. The incineration capital investment can be calculated in accordance with capital cost, process capacity, and daily processing capacity, as expressed in Eq. (5) (Gebreslassie et al., 2013).

\[
\text{CC}_l^{\text{in}} = \text{CC}_l^{\text{inc.bcap}} \left( \frac{\text{CC}_l^{\text{inc.capa}}}{\text{CC}_l^{\text{inc.bcap}}} \right)^{0.6}
\]  

(5)

\(\text{CC}_l^{\text{inc.bcap}}\) is the incineration process base capital cost, in CNY; \(\text{CC}_l^{\text{inc.capa}}\) is the incineration process capacity, in t/h; \(\text{CC}_l^{\text{inc.bcap}}\) is the incineration daily processing capacity, in t/h.

3.1.1.3. Anaerobic digestion process. The capital investment of the anaerobic digestion process largely contains the anaerobic digestion process and the gas separation process, including the membrane separation unit and the PSA process. It can be calculated by Eq. (6) (Gebreslassie et al., 2013).

\[
\text{CC}_l^{\text{ad}} = \text{CC}_l^{\text{ad.bcap}} \left( \frac{\text{CC}_l^{\text{ad.capa}}}{\text{CC}_l^{\text{ad.bcap}}} \right)^{0.6}
\]  

(6)

\(\text{CC}_l^{\text{ad.bcap}}\) is the anaerobic digestion process base capital cost, in CNY; \(\text{CC}_l^{\text{ad.capa}}\) is the anaerobic digestion process capacity, in t/h; \(\text{CC}_l^{\text{ad.bcap}}\) is the anaerobic digestion daily processing capacity, in t/h.

3.1.2. Operating costs

The total operating cost primarily refers to the operating costs of pyrolysis, incineration, and anaerobic digestion processes. Total operating costs can be calculated in accordance with the utility consumptions and their prices, as expressed in Eq. (7). The MSW raw material cost is ignored.

\[
\text{TOC}_{i,j,l} = \text{OC}_l^{\text{pv}} + \text{OC}_l^{\text{in}} + \text{OC}_l^{\text{ad}}
\]  

(7)

\(\text{OC}_l^{\text{pv}}\) is the pyrolysis operating cost, in CNY/h; \(\text{OC}_l^{\text{in}}\) is the incineration operating cost, in CNY/h; \(\text{OC}_l^{\text{ad}}\) is the anaerobic digestion operating cost, in CNY/h.

3.1.2.1. Pyrolysis process. The pyrolysis involves the electricity and water consumption of fast pyrolysis or catalytic pyrolysis, the catalyst consumption of the HDT process, and the hydrogen consumption of the hydrogenation process. The product revenue is the revenue of bio-gas, bio-char, gasoline, and diesel products. The operating cost of the pyrolysis process is expressed as Eq. (8).

\[
\text{OC}_l^{\text{pv}} = (m_l^{\text{py.bg}} p_l^{\text{bg}} + m_l^{\text{py.bc}} p_l^{\text{bc}} + m_l^{\text{py.gas}} p_l^{\text{gas}} + m_l^{\text{py.dies}} p_l^{\text{dies}}) - \left( V_l^{\text{pv.H2}} p_l^{\text{H2}} + E_l^{\text{py.elec}} p_l^{\text{elec}} + \text{CC}_l^{\text{py.bcat}} C_l^{\text{py.capa}} / C_l^{\text{py.bcap}} + D_l^{\text{pv.water}} p_l^{\text{water}} \right)
\]  

(8)

\(V_l^{\text{pv.H2}}\) represents hydrogen produced by pyrolysis, \(\text{Nm}^3/\text{h}\); \(p_l^{\text{gas}}\) is the price of gasoline, in CNY/t; \(D_l^{\text{pv.water}}\) represents water consumption of pyrolysis process, \(\text{m}^3/\text{h}\); \(E_l^{\text{py.elec}}\) represents electricity produced by pyrolysis process, \(\text{kWh}\); \(m_l^{\text{py.bc}}\) and \(m_l^{\text{py.gas}}\) represents bio-char mass flowrate and gasoline mass flowrate of pyrolysis process, t/h. The superscript bacat, bg, bc, elec, steam, gaso, dies, \(\text{H}_2\), water denotes the catalyst, biogas, bio-char, electricity, steam, gasoline, diesel, hydrogen, water.

## Page 4

3.1.2.2. Incineration process. The incineration process primarily consumes auxiliary fuel and water consumption in the MSW incinerator. The electricity and steam from waste heat boiler can be treated as the product revenue. The operating cost of the incineration process is expressed as Eq. (9).

\[
OC_{j}^{\text{in}} = E_{j}^{\text{in,elec}} p^{\text{elec}} + Q_{j}^{\text{in,steam}} p^{\text{steam}} - D_{j}^{\text{in,water}} p^{\text{water}} - m_{j}^{\text{in,gaso}} p^{\text{gaso}} \tag{9}
\]

\[
D_{j}^{\text{in,water}} \text{ represents water consumption of incineration process, } \text{m}^3/\text{h}; \\
E_{j}^{\text{in,elec}} \text{ represents electricity produced by incineration process; } Q_{j}^{\text{in,steam}} \text{ is the steam of the incineration process, MJ/h. } m_{j}^{\text{in,gaso}} \text{ is referred to as gasoline mass flowrate of the auxiliary fuel in incineration process.}
\]

3.1.2.3. Anaerobic digestion process. The anaerobic digestion process comprises the electricity consumption and water consumption of anaerobic digestion process and PSA or membrane separation, as well as the consumption of membrane for membrane separation. The revenue is mainly contributed by hydrogen and methane products. Eq. (10) expresses the operating cost of the anaerobic digestion process.

\[
OC_{i}^{\text{ad}} = V_{i}^{\text{ad,H}_2} p_{i}^{\text{ad}} + V_{i}^{\text{ad,CH}_4} p_{i}^{\text{ad}} - D_{i}^{\text{ad,water}} p^{\text{water}} - E_{i}^{\text{ad,elec}} p^{\text{elec}} \tag{10}
\]

\[
V_{i}^{\text{ad,H}_2} \text{ and } V_{i}^{\text{ad,CH}_4} \text{ represents hydrogen and methane produced by anaerobic digestion, } \text{Nm}^3/\text{h; } D_{i}^{\text{ad,water}} \text{ represents water consumption of anaerobic digestion process, } \text{m}^3/\text{h; } E_{i}^{\text{ad,elec}} \text{ represents electricity produced by anaerobic digestion process, kWh. The superscript CH}_4 \text{ denotes the methane.}
\]

3.1.3. Municipal solid waste subsidies

The MSW subsidy should be also be considered that the subsidy is the main income of the MSW treatment process (Lin and Li, 2021). Eq. (11) can be applied to calculated the MSW subsidy.

\[
I_{i,j,l}^{\text{in}} = m_{i,j,l}^{\text{MSW}} p^{\text{k}} \tag{11}
\]

\[
m_{i,j,l}^{\text{MSW}} \text{ denotes the total MSW mass flowrate of the PGS.}
\]

3.2. Material balance

3.2.1. Pyrolysis process

The pyrolysis process produces bio-gas, bio-oil and bio-char, and the bio-oil, which is hydro-deoxygenated and cracked in the hydrotreating unit to synthesize gasoline and diesel. The internal supply and demand of the PGS meet the internal cycle of electricity and gasoline. Besides, the gasoline produced by pyrolysis and hydrogenation process is greater than amount that consumed by the incineration process. The material balance of pyrolysis process can be determined by Eq. (12)-Eq. (18).

\[
m_{i}^{\text{py,bc}} = m_{i}^{\text{py,MSW}} y_{i}^{\text{py,bc}} \tag{12}
\]

\[
m_{i}^{\text{py,bg}} = m_{i}^{\text{py,MSW}} y_{i}^{\text{py,bg}} \tag{13}
\]

\[
m_{i}^{\text{py,bo}} = m_{i}^{\text{py,MSW}} y_{i}^{\text{py,bo}} \tag{14}
\]

\[
m_{i}^{\text{HDT,gaso}} = m_{i}^{\text{py,bo}} y_{i}^{\text{HDT,gaso}} \tag{15}
\]

\[
m_{i}^{\text{HDT,dies}} = m_{i}^{\text{py,bo}} y_{i}^{\text{HDT,dies}} \tag{16}
\]

\[
E_{i}^{\text{py,elec}} = m_{i}^{\text{py,bo}} \text{ f}_{i}^{\text{py,elec}} \tag{17}
\]

\[
D_{i}^{\text{py,water}} = m_{i}^{\text{py,bo}} \text{ f}_{i}^{\text{py,water}} \tag{18}
\]

\[
m_{i}^{\text{py,MSW}} \text{ and } m_{i}^{\text{py,bo}} \text{ represents MSW mass flowrate and bio-oil mass flowrate of pyrolysis process, } \text{t/h; } m_{i}^{\text{HDT,gaso}} \text{ and } m_{i}^{\text{HDT,dies}} \text{ represents gasoline mass flowrate and diesel mass flowrate of HDT process, } \text{t/h; } y_{i}^{\text{py,bo}} \text{ is the bio-oil yield of the pyrolysis process, in wt\%; } \text{ f}_{i}^{\text{py,elec}} \text{ represents gasoline consumption factor, kWh/t(bio-oil); } \text{ f}_{i}^{\text{py,water}} \text{ represents the water consumption factor, } \text{m}^3/\text{t(bio-oil). The superscripts py, bo, bg, bc, gaso, dies and HDT denote the pyrolysis reactor in pyrolysis process, bio-oil, bio-gas, bio-char, gasoline, diesel and hydrotreatment reactor.}
\]

3.2.2. Incineration process

The electricity generated by the incineration process meets the electricity demand of the whole PGS. The gasoline produced by the pyrolysis process can serve as the auxiliary fuel for the incineration process, leading to the generation of electricity for pyrolysis and anaerobic digestion processes. The calorific value of MSW can be calculated by classifying MSW based on the proportion of component factors, which can be determined by Eq. (19) (Akhtar et al.). The electricity and steam yield can be calculated according to Eq. (20) - Eq. (23) The consumptions of auxiliary fuel and water is shown in Eq. (24) and Eq. (25).

\[
H V_{j}^{\text{in}} = 4.2 \left[ 38.8 \left( m_{j}^{\text{in,kitchen}} + m_{j}^{\text{in,plants}} \right) \text{thumidity,msw} + 50.9 \left( m_{j}^{\text{in,plastics}} + m_{j}^{\text{in,clothes}} \right) \right] - 6^{\text{thumidity,msw}} \tag{19}
\]

\[
E_{j}^{\text{in,elec}} = \left( H V_{j}^{\text{in}} + m_{j}^{\text{in,MSW}} \text{ f}_{j}^{\text{gaso}} H V_{j}^{\text{gaso}} \right) y_{j}^{\text{in,elec}} \tag{20}
\]

\[
E_{j}^{\text{in,steam}} = \left( H V_{j}^{\text{in}} + m_{j}^{\text{in,MSW}} \text{ f}_{j}^{\text{gaso}} H V_{j}^{\text{gaso}} \right) y_{j}^{\text{in,steam}} \tag{21}
\]

\[
E_{j}^{\text{in,elec}} = m_{j}^{\text{in,MSW}} y_{j}^{\text{in,elec}} \tag{22}
\]

\[
E_{j}^{\text{in,steam}} = m_{j}^{\text{in,steam}} y_{j}^{\text{in,steam}} \tag{23}
\]

\[
m_{j}^{\text{in,gaso}} = m_{j}^{\text{in,MSW}} \text{ f}_{j}^{\text{gaso}} \tag{24}
\]

\[
D_{j}^{\text{in,water}} = m_{j}^{\text{in,MSW}} \text{ f}_{j}^{\text{in,water}} \tag{25}
\]

\[
\text{ f}_{j}^{\text{in,water}} \text{ represents the water consumption factor, in } \text{m}^3/\text{t(MSW); } H V_{j}^{\text{in}} \text{ represents the MSW heating value, in MJ/h; } y_{j}^{\text{in,elec}} \text{ is the electricity yield of the incineration process, in %. The superscripts in, elec, steam, kitchen, plants, plastics, clothes and

## Page 5

### 3.3. Constraints

#### 3.3.1. Pyrolysis process
The constraints primarily refer to the internal supply and demand balance of gasoline and electricity in PGS. The bio-oil produced by pyrolysis process is processed by the HDT to synthesize gasoline, which can serve as the auxiliary fuel for incineration process and product sales. The constraints for the PGS are inequality ones. The fuel produced by the HDT process is greater than or equal to the consumption of incineration process, which is calculated by Eq. (30). All gasoline generated by HDT in PGS is consumed as auxiliary fuel for the incineration process, and the PGS reaches a dynamic gasoline balance state. The hydrogen consumption sources of the HDT bio-oil include hydrogen produced by anaerobic digestion process and purchased hydrogen, as expressed in Eq. (32).

\[
m_{i,j}^{\text{gaso}} = m_{i}^{\text{HDT,gaso}} - m_{j}^{\text{in,gaso}} \tag{30}
\]

#### 3.3.2. Incineration process
The electricity generated by the incineration process can be employed to power the pyrolysis and anaerobic digestion processes and sold as products. The total electricity of the PGS can be calculated by Eq. (31). All the electricity generated by the incineration process is used for the pyrolysis process and the anaerobic digestion process, and the PGS exhibits a dynamic electricity balance state.

\[
E_{i,j}^{\text{elec}} = E_{j}^{\text{in,elec}} - E_{i}^{\text{py,elec}} - E_{i}^{\text{ad,elec}} \tag{31}
\]

#### 3.3.3. Anaerobic digestion process
The hydrogen produced by the anaerobic digestion process can be used in the hydrogenation process of bio-oil and sold as a product. Hydrogen in the HDT process and the anaerobic digestion process can be calculated by Eq. (32). Hydrogen is not reached in the PGS, and external purchase is required.

\[
V_{i}^{\text{HDT, H2}} = m_{i}^{\text{py,bo}} \cdot \text{H}^{\text{HDT, H2}} + V_{i}^{\text{ad, H2}} \tag{32}
\]

The proposed mathematical model is a mixed integer nonlinear programming (MINLP). The model is solved in GAMS 24.1 using the solver BARON to minimize TAC in the collaborative process. All computing models are performed on a Lenovo Tian Yi 510S-07 MB desktop computer using an Intel® Core™ i7-10400 CPU @ 2.90 GHz and 16 GB RAM using Windows 10 64-bit operating system. The model comprises 131 equations and 148 variables. All optimal solutions are obtained in 287 CPU seconds.

### 4. Case study

In this section, the case studies are discussed and analyzed. Two scenarios, gasoline balance and electricity balance, are built to illustrate the model. Gasoline balance is the amount of gasoline produced in pyrolysis process that only meets the auxiliary fuel consumption of the incineration process, which means that no gasoline will be produced. Electricity balance refers to the electricity generated from the incineration process only meets the total demands of the PGS, i.e., the electricity output is 0. The mathematical model differences of the two scenarios are listed in Table 1.

#### Table 1
Gasoline balance scenario and electricity balance scenario.

| Scenario | Gasoline balance | Electricity balance |
|----------|------------------|-------------------|
| Objective function | Eq. (1) | Eq. (1) |
| Mass balance | Eq. (12) – Eq. (29) | Eq. (12) – Eq. (29) |
| Constraints | \(m_{i}^{\text{HDT, gaso}} = m_{i}^{\text{in, gaso}}\) | \(E_{i}^{\text{in, elec}} = E_{i}^{\text{py, elec}} + E_{i}^{\text{ad, elec}}\) |

#### 4.1. Basic data
The incineration treatment technology mainly consists of a grate furnace incinerator and a fluidized bed incinerator. The pyrolysis treatment technology of MSW comprises fast pyrolysis and catalytic pyrolysis, and gas separation can be membrane and PSA. This study analyzes the economy of the PGS by optimizing various methods and choosing the optimal treatment method to reduce the treatment cost of MSW. The amount of different waste type, prices of all raw materials, utilities and products, process yield and the capital investments of reference cases are all listed in Supplementary Material.

#### 4.2. Gasoline balance scenario
The world consumes approximately 5 billion tons of oil per year. At present, the China government is vigorously implementing waste classification. One of the objectives of waste classification is to recycle the waste. Righi et al. (2016) developed an integrated system of pyrolysis and anaerobic digestion, in which the combined treatment significantly reduces greenhouse gas emissions. Mahjoub et al. (2020) built a multi-period multi-objective mixed integer linear programming model to minimize biomass supply chain costs and maximize production energy. This study aims to obtain the optimal feed flow rate and the minimum total cost for MSW. The gasoline balance scenario is proposed based on the PGS.

#### 4.2.1. Optimal configuration
Fig. 2 indicates that the optimal MSW feed in the pyrolysis process is plant waste, and the optimal bio-oil production process is catalytic pyrolysis. The proportion of feed MSW in incineration process is the largest, including plastic waste, plant waste, clothes waste and kitchen waste. The fluidized bed incinerator is the optimal incinerator since the fluidized bed incineration process requires less auxiliary fuel than the grate furnace process. In the gasoline balance scenario, less gasoline is produced, and more waste is involved in the incineration process to generate more electricity. During the process of the anaerobic digestion, hydrogen is produced using the anaerobic digestion technology. Under the optimal selection of the PGS, MSW does not need to be involved in the anaerobic digestion process. Purchasing hydrogen externally is a better choice over hydrogen production in anaerobic digestion process for its low hydrogen production rate and high capital cost of anaerobic digestion process. When the price of hydrogen increases from 1.432 CNY/m³ to 60 CNY/m³, anaerobic digestion is preferred for hydrogen production, instead of sourcing hydrogen. Ohs et al. (2019) developed the optimization methodology for hybrid membrane-PSA systems. The above treatment method has a high yield, whereas it is very economical and energy consuming. PGS is more globally optimized to maximize MSW feed and energy output compared with a single system.

#### 4.2.2. Material balance
In the gasoline balance scenario, the whole PGS has a relatively small demand for gasoline, and more MSW can be fed into the incineration process to generate electricity. In the above scenario, the main mass balance is presented in Fig. 2. The plant waste of 3.175 t/h is involved in the catalytic pyrolysis process, and 0.953 t/h bio-oil, 0.858 t/h bio-char and 1.367 t/h bio-gas are synthesized. The bio-oil was purified through hydro-deoxygenation and catalytic cracking to synthesize 0.420 t/h gasoline and 0.191 t/h diesel. 10.4 t/h of plastic waste, 3.125 t/h of plants waste, 7.8 t/h of clothes waste, and 25.5 t/h of kitchen waste are involved in the incineration process and then lead to the generation of 12,574.356 kWh of electricity and 4836.291 MJ/h of steam. MSW is not involved in the anaerobic digestion process. The PGS does not require anaerobic digestion hydrogen production in this scenario, and hydrogen production through outsourcing is more optimized. In the whole PGS, 0.210 t/h gasoline generated by pyrolysis process is applied to the fluidized bed incinerator process, and 12,397.012 kWh electricity

## Page 6

generated by the incineration process meets the balance between supply and demand.

4.2.3. Total annual cost composition

Table 2 lists the TAC composition under gasoline balance. In the gasoline balance scenario, the optimal process selection is catalytic pyrolysis and fluidized bed incinerator, without anaerobic digestion process. Catalyst cost and hydrogen cost are referred to main operating cost consumption of catalytic pyrolysis process, which are 271.39 CNY/h and 272.87 CNY/h. The product revenue of catalytic pyrolysis of bio-gas, bio-char and diesel is obtained as 2717.83 CNY/h, 511.91 CNY/h, and 1440.71 CNY/h, respectively. In fluidized bed incinerator, the generated electricity and steam are 8672.7 CNY/h and 270.67 CNY/h, respectively, when electricity meets the balance between supply and demand. The TAC of the PGS is 15,699.66 CNY/h, of which the TOC is 12,781.11 CNY/h, and the TCC is 7313.40 CNY/h. Government subsidy of 9943.54 CNY/h accounts for a significantly large proportion of the total revenue, reaching 63% of the total revenue (Mehta et al., 2018). Highlighted that the MSW treatment requires 138 CNY/t. The PGS is capable of avoiding sanitary landfill treatment, generating economic benefits and reducing the processing cost of the process. The scheme is heavily dependent on government subsidies to generate revenue. If government subsidies are reduced, there will be serious problems with the profitability of waste treatment plants.

4.3. Electricity balance scenario

MSW incineration is capable of reducing nearly 90% of dioxin emissions and generate energy, which has been the main treatment method in China (Rongxing et al., 2021). In this study, MSW can fully use electricity and fuel by integrating pyrolysis process and incineration process. The electricity balance scenario is proposed based on the PGS.

4.3.1. Optimal configuration

As depicted in Fig. 3, the optimal pyrolysis process in this scenario is catalytic pyrolysis. The optimal incinerator still serves as the fluidized bed incinerator. In the anaerobic digestion process, no MSW is involved in the anaerobic digestion process, and hydrogen from out-sourcing is still selected. The above three processes have different optimal proportions of waste feed in the PGS. In the electricity balance scenario, 41.555 t/h of MSW enters the catalytic pyrolysis process, and 8.445 t/h of MSW enters the fluidized bed incinerator process. Under the optimal selection of the PGS, MSW is not needed to enter the anaerobic digestion process. Kourkoumpas et al. (2015) highlighted that the incineration process consumes nearly 100 kWh/t of electricity to treat MSW. Tang et al. (2020) compared four WTE systems of incineration and gasification, with 20% of the electricity applied for WTE system consumption. As revealed by the results, direct incineration leads to high environmental pollution and exhibits low conversion efficiency. In this study, the optimal MSW feed flow rate is achieved through the cooperative treatment of three processes, so the PGS is capable of generating more electricity. When the internal electricity balance of the PGS is met, more garbage feed will enter the pyrolysis process to produce gasoline to achieve a dynamic electricity balance in the PGS.

4.3.2. Material balance

Fig. 3 illustrates the main mass balance in this scenario. 1.955 t/h of plastics waste, 6.3 t/h of plants waste, 7.8 t/h of clothes waste, and 25.5 t/h of kitchen waste are involved in the catalytic pyrolysis process to produce 12.466 t/h of bio-oil, 11.219 t/h of bio-char, and 17.868 t/h of bio-gas. The bio-oil is purified through hydro-deoxygenation and catalytic cracking unit to synthesize 5.485 t/h gasoline and 2.493 t/h diesel. To be specific, 0.076 t/h gasoline is involved in the fluidized bed incinerator. When 8.445 t/h of plastics waste is involved in the fluidized bed incinerator, 2318.626 kWh of electricity and 891.779 MJ/h of steam are generated. In the whole PGS, the HDT process should purchase 2493.146 Nm\(^3\)/h of hydrogen, the electricity generated by the incineration process balances the internal supply and demand, and the gasoline generated by catalytic pyrolysis process generates 5.409 t/h after the supply and demand balance is met.

4.3.3. Total annual cost composition

Table 3 lists the TAC composition under electricity balance. In the electricity balance scenario, catalytic pyrolysis is considered the optimal.

Table 2
TAC composition in gasoline balance scenario.

| Item | Pyrolysis process | Gasoline | Bio-gas | Diesel | Bio-char | Catalyst | H\(_2\) | Incineration process | Steam | Subsidy | TOC | TCC | TAC |
|------|------------------|---------|--------|-------|----------|---------|-------|------------------|-------|--------|-----|-----|-----|
| Cost/CNY·h\(^{-1}\) | 0.00 | 2717.83 | 1440.71 | 511.91 | -271.39 | -272.87 | 270.67 | 8672.66 | 9943.55 | 1,2781.12 | -7313.41 | 15,411.26 |

## Page 7

Table 3
TAC composition in electricity balance scenario.

| Item          | Pyrolysis process | Gasoline | Bio-gas | Diesel | Bio-char | Catalyst | H₂ | Incineration process | Subsidy | TOC | TCC | TAC |
|---------------|-------------------|----------|--------|-------|-----------|----------|----|---------------------|---------|----|----|----|
| Cost/CNY·h⁻¹ | 43,019.23         | 35,533.36| 18,836.03| 6692.78| -3548.25 | -3567.58 | 49.92 | 0.00 | 9943.54 | 96,926.57 | -11,747.89 | 95,122.23 |

process selection, and fluidized bed incinerator and anaerobic digestion process is no longer required. Catalyst cost and hydrogen cost are the main operating cost consumption of catalytic pyrolysis process, which are 3548.25 CNY/h and 3567.58 CNY/h. The product revenue of pyrolysis gasoline, bio-gas, bio-char and diesel reaches 43,019.23 CNY/h, 35,533.36 CNY/h, 6692.78 CNY/h, and 18,836.03 CNY/h, respectively. In a fluidized bed incinerator, all electricity generated by the waste heat boiler is adopted to power the PGS. The steam revenue is 49.92 CNY/h. The TAC of the PGS is 95,211.13 CNY/h, of which the TOC is 96,926.57 CNY/h, and the TCC reaches 11,747.88 CNY/h. The MSW government subsidy of 9943.54 CNY/h accounts for 10.1% of the total revenue. In China, 60% of the annual revenue of MSW treatment plants comes from government subsidies (Pang, 2019), while the electricity balance scenario only relies on government subsidies for 10%, which greatly reduces operating costs.

The generated gasoline and bio-gas products account for 45.3% and 37.3% of the TAC. In the electricity balance scenario, the optimal process choice is the same as that of the gasoline balance scenario, which is the catalytic pyrolysis process and the fluidized bed incinerator and does not require the anaerobic digestion process to synthesize additional hydrogen. In the electricity balance scenario, bio-gas and gasoline and diesel products are capable of generating high product returns since more MSW will be involved in catalytic pyrolysis after the PGS meets the electricity balance.

4.4. Sensitivity analysis

Sensitivity analysis aims to study and analyze the sensitivity of state or output changes of a system to changes in system parameters or surrounding conditions. The stability of TAC objective function with linear change of original data is investigated using the optimal product return model. In the model of maximum product return of the PGS sensitivity S can be calculated by Eq. (33).

\[
S = \frac{Y_x - Y^*}{Y^*} \times 100\% \tag{33}
\]

\(Y_x\) stands for product revenue under different conditions; \(Y^*\) represents the product revenue under optimal conditions.

In this study, three major categories are investigated (MSW mass flow rate, product price, and product yield). The price and yield of 21 types of flow rates, electricity, gasoline, hydrogen, bio-gas, bio-char, methane, steam, and the optimal economic return model within \(\pm 10\%\) value range for the treatment capacity of six processes in the PGS.

The sensitivity analysis of Fig. 4 indicates that the TAC is highly sensitive to kitchen waste feed ratio, electricity yield, electricity price, plastic waste and clothes waste in the scenarios of gasoline balance. The TAC increases by 6.04% when the kitchen waste increases by 10%, and it decreases by 6.01% when the kitchen waste decreases by 10%. When the electricity yield increases by 10%, the TAC increases by 5.57%. The hydrogen yield of anaerobic digestion process, gasoline price in the gasoline balance scenario, anaerobic digestion capacity and steam yield do not significantly affect the change of TAC, and their increase and decrease are all 0% change to TAC. The MSW feed flow rate and the electricity price are vital parameters under gasoline balance. The change of electricity price will have a direct effect on the TAC operating cost and the total revenue.

The sensitivity analysis illustrated in Fig. 5 indicates that kitchen waste, gasoline yield, gasoline price and bio-oil yield are important factors for TAC in the electricity balance scenario, and their effects on the increase of TAC are obtained as 5.36%, 4.59%, 4.52%, and 4.34% with 10% increase. Since kitchen waste accounts for a large proportion of MSW, it significantly affects the product yield, while the market demand and additional costs relating to the pretreatment of bio-oil may fluctuate with gasoline prices. The 10% change of hydrogen production rate and electricity price slightly affect the TAC of the electricity balance of the PGS. The steam price and the steam yield have only 0.001% effect on this scenario with a 10% increase or decrease. In the electricity balance scenario, gasoline is the major revenue product, while electricity is the internal supply and demand balance product. The change of gasoline yield and price will directly affect the TAC of the PGS.

5. Conclusion

A novel MSW treatment system is proposed, which is coupled with the pyrolysis process, incineration process and anaerobic digestion process. Two scenarios, electricity balance scenario and gasoline balance scenario, are built to illustrate the PSG. Catalytic pyrolysis process and fluidized bed incinerator are optimal processing technology in both

## Page 8

scenarios. The optimal feed ratio of each sub-process and the optimal integration scheme of the PGS can be obtained by solving the established MINLP model. The TAC results show that the gasoline balance scenario should be used if the PGS would be industrialized. The PGS is likely to exhibit greater growth potential considering optimal feed ratio and reduced operating costs according to the lower subsidy proportion of TAC in PGS. Compared with the single treatment process, it is capable of achieving better resource utilization and harmless utilization.

This work only considers the economic performance of the PGS with simplified calculations in material balance and energy balance. For the accurate and sustainable design of the PGS, future works can integrate the pyrolysis reaction kinetics, environmental impacts, \(CO_2\) emission and the fluctuations of MSW supplies.

**CRediT authorship contribution statement**

Qingyu Lei: Conceptualization, Methodology, Writing – original draft. Shuai Zhang: Methodology, Visualization. Yongchao Li: Formal analysis, and Base, Data curation. Xin Ding: Project administration. Yuqi Wang: Methodology. Lan Zheng: Resources, and, Data curation. Le Wu: Software, and, Writing – review & editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Page 9

Data availabilityData will be made available on request. AcknowledgementsThe authors gratefully acknowledge funding by the project (2021GFZX002) sponsored by Open Research Fund of Shanghai Engineering Research Center of Solid Waste Treatment and Resource Recovery, the project (CXY-2021-130) sponsored by Production and Research Project of Yulin, the project (2021K007) sponsored by Opening Project of Guangxi Key Laboratory of Petrochemical Resource Processing and Process Intensification Technology, and the project (22078262 and 21808183) sponsored by Natural Science Foundation of China (NSFC).

Appendix A. Supplementary dataSupplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2022.133611.

NomenclatureParametersAOT annual operating time, h/yAF annual factor, \(y^{-1}\)g\(_i\)n.gaso gasoline consumption factor of incineration process, MSW/t(gasoline)\(f_{i}^{in,water}\) water consumption factor of incineration process, \(m^3\)/t(MSW)\(f_{i}^{oy,elec}\) gasoline consumption factor, kWh/t(bio-oil)\(f_{i}^{oy,water}\) water consumption factor of pyrolysis process, \(m^3\)/t(bio-oil)\(g_{i}^{im,CH_4}\) methane volumetric gas production rate, in \(Nm^3/m^3\)/d\(g_{i}^{im,H_2}\) hydrogen volumetric gas production rate, in \(Nm^3/m^3\)/d\(p^{bc}\) bio-charge, CNY/t\(p^{bt}\) MSW government subsidy price, CNY/t(MSW)\(p^{bg}\) bio-gas price, CNY/t\(p^{CH_4}\) methane price, CNY/Nm\(^3\)\(p^{dics}\) diesel price, CNY/t\(p^{elec}\) electricity price, CNY/kWh\(p^{gaso}\) gasoline price, CNY/t\(p^{H_2}\) hydrogen price, CNY/Nm\(^3\)\(p^{water}\) water price, CNY/m\(^3\)\(p^{steam}\) steam price, CNY/MJ\(y_{i}^{oy,bc}\) bio-charge yield of pyrolysis process, %\(y_{i}^{oy,bg}\) bio-gas yield of pyrolysis process, %\(y_{i}^{oy,bo}\) bio-oil yield of pyrolysis process, %\(y_{i}^{HDT,gaso}\) gasoline yield of HDT process, %\(y_{i}^{HDT,dies}\) diesel yield of HDT process, %\(y_{i}^{in,elec}\) electricity yield of incineration process, %\(y_{i}^{in,steam}\) steam yield of incineration process, %

Variables\(C_{i}^{fm,bcapa}\) anaerobic digestion daily processing capacity, t/h\(C_{i}^{fm,capa}\) anaerobic digestion process capacity, t/h\(C_{i}^{in,bcapa}\) incineration daily processing capacity, t/h\(C_{i}^{in,capa}\) incineration process capacity, t/h\(C_{i}^{py,bcapa}\) pyrolysis daily processing capacity, t/h\(C_{i}^{py,capa}\) pyrolysis process capacity, t/h\(CC_{i}^{fm}\) anaerobic digestion capital cost, in CNY\(CC_{i}^{in}\) incineration capital cost, in CNY\(CC_{i}^{py}\) pyrolysis capital cost, in CNY\(CC_{i}^{fm,bcapa}\) anaerobic digestion process base capital cost, CNY\(CC_{i}^{in,bcapa}\) incineration process base capital cost, CNY\(CC_{i}^{py,bcapa}\) pyrolysis process base capital cost, CNY\(D_{i}^{fm,water}\) water consumption of anaerobic digestion process, \(m^3\)/h\(D_{i}^{in,water}\) water consumption of incineration process, \(m^3\)/h

## Page 10

Table 1: Summary of the data in the table.

## Page 11

Table 1: References  
| Reference | Author(s) | Year | Title | Journal/Conference |
|------------|-----------|------|-------|-------------------|
| Akhtar, A., Krepl, V., Ivanova, T., 2018. A combined overview of combustion, pyrolysis, and gasification of biomass. Energy & Fuels 32 (7), 7294-7318. | Akhtar, A., Krepl, V., Ivanova, T., 2018. A combined overview of combustion, pyrolysis, and gasification of biomass. Energy & Fuels 32 (7), 7294-7318. | 2018 | Energy & Fuels |
| Akobi, C., Yeo, H., Hafez, H., Nakhla, G., 2016. Single-stage and two-stage anaerobic digestion of extruded lignocellulosic biomass. Applied Energy 184, 548-559. | Akobi, C., Yeo, H., Hafez, H., Nakhla, G., 2016. Single-stage and two-stage anaerobic digestion of extruded lignocellulosic biomass. Applied Energy 184, 548-559. | 2016 | Applied Energy |
| Bakalár, T., Pavolová, H., Hajduová, Z., Lacko, R., Kyšeľa, K., 2021. Metal recovery from municipal solid waste incineration fly ash as a tool of circular economy. Journal of Cleaner Production 302, 126977. | Bakalár, T., Pavolová, H., Hajduová, Z., Lacko, R., Kyšeľa, K., 2021. Metal recovery from municipal solid waste incineration fly ash as a tool of circular economy. Journal of Cleaner Production 302, 126977. | 2021 | Journal of Cleaner Production |
| Bjerg, P.L., Albrechtsen, H.J., Kjeldsen, P., Christensen, T.H., Cozzarelli, I.M., 2014. 11.16 - the biogeochemistry of contaminant groundwater plumes arising from waste disposal facilities. In: Holland, H.D., Turekian, K.K. (Eds.), Treatise on Geochemistry, second ed. Elsevier, Oxford, pp. 573-605. | Bjerg, P.L., Albrechtsen, H.J., Kjeldsen, P., Christensen, T.H., Cozzarelli, I.M., 2014. 11.16 - the biogeochemistry of contaminant groundwater plumes arising from waste disposal facilities. In: Holland, H.D., Turekian, K.K. (Eds.), Treatise on Geochemistry, second ed. Elsevier, Oxford, pp. 573-605. | 2014 | Treatise on Geochemistry |
| Cai, P., Fu, J., Zhan, M., Jiao, W., Chen, T., Li, X., 2022. Formation mechanism and influencing factors of dioxins during incineration of mineralized refuse. Journal of Cleaner Production 342, 130762. | Cai, P., Fu, J., Zhan, M., Jiao, W., Chen, T., Li, X., 2022. Formation mechanism and influencing factors of dioxins during incineration of mineralized refuse. Journal of Cleaner Production 342, 130762. | 2022 | Journal of Cleaner Production |
| Chen, D., Cen, K., Cao, X., Zhang, J., Chen, F., Zhou, J., 2020. Upgrading of bio-oil via solar pyrolysis of the biomass pretreated with aqueous phase bio-oil washing, solar drying, and solar torrefaction. Bioresource Technology 305, 123130. | Chen, D., Cen, K., Cao, X., Zhang, J., Chen, F., Zhou, J., 2020. Upgrading of bio-oil via solar pyrolysis of the biomass pretreated with aqueous phase bio-oil washing, solar drying, and solar torrefaction. Bioresource Technology 305, 123130. | 2020 | Bioresource Technology |
| Ding, Y., Zhao, J., Liu, J.-W., Zhou, J., Cheng, L., Zhao, J., Shao, Z., Iris, C., Pan, B., Li, X., Hu, Z.-T., 2021. A review of China's municipal solid waste (MSW) and comparison with international regimes: management and technologies in treatment and resource utilization. Journal of Cleaner Production 293, 126144. | Ding, Y., Zhao, J., Liu, J.-W., Zhou, J., Cheng, L., Zhao, J., Shao, Z., Iris, C., Pan, B., Li, X., Hu, Z.-T., 2021. A review of China's municipal solid waste (MSW) and comparison with international regimes: management and technologies in treatment and resource utilization. Journal of Cleaner Production 293, 126144. | 2021 | Journal of Cleaner Production |
| Gebreslassie, B.H., Slivinsky, M., Wang, B., You, F., 2013. Life cycle optimization for sustainable design and operations of hydrocarbon bioferney via fast pyrolysis, hydrotreating and hydrocracking. Computers & Chemical Engineering 50, 71-91. | Gebreslassie, B.H., Slivinsky, M., Wang, B., You, F., 2013. Life cycle optimization for sustainable design and operations of hydrocarbon bioferney via fast pyrolysis, hydrotreating and hydrocracking. Computers & Chemical Engineering 50, 71-91. | 2013 | Computers & Chemical Engineering |
| Islas, J., Manzini, F., Masera, O., Vargas, V., 2019. Chapter four - solid biomass to heat and power. In: Lago, C., Caldés, N., Lechón, Y. (Eds.), The Role of Bioenergy in the Bioeconomy. Academic Press, pp. 145-177. | Islas, J., Manzini, F., Masera, O., Vargas, V., 2019. Chapter four - solid biomass to heat and power. In: Lago, C., Caldés, N., Lechón, Y. (Eds.), The Role of Bioenergy in the Bioeconomy. Academic Press, pp. 145-177. | 2019 | Academic Press |
| Kourkoumpas, D.-S., Karellas, S., Kouloumondras, S., Koufodimos, G., Grammelis, P., Kakaras, E., 2015. Comparison of waste-to-energy processes by means of life cycle analysis principles regarding the global warming potential impact: applied case studies in Greece, France and Germany. Waste and Biomass Valorization 6 (4), 605-621. | Kourkoumpas, D.-S., Karellas, S., Kouloumondras, S., Koufodimos, G., Grammelis, P., Kakaras, E., 2015. Comparison of waste-to-energy processes by means of life cycle analysis principles regarding the global warming potential impact: applied case studies in Greece, France and Germany. Waste and Biomass Valorization 6 (4), 605-621. | 2015 | Waste and Biomass Valorization |
| Lin, B., Li, Z., 2021. Does natural gas pricing reform establish an effective mechanism in China: a policy evaluation perspective. Applied Energy 282, 116205. | Lin, B., Li, Z., 2021. Does natural gas pricing reform establish an effective mechanism in China: a policy evaluation perspective. Applied Energy 282, 116205. | 2021 | Applied Energy |
| Lu, J.-S., Chang, Y., Poon, C.-S., Lee, D.-J., 2020. Slow pyrolysis of municipal solid waste (MSW): a review. Bioresource Technology 312, 123615. | Lu, J.-S., Chang, Y., Poon, C.-S., Lee, D.-J., 2020. Slow pyrolysis of municipal solid waste (MSW): a review. Bioresource Technology 312, 123615. | 2020 | Bioresource Technology |
| Mahjoub, N., Sahebi, H., Mazdeh, M., Teymouri, A., 2020. Optimal design of the second and third generation biofuel supply network by a multi-objective model. Journal of Cleaner Production 256, 120355. | Mahjoub, N., Sahebi, H., Mazdeh, M., Teymouri, A., 2020. Optimal design of the second and third generation biofuel supply network by a multi-objective model. Journal of Cleaner Production 256, 120355. | 2020 | Journal of Cleaner Production |
| Mehta, Y., Shastri, Y., Joseph, B., 2018. Economic Analysis and Life Cycle Impact Assessment of Municipal Solid Waste (MSW) Disposal: A Case Study of Mumbai, India, vol. 36. Waste Management & Research, 0734242X1879035. | Mehta, Y., Shastri, Y., Joseph, B., 2018. Economic Analysis and Life Cycle Impact Assessment of Municipal Solid Waste (MSW) Disposal: A Case Study of Mumbai, India, vol. 36. Waste Management & Research, 0734242X1879035. | 2018 | Waste Management

