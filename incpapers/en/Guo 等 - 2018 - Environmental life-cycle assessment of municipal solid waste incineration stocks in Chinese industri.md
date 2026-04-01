## Page 1

Full length article

Environmental life-cycle assessment of municipal solid waste incineration stocks in Chinese industrial parks

Yang Guo\textsuperscript{a,1}, Thibaut Glad\textsuperscript{a,1}, Zhaozhe Zhong\textsuperscript{a}, Ruonan He\textsuperscript{b}, Jinping Tian\textsuperscript{a,c,*} , Lujun Chen\textsuperscript{a,d}

\textsuperscript{a} School of Environment, Tsinghua University, Beijing 100084, China
\textsuperscript{b} College of Resources and Environmental Sciences, China Agricultural University, Beijing 100193, China
\textsuperscript{c} Key Laboratory for Solid Waste Management and Environment Safety (Tsinghua University), Ministry of Education of China, Tsinghua University, Beijing 100084, China
\textsuperscript{d} Zhejiang Provincial Key Laboratory of Water Science and Technology, Department of Environment, Yangtze Delta Region Institute of Tsinghua University, Zhejiang, Jiaxing 314006, China

ABSTRACT

Keywords:
Industrial park
Municipal solid waste incineration
Energy infrastructure
Life cycle assessment
Vintage stock model

Mitigating coal dependence of Chinese industrial parks is crucial to reducing their environmental footprints. Municipal solid waste incineration (MSWI) is a promising measure for such purpose and has been increasingly implemented in Chinese industrial parks. In the study, the inventory of MSWI facilities in Chinese industrial parks was established for the first time, which accounted for 55% of total MSWI capacity of China in 2014. The life-cycle environmental impacts of MSWI in a typical Chinese industrial park were assessed, associated with critical literature comparison and a sensitivity analysis. Then the life cycle assessment results were applied to the in-use stocks of MSWI facilities in Chinese industrial parks to uncover the potential environmental benefits during their remaining service lifetime. The results indicated that the MSWI in-use stocks have positive environmental benefits for global warming potential, human toxicity potential, and acidification potential, while negative performance for eutrophication potential mainly due to inadequate implementation of end-of-pipe pollution control. In the case study, a MSWI-driven combined heat and power (CHP) in a typical Chinese industrial park can achieve a 32% reduction in greenhouse gas (GHG) emission as compared with coal-fired CHP to generate the same energy outputs. The replaced coal consumption of the in-use MSWI stocks during their remaining lifetime is about 2.9% of annual coal consumption of China in 2014, and the GHG mitigation potential was estimated as 101.3 million tonne of CO\textsubscript{2} eq., equivalent to 0.9% of annual GHG emissions from China.

1. Introduction

The generation of municipal solid waste (MSW) in China has experienced an unprecedented rise since the 1980s due to rapid urbanization and economic growth. The amount of MSW collection reached 191.4 million tonne in 2015 (NBS, 2016), and is still growing rapidly. The majority of MSW is currently landfilled in China and MSW management are experiencing numerous stress, such as land scarcity and heavy pollution (Zheng et al., 2014). As a result, the government is strongly promoting incineration as an alternative to handling the waste (Nie, 2008). Between 2011 and 2015, the MSW incineration capacity increased from 89,000 tonne per day to 235,000 tonne per day, accounting for 31% of the total MSW treatment capacity in China (NDRC, 2017a). In the grand plan of the 13th Five-year Period (2016–2020), Chinese government set up ambitious goals in terms of waste management. During this period, municipalities and provincial capitals must implement landfill-free policies. By the end of 2020, MSW incineration is expected to account for more than 50% of MSW treatment capacity of the country, and this figure should exceed 60% in eastern provinces (NDRC, 2017a).

Moreover, Chinese government is emphasizing the importance of developing circular economy, such as facilitating eco-industrial parks (EIPs) (Chertow and Park, 2015; Shi et al., 2012). As the laboratories of circular economy on a large scale, EIPs provide a strong basis for creating symbiotic relationships thanks to the geographical proximity of plants; the sharing of infrastructure and information; financial benefits; organizational structure; and legal and regulatory framework (Chertow, 2000; Sakr et al., 2011). The EIP also facilitates energy clustering and can provide environmental and economic benefits (Maes et al., 2011). Nevertheless, the energy infrastructure in Chinese EIPs still relies massively on fossil fuel. Recent studies have found that in the 106 Chinese EIPs, 87.5% of the total capacity of energy infrastructure is

\textsuperscript{a} Corresponding author at: School of Environment, Tsinghua University, Beijing 100084, China.
\textsuperscript{b} E-mail address: tianjp@tsinghua.edu.cn (J. Tian).
\textsuperscript{1} These authors contributed equally to this work.

https://doi.org/10.1016/j.resconrec.2018.05.018
Received 8 March 2018; Received in revised form 15 May 2018; Accepted 15 May 2018
0921-3449/ © 2018 Elsevier B.V. All rights reserved.

## Page 2

coal-fired, and a large number of small-capacity facilities are used (Guo et al., 2018). Converting MSW to energy is proposed as one of the key measures of mitigating greenhouse gas (GHG) emissions from Chinese EIPs and reducing their dependence on coal (Guo et al., 2016).

Some studies have focused on the life-cycle environmental impacts of municipal solid waste incineration (MSWI) in China (Dong et al., 2014; Havukainen et al., 2017; Liu et al., 2017a,b; Zhao et al., 2018, 2012), which reflected a positive contribution of MSWI to environmental improvement compared with fossil fuel firing. These encouraging results are mainly due to the substitution of MSWI-based energy for coal-derived secondary energy. Currently, electricity generation is still heavily coal dependent in China. In 2014, coal-fired facilities contributed 70.5% of total electricity production (CEC, 2015), associated with a high environmental impact. MSWI generates fewer emissions of GHG and some regular pollutants such as SO₂, then results in overall environmental gains when used to replace coal-fired electricity generation.

MSWI also has some limitations. Among them, the water content of MSW is the most critical factor. It was reported that reducing food waste in MSW by 50% would result in a 9-44% decrease in water content and a substantial improvement of approximately 20-80% in low heating value (LHV) (Yang et al., 2012). Thus, the source separation of MSW is imperative and urgent (Zhang et al., 2016). Additionally, public resistance to MSWI is another limiting factor. There is strong disapproval of such projects when located close to residential area (Huang et al., 2015). The “not in my backyard” (NIMBY) reaction is mainly motivated by weak environmental regulations, the non-transparency of emission data and vicious economic competition among companies (Huang et al., 2015). Chinese MSWI plants also have low energy recovery efficiencies; for example, the comprehensive energy efficiency of MSWI plants is only averagely 17% in China but 30% in Europe (Astrup et al., 2009; Yang et al., 2012). Recent studies also came to the conclusion that the performance of MSWI plants could be improved if the steam produced could be used in district heating or industrial sectors (Astrup et al., 2009; Damgaard et al., 2010; Havukainen et al., 2017; Udomsri et al., 2011; Yang et al., 2012). Presently, most MSWI plants only produce electricity, as many studies focused on (Ayodele et al., 2017; Havukainen et al., 2017; Rocco et al., 2017). Considering many cities are not equipped with urban heating, industrial sectors, particularly industrial parks, could provide an opportunity for heat demand. Notably, industrial parks are characterized by efficient steam utilization because steam is required throughout a whole year, and the associated steam users are limited to industrial complexes instead of city districts.

To the best of our knowledge, very few studies have examined the status of MSWI development in Chinese industrial parks and assessed the life-cycle environmental impacts of MSWI stocks thereof. The major differences between MSWI in or out of an industrial park is generally whether there is MSMI-based heat used by industrial processes, which will affect environmental life cycle impacts to some extent. Chinese industrial parks are potential locations for MSWI plants because they can address the issue of low energy efficiency with combined heat and power (CHP), and the steam produced could be transmitted to surrounding industries in geographic proximity based on the principles of industrial symbiosis (Chertow, 2007; Lombardi et al., 2015; Ohnishi et al., 2018). The installation of MSWI facilities inside industrial parks is also a means of reducing coal dependence and mitigating GHG emission in Chinese industrial parks (Guo et al., 2016). Even without solid evidence, such practice can partly neutralize the arguments of NIMBY because industrial parks are generally far from population-intensive communities in China.

The goals of this study are to uncover the in-use stocks of MSWI facilities in \(\sim\) 1600 Chinese industrial parks and then assess the cumulative life-cycle environmental benefits of the stocks. To achieve the goals, we first established a high-resolution inventory of in-use MSWI facilities stock in Chinese industrial parks. Meanwhile, a case study of MSWI-driven CHP in a Chinese EIP was conducted for life cycle assessment (LCA). The LCA results of the case were critically compared with those reported in literature, and then were applied to the in-use MSWI stocks to quantify the cumulative life-cycle environmental impacts during their remaining service lifetime by a vintage stock model. This study could serve as a reference for decision makers in facilitating MSWI, mitigating coal dependence, and improving the environmental performance of MSWI in Chinese industrial parks.

2. Materials and methods

Fig. 1 presents a five-step schematic diagram of this research. Each step is further explained as follows.

## Page 3

2.1. Inventory of in-use stocks of MSWI facilities in Chinese industrial parks

We employed the following steps to identify the in-use MSWI stocks located in 1604 Chinese national-level and provincial-level industrial parks by 2014:

(1) The lists of all MSWI facilities and industrial parks were first documented separately using geographic information system (GIS) software. The geographical coordinates of industrial parks and MSWI facilities were gathered from Google Earth, and the other technical data were captured from the Statistic Yearbook of Chinese Electricity Industry (CEC, 2015) and supplemented with information on the websites of facilities and industrial parks. In China, each industrial park has an administrative organization (also called administrative committee) taking in charge of construction, operation, and management of the park. The geographical coordinate of the administrative organization of an industrial park is used as the proxy of the park.

(2) The GIS maps of all MSWI facilities and all industrial parks were merged.

(3) A circle of radius \( R \) with the administrative organization of an industrial park as the center was drawn, and the MSWI facilities standing within the circle were screened out. The \( R \) is 10 km, which is also the appropriate service distance recommended in CHP guidance issued by Chinese government (NDRC, 2016). By doing so for all the parks, a preliminary inventory of MSWI facilities in industrial parks was established.

(4) Whether the MSWI facilities screened out in step (3) are in the parks was further confirmed by referring to the websites of facilities and industrial parks.

The data collected on the in-use stocks include geographical coordinates, capacities, vintages, energy outputs, fuel inputs, etc., which can be found in Appendix A of Supplementary Material.

2.2. LCA case study

The Wuhu Economic and Technical Development Area (WEDA) was used as an LCA case study. WEDA established one of the earliest MSWI facilities in China, the Lvzhou MSWI plant. This study employed a process-based LCA method, and follows the LCA framework defined by International Organization of Standardization standards 14,040 and 14,044 (2006). WEDA is located in the Wuhu City, the second largest economic center in Anhui Province, Central China, and is close to the Yangtze River. In terms of its energy infrastructure, WEDA uses one natural gas-fired CHP plant and one MSWI CHP plant that processes all the MSW generated in the Wuhu City. The construction of the Lvzhou MSWI plant was initiated in 2001, and the facility began operation in 2003. Its capacity has progressively expanded to come up with the increasing MSW generated, and the current treatment capacity is 2750 tonne of MSW per day.

2.2.1. Goal and scope

The goals of this LCA study are to evaluate the environmental performance of MSWI and determine the advantages of using MSWI over coal to produce heat and energy in an industrial park. The system boundary includes the direct emissions of MSWI to the air and water, the production and consumption of ancillary materials, the collection and transport of waste, energy and material recovery, and the treatment of exhaust gas, leachate, and solid residues (see Fig. 2). Construction and decommissioning of capital equipment are excluded from the scope evaluated, as is the common practice in LCA studies. This is due to the large amount of MSW treatment during the serviceable lifetime of facilities, the environmental impacts of the construction and decommissioning are insignificant as compared with other processes. The study is based on data of 2015. The functional unit is defined as treating one tonne of wet MSW. The environmental impacts are allocated between electricity and steam to estimate the environmental impacts of all the in-use MSWI stocks in Chinese industrial parks. More discussion was presented in the Section 2.4.

2.2.2. Life cycle inventory analysis

2.2.2.1. Waste properties. The MSW comes from the Wuhu City and some surrounding towns reflects the properties of the typical Chinese MSW (Tables S1 and S2, Appendix B of Supplementary Material), such as high moisture content due to a high proportion of food waste, and a relatively low LHV. A minimal LHV of 5000 to 6000 kJ/kg is considered necessary to avoid the use of ancillary fuel (Chen and Christensen, 2010). In WEDA, the MSW for incineration has an LHV of 4531 kJ/kg, and thus some coal is added to maintain proper combustion.

2.2.2.2. Incineration. The Lvzhou incineration plant generates both steam and electricity. The steam is consumed by nearby companies in the park, and electricity is uploaded to local power grid. In 2016, the incineration plant was equipped with five circulating fluidized bed boilers. Two boilers have capacities of 400 tonne MSW per day, and the remaining three have capacities of 650 tonne MSW per day. The waste is mixed with coal (5% of the total weight on a wet weight basis) to sustain combustion. The boilers are coupled with four extraction-condensation turbines, two 6 MW turbines, and two 12 MW turbines. The flue gas is treated with semi-dry desulphurization technology using calcium hydroxide, bag filters, and activated carbon in steps. Currently, the facilities are not equipped with denitrification devices, and the installation of a selective non-catalytic reduction (SNCR) device is expected in 2017.

The fly ash and residues derived from air pollutant control are solidified with cement and EDTA-2Na, and then landfilled. The bottom ash, which accounts for 78% of the mass of total ash, is mixed with cement to produce concrete bricks for replacement of traditional brick production. The data on bottom ash are site-specific, and the data on the process of concrete bricks production in China are sourced from the GaBi database (Thinkstep, 2016). Thus the overall environmental impact of replaced material can be formulated as the environmental impact of replaced concrete bricks minus that of cement production for bottom ash.

The incoming MSW is stored in the plant for three days for dehydration before incineration. During this step, 7% of the mass of MSW is converted to leachate, which is treated using an anaerobic membrane bioreactor (AnMBR) and then discharged to a centralized wastewater treatment plant (WWTP) in the park. The sludge produced in the AnMBR is dried and incinerated with the MSW. The facility also treats the sludge from two other WWTPs located inside the park. The parameters of the above processes are listed in Fig. 3 and Table S3 in Appendix B. The emissions data and sources are listed in Appendix A.

2.2.2.3. Replaced energy. An in-use coal-fired CHP plant located in a Chinese EIP is used as a reference for LCA. The data are from a facility located in the Hangzhou Bay Shanguo Economic and Technological Development Area in Zhejiang Province (Guo et al., 2018). The Shanguo CHP plant produces energy with a steam to electricity ratio of 8 and a boiler efficiency of 89% (Guo et al., 2016, 2018). The Shanguo CHP facility is equipped with a desulfurization device that uses limestone powder and three electrostatic precipitators (ESPs) to capture particulate matter. Primary data regarding the main pollutants were gathered from environmental reports and gaps were filled using GaBi database (Thinkstep, 2016) when data were unavailable. The NO\(_x\), SO\(_2\), dust and CO\(_2\) emissions from the Shanguo CHP are 66.8%, 71.3%, 95.8% and 8.8%, respectively, lower than those in the GaBi database for steam production (see Table S4, Appendix B). Thus, a comparison of the MSWI plant and the Shanguo CHP plant will underestimate the environmental performance of MSWI than compared with the GaBi database. The emission data and sources were listed in Appendix A and

## Page 4

Table S4 of Appendix B. In consider of the working mechanism of steam boiler/turbine in CHP system (see Fig. S1, Appendix B), we employed the “steam from boiler (SFB)” to incorporate steam used for electricity generation and for industrial processes. Fig. S2 shows the flow of conversion from MSW to electricity and steam outputs. The SFB is the steam generated just from boilers (or incinerators) and then it goes into turbines. The turbines will allocate the energy of SFB to generate electricity and heat, which will fluctuate with the variation of steam loading by the demand side. Thus the fuel-to-SFB process is the main difference between MSWI and coal-fired facilities. As for life cycle environmental impacts, the SFB generated by MSW in the Lvzhou plant was compared with the same amount of SFB generated by the Shangyu coal-fired CHP. Considering the choice of turbine technologies is not relevant to fuel types, the SFB based comparison will avoid the impact of turbine efficiencies, because these two CHPs have different turbine techniques, extraction-condensing turbines (used by Lvzhou) and back-pressure turbines (used by Shangyu) (Guo et al., 2016). All the data used in LCA are listed in Appendix A.

2.2.3. Life cycle impact assessment

The environmental impact of the model is calculated using the GaBi software (Thinkstep, 2016) and the CML 2001 method. Generally, compared with coal-fired plants, MSWI could cut down the emissions of \(CO_2\) and \(SO_2\), but release more dioxins. Accordingly, the following impact categories have been chosen: 100-year global warming potential.

Fig. 2. Process flow chart of the Lvzhou MSWI plant in WEDA.

Fig. 3. Parameters of MSWI used in the LCA study (data are specific to Lvzhou).

## Page 5

(GWP), human toxicity potential (HTP), acidification potential (AP), and eutrophication potential (EP). GWP, AP, and EP are widely employed for LCA of MSWI in literature, as shown in the Section 3.4. Besides, HTP is also highly concerned by policy makers and public when considering MSWI. The GWP excluding biogenic \(CO_2\), is also assessed because the IPCC guidelines suggest that \(CO_2\) from the combustion of short-lived biogenic material should be reported as zero (IPCC, 2006).

2.3. Sensitivity analysis of LCA results

The volatility of LCA results was evaluated by modifying the values of the most critical parameters in the model. Each critical parameter was varied by 10%, and the corresponding changes in impact categories were then assessed. The modified parameters include the most important air pollutants and the amount of steam from boiler, which is used to assess the impact of boiler efficiency change.

2.4. Comparison of LCA results with those in the literature

The LCA results were compared with those of other MSWI studies in the literature. The most important parameters of each study were also listed to provide context for the results of this study. The comparison provided an overview of the state of art for incineration technology, but the studies cannot be compared in detail due to methodological differences.

2.5. Environmental impact assessment of in-use MSWI stocks in Chinese industrial parks

A vintage stock model was employed to quantify the cumulative environmental impact of in-use MSWI stocks in Chinese industrial parks during their remaining service lifetime, with defining 2014 as the baseline year. The model is illustrated in Fig. 4, and the key parameters are defined in Table 1.

In this section, the LCA results of the Lvzhou MSWI plant were used to estimate the cumulative life-cycle environmental impacts of all the in-use MSWI stocks in Chinese industrial parks. The heat output of the stocks is mainly in the form of steam. To use the vintage model, the LCA impacts per tonne of wet MSW were allocated to one MJ of steam output and electricity output. There are two mainstream allocation methods for CHP, exergy-based method (Rosen and Klemeš, 2008) and efficiency-based method (Aldrich et al., 2011). The allocation method employed in this study is the efficiency method, which considers the inefficiencies of MSWI system (Aldrich et al., 2011). The efficiency allocation method is also recommended in CHP guidance V1.0 issued by World Resources Institute (WRI, 2006). The environmental impacts corresponding to electricity output and steam output are formulated as Eqs. (1) and (2). For the Lvzhou MSWI plant, the efficiencies of steam and electricity are 75% and 22%, respectively, based on the investigation and statistics (CEC, 2009).

The results are then applied to the in-use stocks based on their characteristics. The annual electricity and heat outputs of an MSWI CHP plant are calculated using Eqs. (3) and (4). We assume that all the in-use stocks have an average serviceable lifetime of 20 years, which is the minimum lifetime for MSWI facilities according to Chinese design guidelines (MOC, 2009). With the base year of 2014, the remaining service lifetime could be derived by Eq. (5). Then life cycle impacts in each category are assessed considering the remaining lifetime of the stocks as Eq. (6).

\[
\begin{align*}
\text{EnvImp}_{Ele} &= \frac{\text{Electricity/EleEff}}{\text{Electricity/EleEff} + \text{Steam/SteEff}} \times \text{EnvImp}_{MSW} \tag{1}
\end{align*}
\]

\[
\begin{align*}
\text{EnvImp}_{Ste} &= \frac{\text{Steam/SteEff}}{\text{Electricity/EleEff} + \text{Steam/SteEff}} \times \text{EnvImp}_{MSW} \tag{2}
\end{align*}
\]

\[
\begin{align*}
\text{Electricity}_{ij} &= \text{Cap}_{ij} \times \text{WorkTime}_i \times (1 - \text{SelfUseRate}_i) \tag{3}
\end{align*}
\]

\[
\text{Steam}_{ij} = \text{Cap}_{ij} \times \text{WorkTime}_i \times (H/E)_i \times 3.6 \tag{4}
\]

\[
\text{RemTime}_{ij} = 20 - (2014 - \text{Vintage}_{ij}) \tag{5}
\]

Table 1
Definitions of key parameters and variables used in the vintage stock model.

| Parameter or variable | Definition |
|-----------------------|-----------|
| \( \text{Cap}_{ij} \)       | Capacity of the jth unit of the ith CHP plant (MW) |
| \( \text{WorkTime}_{ij} \)  | Annual working time of the ith plant (hour/a) |
| \( \text{SelfUseRate}_{ij} \) | Rate of self-use electricity in the ith plant |
| \( \text{Electricity}_{ij} \) | Annual electricity output (uploaded to power grid) of the jth unit of the ith plant (MWh/a) |
| \( \text{Steam}_{ij} \)    | Annual heat output (supplied to users) of the jth unit of the ith plant (GJ/a) |
| \( (H/E)_i \)        | Heat-to-electric ratio of the ith plant |
| \( \text{Vintage}_{ij} \)  | Vintage year of the jth unit of the ith plant |
| \( \text{RemTime}_{ij} \)  | Remaining lifetime of the jth unit of the ith plant from the base year of 2014 (a) |
| \( \text{EnvImp}_{MSW/Ele/Ste} \) | Life-cycle environmental impact of one tonne of wet MSW, or one MJ of electricity/steam output |
| \( \text{EleEff} \)      | Efficiency of fuel-to-electricity output of a MSWI plant |
| \( \text{SteEff} \)      | Efficiency of fuel-to-steam output of a MSWI plant |
| \( \text{LCImpact} \)    | Life-cycle environmental impact of the stocks during their remaining lifetime |

Fig. 4. Illustration of the vintage stock model for in-use MSWI facilities.

## Page 6

The MLSWI facilities in industrial parks were established since 2001, and their numbers have generally increased over time (see Fig. S4, Appendix B). The construction of MSWI units peaked in 2012 both in capacity (298 MW) and number (22). All units have an individual capacity between 3 and 30 MW. From the perspective of energy outputs, 76 of all the 197 units are CHP units, accounting for 42% of total capacity. Moreover, there are 150 units among all having clear information of boiler technology, among which 78 units are equipped with circulating fluidized bed boilers and the other 72 units equipped with grate boilers.

3.2. Environmental life-cycle assessment of the Lvzhou MSWI plant

Fig. 5 summarizes the LCIA results of the Lvzhou MSWI plant. It shows that the GWP, HTP and AP are negative values primarily due to the replacement of coal burning, while EP is positive. The direct emissions from MSW incineration and the environmental benefits of replaced coal-based energy are the leading contributors in all the impact categories. Other processes, such as coal production, truck transportation, hazardous waste landfilling, and replaced construction material by bottom ash, play a minor but noticeable role. The contributions of other processes are almost insignificant.

The environmental gain in terms of the GWP excluding biogenic \( \text{CO}_2 \) is encouraging but relatively low ( \(-110 \, \text{kgCO}_2 \, \text{eq.}\)) compared with those reported in related studies in Europe (Astrup et al., 2009). This result can be partially explained by the technology gap between an MSWI plant and a coal-fired plant. High pressure and temperature steam cannot be produced during waste incineration due to the corrosive nature of exhaust gas. This limitation is the main source of the low efficiency of an incineration plant (Ohnishi et al., 2018). The positive impact of MSWI facilities on mitigating climate change could be further enhanced if more energy was produced through efficiency improvements of incinerators and turbines. Another method of improving the energy recovery would be to upgrade the quality of the waste by adopting separation techniques to decrease the water content and improve the LHV.

Fig. 5 illustrates a significant environmental benefit for HTP with \(-127 \, \text{kg of 1,4 dichlorobenzene (DCB)}\) eq. This benefit is mainly contributed by the coal replacement and associated high emission levels of heavy metals (such as arsenic and nickel) during coal burning. For MSWI, the HTP impact primarily comes from the emission of dioxin, which is generally low due to adequate control technologies. Nevertheless, this result must be put into perspective.

The AP displays an overall negative value ( \(-0.204 \, \text{kg of SO}_2 \, \text{eq.}\)).

Coal burning releases significantly high levels of \( \text{SO}_2 \), which increases the AP, even if the facilities are equipped with desulfurization devices. The primary difference between the MSWI and coal burning lies in the sulfur content of fuel. Notably, the MSW has a lower concentration of sulfur than coal does.

The EP is positive but nearly zero ( \(0.0086 \, \text{kg of phosphate eq.}\)), which highlights the importance of the replaced energy and pollution control technologies. At the time of data collection, both the Lvzhou MSWI CHP and the Shangyu coal-fired CHP were not equipped with denitrification devices, and the \( \text{NO}_x \) emission per MJ of steam from boiler in Lvzhou MSWI is slightly lower than that in Shangyu coal-fired CHP. Additionally, the transportation of MSW and coal production for auxiliary fuel also produces significant amounts of \( \text{NO}_x \), which could be controlled with appropriate devices.

3.3. Sensitivity analysis of LCA results

A sensitivity analysis was conducted by varying steam from boiler and the emission of each major pollutant by 10%, and the results variation were presented in Table 2. The negative values mean that the variation of results was opposite to the parameter change. Notably, each impact category was affected most significantly by the amount of SFB, which was used for replaced energy by referencing the Shangyu coal-fired CHP. Moreover, \( \text{SO}_2 \) and \( \text{NO}_x \) emissions considerably influence the AP and EP impact categories. These relationships underline the importance of the incinerator efficiency and emission control technologies used to treat exhaust gas. The HTP category is less sensitive than the other categories because it depends on a larger range of pollutants that must be controlled separately.

3.4. Comparison of LCA results with those in the literature

A short review of the existing literature regarding the life cycle impacts of MSWI was presented in Table 3. Previous studies mainly focused on the GWP without considering the HTP. The differences among the GWP values of different cases underline the importance of how replaced energy is produced. In Central and Nordic Europe, MSW has approximately the same LHV, and the technology is similar; however, the LCA results drastically differ because of the energy mix with a high share of coal and hydro power in the two regions, respectively (Astrup et al., 2009). In the cases of Hangzhou, France, Thailand and Italy, the MSWI-derived electricity was employed to replace that from power grid, which is dominated by coal, nuclear, natural gas, and oil, respectively (Arena et al., 2003; Beylot and Villeneuve, 2013; Chaya and Gheewala, 2007; Havukainen et al., 2017). Although the local conditions are different, the results showed that the cleaner replaced energy is, the less environmental benefits MSWI will have. Especially, in the Hangzhou case, the net positive GWP was mainly due to the lack of GHG emission reductions from replaced heat production (Havukainen et al., 2017). Thus, the environmental impact of MSWI could be further improved if CHP was used to produce heat for industrial processes.

3.5. Cumulative environmental impacts of the in-use MSWI stocks during their remaining service lifetime

The statistical values of in-use MSWI stocks in Chinese industrial parks are listed in Table 4 (see detailed data in Appendix B). The time period considered is from 2015 to 2034, i.e., until all the in-use stocks of 2014 retire normally. According to the method described in Section 2.5, the total output of electricity and steam of the in-use MSWI stocks could be calculated as \( 603,172 \, \text{TJ} \) and \( 706,015 \, \text{TJ} \), respectively during their remaining lifetime. The national average efficiencies for electricity generation and heat supply are \( 38.5\% \) and \( 88.3\% \) in 2014, respectively (CEC, 2015). Accordingly, the replaced coal consumption during the remaining lifetime of the in-use stocks is \( 2,365,336 \, \text{TJ} \), equivalent to

## Page 7

2.9% of national coal consumption in 2014 (NBS, 2015).

As for the environmental impact generated by treating one tonne of wet MSW, the allocation rate of electricity and heat outputs is 84% and 16% on the basis of the efficiency method mentioned in Section 2.5 (Eqs. (1) and (2)). In the Lvzhou case, one tonne of wet MSW could produce 735 MJ of electricity and 480 MJ of steam, the environmental impact for electricity and steam was derived as presented in Table 5. Then the cumulative environmental impacts of the stocks during their

### Table 2

**Table 2** Sensitivity analysis of the LCA results.

| Parameter          | GWP incl. (%) | GWP excl. (%) | HTP (%) | AP (%) | EP (%) |
|-------------------|---------------|---------------|---------|-------|--------|
| MSWI plant        | 7.56          | 31.13         | 10.53   | 23.14 | -40.91 |
|                   | SO₂            | 0             | -5E-4   | -3.83 | 0      |
|                   | NOx            | 0             | -0.02   | -5.94 | 36.58  |
|                   | Dioxin         | 0             | -0.31   | 0     | 0      |
| Coal-fired        | CO₂            | -6.99         | 28.75   | 0     | 0      |
| CHP              | SO₂            | 0             | 0       | 2E-3  | 16.64  |
| plant            | NOx            | 0             | 0.02    | 6.10  | -37.60 |
|                   | Arsenic        | 0             | 4.64    | 0     | 0      |
|                   | Nickel         | 0             | 2.71    | 0     | 0      |

### Table 3

**Table 3** Summary of LCA studies of MSWI in the literature.

| Case          | Size (tonne/d) | Technology | Energy output | LHV (kJ/kg) | Coal (kg/t MSW) | GWP (kg CO₂eq.) | AP (kg SO₂) | EP (kg PO₄) | Source |
|----------------|----------------|-------------|---------------|-------------|-----------------|-----------------|-------------|-------------|-------|
| This study    | 2750           | CFB        | Electricity and steam | 4531 | 50 | -110 | -0.204 | 0.0086 | - |
| Hangzhou (China) | 560-1140 | CFB | Electricity and steam | 3900-4600 | 0-55 | 360 | -0.86 | -0.072 | Havukainen et al. (2017) |
| France         | Average level | - | Electricity and steam | 9284 | NA | 294 | 0.37 | NA | Beylot and Villeneuve (2013) |
| Thailand       | 250           | GF         | Electricity | 5163 | 0 | 273 | 2.73 | 0.354 | Chaya and Gheewala (2007) |
| Italy          | 400-2000      | GF         | Electricity | 8850 | 0 | 46 | -3.66 | NA | Arena et al. (2003) |
| Central Europe | Average level | - | Electricity and steam | 9900 | 0 | -967 | -282 | NA | Astrup et al. (2009) |
| Nordic Europe  | Average level | - | Electricity and steam | 9900 | 0 | -358 | -47 | NA | Astrup et al. (2009) |

Note: (1) The functional unit of the studies listed is all based on one tonne of wet MSW. (2) CFB = circulating fluidized bed and GF = grated firing. (3) The case with ‘+’ did not clarify whether GWP included biogenic CO₂, and the GWP of other cases did not include biogenic CO₂.

## Page 8

Table 5
Life-cycle environmental impact for in-use MSWI stocks in Chinese industrial parks.

| Impact category | GWP (incl) | GWP (excl) | HTP | AP | EP |
|------------------|------------|------------|-----|----|----|
|                  | kg CO₂eq.  | kg CO₂eq.  | kg DCBeq. | kg SO₂eq. | kg Phoseq. |
| 1 MJ of electricity | 0.514 | -0.125 | -0.145 | -2.33E-04 | 9.83E-06 |
| 1 MJ of steam | 0.151 | -0.0368 | -0.0426 | -6.87E-05 | 2.90E-06 |

| Impact category | GWP (incl) | GWP (excl) | HTP | AP | EP |
|------------------|------------|------------|-----|----|----|
|                  | kiloton CO₂eq. | kiloton CO₂eq. | kiloton DCBeq. | kiloton SO₂eq. | kiloton Phoseq. |
| Total electricity produced | 309,974 | -75,341 | -87,215 | -140.6 | 5.93 |
| Total steam produced | 106,933 | -25,991 | -30,087 | -48.5 | 2.05 |
| Sum of electricity and steam | 416,907 | -101,331 | -117,302 | -189.0 | 7.97 |
| Numerical interval when default values varied in [5%, 95%] percentile of real data | [321219, 5824610] | [-138167, -78074] | [-159944, -90379] | [-257.8, -145.6] | [6.14, 10.87] |
| Ratio of variation interval to original value | [77%, 136%] | | | | |

Note: Total electricity or steam produced refers to that produced by all the in-use MSWI stocks during remaining lifetime.

remaining lifetime could be estimated as in Table 5.

In the remaining service lifetime of the in-use MSWI stocks, the GWP (excl. biogenic), HTP and AP are negative values. Conversely, the EP is positive but small. This result implies that the in-use MSWI stocks in the industrial parks will have an overall positive environmental performance, particularly on GHG mitigation. To generate the same amount of electricity and steam outputs, the MSWI facilities can lead to a GHG emission reduction of 101.3 million tonne of CO₂ eq. compared with coal-fired facilities, which is equivalent to 0.9% of the national GHG emissions in 2012 (NDRC, 2017b). MSWI can also gain a reduction rate of 32% in GHG emission compared with coal firing, derived from the LCA results of Lvzhou and Shangyu CHP cases. With this transformation, only EP will slightly increase, and HTP will decrease significantly. Therefore, public worry regarding health risks should not be a barrier for facilitating MSWI.

Based on China's MSW management plan, the capacity of MSWI facilities is targeted to 7.5 GW by 2020, with a growth rate of 74% relative to the capacity in 2014 (NEA, 2016). Considering the median of the in-use MSWI stocks' remaining lifetime is 15 years, the replaced coal consumption by the MSWI stocks in-flows between 2015 and 2020 (also assuming 20-year lifetime and 55% of incremental capacity established in industrial parks) will be roughly equivalent (74% × 20 ÷ 15 = 0.99) to that of the in-use stocks in 2014. There is still more potentials to facilitate MSWI established in Chinese industrial parks to further mitigate coal dependence.

The uncertainty of the cumulative environmental impacts is primarily sourced from missing data points, which employed the median of real data as default values. Thus the default values would be varied simultaneously within [5%, 95%] percentile of real data to quantify the uncertainty. According to the Eqs. (3)–(6), the cumulative environmental impact is monotonously increasing or decreasing with SelfUseRateᵢ, (H/E)ᵢ, and RemTimeᵢ. Therefore, the end values, 5% and 95% percentiles of real data, were taken for the default values of missing data points to derive the valuation interval, as listed in Table 5. The variation intervals of environmental impacts are all in [77%, 136%] relative to the original values, which means relatively slight uncertainty of the results. Besides, every year increase in the service lifetime of in-use stocks was associated with 7.2% increase in all life-cycle environmental impacts. However, there is no retired MSWI facilities to get real data, because the first one was started since 2001 in the parks. Assuming a 20-year lifetime (minimum requirement in the national standard (MOC, 2009)) in the model is reasonable to present conservative results. Thus, the cumulative environmental impacts of the in-use MSWI stocks in industrial parks during their remaining lifetime are meaningful and robust as reference for decision making.

4. Conclusion

China has intensive industrial parks, which contribute to more than half of national industrial output value (MIIT, 2012). However, their energy infrastructure is highly coal-dependent (Guo et al., 2018). MSWI-driven CHP is a promising measure to both tackle the uprising solid waste associated with urbanization in China and mitigate the coal dependence in Chinese industrial parks. In the context of the grand plan of MSWI development and the public concerns, industrial parks are appropriate sites for MSWI facilities. In this study, for the first time to our best knowledge, we established the inventory of in-use MSWI stocks in ~1600 Chinese industrial parks. Our inventory has showed that more than half of total MSWI capacity in China has been located in industrial parks. The results of this study strengthened the positive life-cycle environmental impacts of in-use MSWI stocks in Chinese industrial parks, even compared with well-managed coal-fired CHP. Considering such practice has a promising economic benefit of GHG mitigation (Guo et al., 2016), MSWI facilities could be widely applied to reduce the coal dependence and environmental impact of Chinese industrial parks, also empower the parks to become a decomposer in local communities by addressing MSW issues.

Facilitating MSWI in industrial parks is also an effective way to improve the energy efficiency of MSWI by supplying steam to industrial processes because their demands are more stable than district heating. The advantage of CHP versus electricity generation only was not evaluated in this study, but the results primarily imply that the environmental benefits of MSWI could be further enhanced by additional emission reductions from replaced heat. Incentives for steam production and distribution to surrounding industries could be used to promote the industrial symbiosis in industrial parks. Moreover, MSWI should be embedded in sustainable energy strategies and industrial park planning.

Acknowledgements

The authors acknowledge the National Natural Science Foundation of China for their financial support through project 41671530 and 41471468. The authors acknowledge the Ministry of Education of China for their financial support through R&D projects (20130002110025). The authors acknowledge the Key Laboratory for Solid Waste Management and Environment Safety (Tsinghua University), Ministry of Education of China. The authors are grateful to all of the industrial parks for their assistance with interviews and data collection.

## Page 9

Appendixes A and B associated with this article can be found, in the online version, at https://doi.org/10.1016/j.resconrec.2018.05.018.ReferencesAldrich, R., Llauó, F.X., Puig, J., Mutjé, P., Pèlach, M.A., 2011. Allocation of GHG emissions in combined heat and power systems: a new proposal for considering inefficiencies of the system. J. Clean. Prod. 19, 1072-1079. Arena, U., Mastellone, M.L., Perugini, F., 2003. The environmental performance of alternative solid waste management options: a life cycle assessment study. Chem. Eng. J. 96, 207-222. Astrup, T., Møller, J., Fruergaard, T., Christensen, T.H., 2009. Incineration and co-combustion of waste: accounting of greenhouse gases and global warming contributions. Waste Manage. Res. 27, 789-799. Ayodele, T.R., Ogunjuyigbe, A.S.O., Alao, M.A., 2017. Life cycle assessment of waste-to-energy (WtE) technologies for electricity generation using municipal solid waste in Nigeria. Appl. Energy 201, 200-218. Beylot, A., Villeneuve, J., 2013. Environmental impacts of residual municipal solid waste incineration: a comparison of 110 French incinerators using a life cycle approach. Waste Manage. 33, 2781-2788. CEC (China Electricity Council), 2009. Statistical Data of Electricity Industry Development (2008). China Electricity Council, Beijing. CEC (China Electricity Council), 2015. Statistical Data of Electricity Industry Development (2014). China Electricity Council, Beijing. Chaya, W., Gheewala, S.H., 2007. Life cycle assessment of MSW-to-energy schemes in Thailand. J. Clean. Prod. 15, 1463-1468. Chen, D., Christensen, T.H., 2010. Life-cycle assessment (EASEWASTE) of two municipal solid waste incineration technologies in China. Waste Manage. Res. 28, 508-519. Chertow, M., 2000. Industrial symbiosis: literature and taxonomy. Annu. Rev. Energy Environ. 25, 313-337. Chertow, M., Park, J., 2015. Scholarship and Practice in Industrial Symbiosis: 1989-2014 in Taking Stock of Industrial Ecology. Springer International Publishing, pp. 87-116. Chertow, M.R., 2007. "Uncovering" industrial symbiosis. J. Ind. Ecol. 11, 11-30. Damgaard, A., Riber, C., Fruergaard, T., Hulgaard, T., Christensen, T.H., 2010. Life-cycle-assessment of the historical development of air pollution control and energy recovery in waste incineration. Waste Manage. 30, 1244-1250. Dong, J., Chi, Y., Zou, D., Fu, C., Huang, Q., Ni, M., 2014. Comparison of municipal solid waste treatment technologies from a life cycle perspective in China. Waste Manage. Res. 32, 13. Guo, Y., Tian, J., Chertow, M., Chen, L., 2016. Greenhouse gas mitigation in Chinese eco-industrial parks by targeting energy infrastructure: a vintage stock model. Environ. Sci. Technol. 50, 11403-11413. Guo, Y., Tian, J., Chertow, M., Chen, L., 2018. Exploring greenhouse gas-mitigation strategies in Chinese eco-industrial parks by targeting energy infrastructure stocks. J. Ind. Ecol. 22, 106-120. Havukainen, J., Zhan, M., Dong, J., Liikanen, M., Deviatkin, I., Li, X., Horttanainen, M., 2017. Environmental impact assessment of municipal solid waste management incorporating mechanical treatment of waste and incineration in Hangzhou, China. J. Clean. Prod. 141, 453-461. Huang, Y., Ning, Y., Zhang, T., Fei, Y., 2015. Public acceptance of waste incineration power plants in China: comparative case studies. Habitat Int. 47, 11-19. IPCC (Intergovernmental Panel on Climate Change), 2006. 2006 IPCC Guidelines for National Greenhouse Gas Inventories. (Accessed 6 January 2017). http://www.ipcc-nggip.iges.or.jp/public/2006gl/index.html. Liu, G., Hao, Y., Dong, L., Yang, Z., Zhang, Y., Ulgiati, S., 2017a. An energy-LCA analysis of municipal solid waste management. Resour. Conserv. Recycl. 120, 131-143. Liu, Y., Xing, P., Liu, J., 2017b. Environmental performance evaluation of different municipal solid waste management scenarios in China. Resour. Conserv. Recycl. 125, 98-106. Lombardi, L., Carnevale, E., Corti, A., 2015. A review of technologies and performances of thermal treatment systems for energy recovery from waste. Waste Manage. 37, 26-44. Maes, T., Eetvelde, G.V., Ras, E.D., Block, C., Pisman, A., Verhofstede, B., Vandendriessche, F., Vandevelde, L., 2011. Energy management on industrial parks in Flanders. Renew. Sustain. Energy Rev. 15, 1988-2005. MIIT (Ministry of Industry and Information Technology of China), 2012. Understanding the Plan of Industrial Transformation and Upgrading. pp. 2011-2015. (Accessed 1 March 2018). http://www.miit.gov.cn/n1146295/n1146562/n1146655/c3074561/content.html. MOC (Ministry of Construction of China), 2009. Technical Code for Municipal Waste Incineration Projects (CJJ90-2009). NBS (National Bureau of Statistics of China), 2015. Chinese Statistical Yearbook (2015). (Accessed 15 May 2017). http://www.stats.gov.cn/tjsj/ndsj/2015/indexch.htm. NBS (National Bureau of Statistics of China), 2016. Chinese Statistical Yearbook (2016). (Accessed 15 May 2017). http://www.stats.gov.cn/tjsj/ndsj/2016/indexch.htm. NDRC (National Development and Reform Commission of China), 2016. Regulations on Combined Heat and Power. (Accessed 15 January 2017). http://www.sdpc.gov.cn/zcfb/zcfbtz/201604/W020160418316712991268.pdf. NDRC (National Development and Reform Commission of China), 2017a. 13th Five-Year Plan of MSW Harmless Treatment Facilities Construction. (Accessed 1 May 2017). http://www.ndrc.gov.cn/zcfb/zcfbtz/201701/t20170122.836016.html. NDRC (National Development and Reform Commission of China), 2017b. Chinese First Biennial Update Report on Climate Change. (Accessed 1 May 2017). http://qhs.ndrc.gov.cn/dtjj/201701/W020170123346264208002.pdf. NEA (National Energy Administration of China), 2016. 13th Five-Year Plan of Bioenergy Development. (Accessed 15 June 2017). http://www.gov.cn/xinwen/2016-12/06/content 5143612.htm. Nie, Y., 2008. Development and prospects of municipal solid waste (MSW) incineration in China. Front. Environ. Sci. Eng. 2, 1-7. Ohnishi, S., Fujii, M., Ohata, M., Rokuta, I., Fujita, T., 2018. Efficient energy recovery through a combination of waste-to-energy systems for a low-carbon city. Resour. Conserv. Recycl. 128, 394-405. Rocco, M.V., Lucchio, A.D., Colombo, E., 2017. Exergy life cycle assessment of electricity production from waste-to-energy technology: a hybrid input-output approach. Appl. Energy 194, 832-844. Rosen, M.A., Klemeš, J., 2008. Allocating carbon dioxide emissions from cogeneration systems: descriptions of selected output-based methods. J. Clean. Prod. 16, 171-177. Sakr, D., Baas, L., El-Haggar, S., Huisingh, D., 2011. Critical success and limiting factors for eco-industrial parks: global trends and Egyptian context. J. Clean. Prod. 19, 1158-1169. Shi, H., Tian, J., Chen, L., 2012. China's quest for eco-industrial parks, part I: history and distinctiveness. J. Ind. Ecol. 16, 8-10. Thinkstep (GaBi Software-system and Database for Life Cycle Engineering). Copyright, TM, Leinfelden-Echterdingen, 2016. Udomsri, S., Martin, A.R., Martin, V., 2011. Thermally driven cooling coupled with municipal solid waste-fired power plant: application

