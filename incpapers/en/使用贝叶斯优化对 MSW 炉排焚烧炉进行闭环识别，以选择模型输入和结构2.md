## Page 1

CLOSED-LOOP IDENTIFICATION OF A MSW GRATE INCINERATOR USING BAYESIAN OPTIMIZATION FOR SELECTING MODEL INPUTS AND STRUCTURE

A PREPRINT

Johannes Lips
Institute of Combustion and Power Plant Technology
University of Stuttgart
Stuttgart, Germany
johannes.lips@ifk.uni-stuttgart.de

Stefan DeYoung
MARTIN GmbH für Umwelt- und Energietechnik
Munich, Germany

Max Schönsteiner
MARTIN GmbH für Umwelt- und Energietechnik
Munich, Germany

Hendrik Lens
Institute of Combustion and Power Plant Technology
University of Stuttgart
Stuttgart, Germany

December 20, 2023

ABSTRACT

The creation of low-order dynamic models for complex industrial systems is complicated by disturbances and limited sensor accuracy. This work presents a system identification procedure that uses machine learning methods and process knowledge to robustly identify a low-order closed-loop model of a municipal solid waste (MSW) grate incineration plant. These types of plants are known for their strong disturbances coming from fuel composition fluctuations. Using Bayesian optimization, the algorithm ranks and selects inputs from the available sensor data and chooses the model structure. This results in accurate models with low complexity while avoiding overfitting. The method is applied and validated using data of an industrial MSW incineration plant. The obtained models give excellent predictions and confidence intervals for the steam capacity and intermediate quantities such as supply air flow and flue gas temperature. The identified continuous-time models are fully given, and their step-response dynamics are discussed. The models can be used to develop model-based unit control schemes for grate incineration plants. The presented method shows great potential for the identification of over-actuated systems or disturbed systems with many sensors.

Keywords System identification · Municipal Solid Waste (MSW) incineration · Grate incineration · Dynamic process modeling · Bayesian Optimization

1 Introduction, Motivation and Objective

1.1 Introduction to MSW Grate Incineration

With the volume of generated municipal solid waste (MSW) globally increasing, MSW incineration offers a way to reduce the volume of waste, to thermally decompose its harmful and toxic compounds, and to recover energy released in the process as useful heat or electric power [Makarichi et al., 2018]. Grate incineration is a particularly common and well-established method for MSW incineration, as it is able to process large amounts of MSW without strong preprocessing (sorting/shredding). Although the technology behind MSW incinerators is similar, installations are often made to order and therefore vary in their specifications.

## Page 2

A typical setup of a grate incineration plant, including the main components and the main measured variables, is given in Fig. 1 and is described below. The MSW is moved from a storage bunker to a feed hopper by a crane (not depicted). From there, a ram feeder or stoker periodically pushes the waste onto the top of a moving grate. Depending on the layout of the plant, it is possible that there are multiple ram feeders and parallel grates. As the waste travels downwards on the grate, the combustion process, consisting of multiple process steps, including drying, pyrolysis, gasification, as well as fixed carbon and volatiles combustion, takes place. The main air supply, called primary air, is provided through the grate from below. Secondary air, which is required to improve volatiles combustion, is supplied through nozzles located in the walls above the grate. The steam generator, typically a drum boiler without reheating, cools the flue gas, which undergoes thorough flue gas cleaning before going through the stack. In a connected steam cycle (not shown), the generated steam is used to produce electricity or heat for industrial processes and district heating [Qin et al., 2008, Leskens et al., 2002].

The high-level manipulated variables in the process are the movement of the ram feeder, \( x_{\text{ram}} \), the volumetric flow rates of the primary and secondary air, \( \dot{V}_{\text{pa}} \) and \( \dot{V}_{\text{sa}} \), as well as the binary output ‘Grate ON’, which is true when the grate is moving and false when not. The speed at which the grate is moving and the distribution of the primary air under the grate could be added as additional manipulated variables. However, in this work, these are assumed to be part of a lower-level control loop and are not considered. The main controlled variables are (a) the live steam load (\( \dot{Q}_{\text{s}} \) in MW or as mass flow, \( \dot{m}_{\text{s}} \), in t/h) (b) and the volumetric oxygen fraction at the end of the boiler \( \varphi_{\text{dfg}}^{\text{O}_2} \), where the index dfg stands for dry flue gas. The temperature of the flue gas in the region above the secondary air inlet \( T_{\text{fg}} \) is also measured and controlled. This is necessary, as the temperature must be kept above \( 850^\circ \text{C} \) for at least 2 seconds after the last secondary air inlet, in order to destroy dioxins and other unburnt flue gas components [Qin et al., 2008]. Other measured variables include the preheated primary air temperature \( T_{\text{pa}} \), the volumetric carbon dioxide concentration at the boiler end \( \varphi_{\text{dfg}}^{\text{CO}_2} \) and the volumetric water concentration at boiler end \( \varphi_{\text{wfg}}^{\text{H}_2\text{O}} \) (with wfg standing for wet flue gas), as well as the live steam pressure \( p_{\text{s}} \) and temperature \( T_{\text{s}} \).

Although grate incineration robustly processes different types of waste, the continuously varying composition, moisture content, as well as the heating value of the fuel and the varying time constants in the process result in a highly nonlinear system with strong disturbances, causing large fluctuations in the controlled variables. Even in modern plants equipped with fast and accurate sensors and advanced MIMO control concepts, large deviations are common. For example,

## Page 3

peak deviations from steady-state setpoints from up to 10% for the steam load and up to 20% for the oxygen fraction setpoint were seen in the data analysed for this work (5 s resolution data).

The complexity of the process and the benefits associated with better control performance explain the persisting research in the field. Many high-quality, complex mathematical, first-principle, and CFD dynamic models for both biomass and waste grate incineration can be found in the literature [Magnanelli et al., 2020, Alobaid et al., 2018, Xia et al., 2020]. These models are used to improve the understanding of the process and to develop new combustion control concepts with improved performance.

1.2 Unit Control and Low-Order Models for MSW Grate Incineration

Traditionally, MSW incineration plants set their operating point corresponding to the waste throughput or heating demand, making them baseload power plants that are inflexible from the power system perspective. This mode of operation is not suited to the increasingly volatile production of renewable energy and the sector coupling that characterise modern energy systems.

A flexible operation method, either directly reacting to market price signals or as part of an optimized portfolio of generation units, would fit the needs of the energy system and increase possibilities for plant operators. Practically, this would mean that a superordinate control system continuously controls the operating point of the plant with respect to price signals or coordinated together with the operating points of other portfolio units, using methods such as those outlined for thermal power stations in [VDI/VDE-Gesellschaft Mess- und Automatisierungstechnik (GMA), 2003]. In order to use such model-based control approaches, low-order closed-loop plant models are needed.

The mentioned literature models do not qualify as model for this purpose. These models are generally formulated as a set of differential-algebraic equations (DAEs), possibly containing partial differential equations. However, model-based predictive control algorithms normally require a model that is based on ordinary differential equations (ODE). Complex models also come with a high computational cost and typically take the (in reality unknown) fuel composition as input. Linearization and model-order reduction (MOR) methods could be applied to find ODE formulations of the DAE models. The highly individual character of the layout of MSW incineration plants would, however, require a complex model for each plant on which the superordinate control system is applied. Even if linearization and MOR methods would result in useful low-order models, the modelling effort would therefore remain large for each new plant considered, when using a complex model as a starting point.

On the other hand, some research groups developed low-order models of grate incinerators that form a good basis for models suitable for unit control. Bauer et al. [2010] developed a low-order physics-based model for biomass grate incineration, which was successfully used in a model-predictive combustion controller [Kortela and Jamsa-Jounela, 2015]. This model takes the biomass inlet mass flow rate and moisture content as inputs. This is possible for biomass with known density and moisture content, but not for MSW.

The models created by Leskens et al. [2002] and Loos et al. [1996] consider MSW as fuel and do not require the fuel composition as input. Both used the MATLAB System Identification Toolbox [Ljung, 2023] to create models and obtained satisfactory results for the selected plant operating point. However, in order to gather the data for model creation, excitation signals were added to the controller outputs, disturbing regular plant operation, which would ideally be avoided. Also, the models did not attempt to capture any of the dynamics associated with the varying fuel composition, nor did they use additional available measurement signals to improve the model quality. Furthermore, the possibilities of system identification have evolved since the development of these models. Finally, these models only considered the main process behaviour and did not include the combustion controller. A controller model would need to be added to these models to obtain a closed-loop model, as is required by a superordinate controller used for unit control. It is not advisable to use the actual incineration controller implementation as part of the low-order model, because (a) the implementation might vary from plant to plant, risking an increased modelling effort, (b) the implementation might be highly nonlinear and complex, significantly increasing the complexity of the model, and (c) the implementation might not be available to the plant operator.

In summary, only few studies have looked into low-order modelling of MSW grate incineration, and both the physics-based and the system identification literature models are not readily applicable for unit control applications.

1.3 Research Objective and Innovation

The goal of this work is to develop a methodology with which low-order closed-loop MSW incineration models can be easily and robustly created for industrial MSW incineration plants using plant specifications and operational data. Such models can serve as a basis for a model-based superordinate unit control, allowing MSW incineration plants to advance from their traditional inflexible operation to more flexible operation methods, in accordance with the needs of a

## Page 4

modern energy system with high volatile renewable generation. The models can also offer insight into the current plant dynamics and the effects of disturbances in different plants, without requiring extensive modelling effort.

To this end, we examine MSW grate incineration by combining physics-based and system identification approaches in a way that, to the best of our knowledge, has not been done in the literature before. In order to achieve high model performance and obtain a robust method, we apply a new combination of modern expansions to traditional system identification, namely regularization, cross-validation, and hyperparameter tuning for model order and input selection through Bayesian optimization. For easy usage in industrial plants, the method only takes signals that are available in a typical MSW plant as input. The methodology is applied and validated using data from an industrial MSW incineration plant, and additional simulation responses with the identified models are presented to show the possibilities and limitations of the method. The proposed system identification method is robust against the strong disturbances in the system. Therefore, we believe it also has potential for system identification applications in other fields.

1.4 Paper Structure

This introduction is followed by a brief review of traditional system identification and an extensive discussion of the proposed new system identification procedure in Sec. 2. This discussion is intentionally kept general (that is, not specific to the MSW incineration application) to allow readers to easily apply the method to other applications. In the Modelling section (Sec. 3), the available plant measurement data is introduced, and its preprocessing is discussed before constructing two distinct models, both using the extended system identification procedure. For each of the models, both the model setup and individual validation results are presented in dedicated subsections. The full models are given in A. The models are compared and discussed in the Discussion section (Sec. 4). That section also presents step responses illustrating the system’s dynamic behaviour, which provide insight into the system and possible applications of the models. A Final Remarks paragraph (Sec. 5) concludes the work.

2 System Identification Procedure

2.1 Traditional System Identification Procedure

Following the notation introduced by Ljung et al. [2020], we consider a single experiment consisting of \(N\) consecutive time domain observations of measurement data \((u, y)\), as well as a model \(\mathcal{M}(\theta)\) with parameters \(\theta\) taken from the model class

\[
\mathcal{M} = \{\mathcal{M}(\theta) | \theta \in D_{\theta}\} ,
\]

with \(D_{\theta}\) the domain of the parameter space. The output of the model, \(\hat{y}(t|\theta)\), is obtained by applying the model \(\mathcal{M}(\theta)\) to the input \(u\).

For the given waste incineration process, a so-called process model with up to three real poles and a time delay,

\[
G_{\vartheta}(s) = \frac{K_{\mathrm{p}} e^{-sT_{\mathrm{d}}}}{\prod_{i=1}^{3} 1 + sT_{\mathrm{p}i}} \Big| \vartheta = [K_{\mathrm{p}} \ T_{\mathrm{d}} \ T_{\mathrm{p}1} \ T_{\mathrm{p}2} \ T_{\mathrm{p}3}] ,
\]

is used as general structure for model class \(\mathcal{M}\). For a system with \(n\) inputs and a single output, the resulting model class is

\[
\mathcal{M} = \left\{[G_{\vartheta_{1}} \ G_{\vartheta_{2}} \ \ldots \ G_{\vartheta_{n}}] \Big| \theta = [\vartheta_{1} \ \vartheta_{2} \ \ldots \ \vartheta_{n}] \in D_{\theta} \right\} .
\]

We introduce the mean squared error, MSE, as

\[
\mathrm{MSE}(\theta) = \frac{1}{N} \sum_{t=1}^{N} (y(t) - \hat{y}(t|\theta))^{2} .
\]

The coefficient-of-determination, \(\mathrm{R}^{2}\), is a performance metric which is easy to interpret and can be related to the MSE as

\[
\mathrm{R}^{2}(\theta) = 1 - \frac{\mathrm{MSE}(\theta)}{\frac{1}{N} \sum_{t=1}^{N} (y(t) - \bar{y})^{2}} .
\]

with \(\bar{y}\) the mean value of \(y\) in the observed data.

## Page 5

In system identification, we are interested in the optimal parameters \(\hat{\theta}\) and the corresponding optimal model \(\mathcal{M}(\hat{\theta})\) within the model class \(\mathcal{M}\). The optimum is expressed as

\[
\hat{\theta} = \underset{\theta \in D_{\theta}}{\operatorname{argmin}} \operatorname{MSE}(\theta)
\]  

and can be found using the System Identification Toolbox in MATLAB [Ljung, 2023]. To evaluate whether the identified model performs well in general, one can evaluate \(\mathbb{R}^2\) and MSE on an unseen dataset.

### 2.2 SysID-HP: System Identification Procedure with Hyperparameter Tuning

The complexity of the waste incineration system and high disturbances cause the traditional system identification procedure to fail, resulting in a high MSE on unseen data. This failure can be due to

1. **underfitting** (bias error): \(\mathcal{M}\) is too restrictive and does not contain any model that represents the true system with sufficient accuracy;
2. **overfitting** (variance error): \(\mathcal{M}(\hat{\theta})\) was obtained by fitting not only the true system behaviour, but also the (stochastic) noise and disturbances, leading to higher MSE for validation data than for training data.

Ideally, the model class is general enough to identify the true system dynamics accurately without additional degrees of freedom in \(D_{\theta}\) that could be used to (falsely) identify noise and disturbances as part of the system dynamics.

A lot of research deals with the bias/variance trade-off problem in system identification. Without trying to give a full overview, we mention some noteworthy studies and advancements that inspired this work. Regularization with various kernels is often applied, for example by Khosravi et al. [2020]. Taxx et al. [2021] have discussed model order selection in system identification, with a focus on robust control applications. Sena et al. [2021] have used Bayesian optimization to select the model order and the number of memory taps of a Volterra filter for the nonlinear system identification of optical transmitter filters. Kivits and Van den Hof [2019] have presented an undirected graph-based approach as an alternative to the classical directional system identification. This approach can help to combine physical system knowledge with system identification and to select the correct inputs for system identification in a classical sense.

The goal of this work is to deal with the bias/variance trade-off problem effectively for the described over-actuated disturbed MSW incineration system. The resulting procedure should be easily applicable in industrial applications. The procedure should also stay close to the traditional system identification that is known by practitioners and results in interpretable models.

The measures taken to improve the system identification performance are now formulated in terms of the changes in over- and underfitting aimed for. The hyperparameters (tuneable parameters which are superimposed on the system identification) that are introduced are mentioned.

## Page 6

The choice of model class structure is essential for reducing over- and underfitting. The broad model class presented in Eqs. (2) and (3) is used. For the MSW incineration system identification, the domain of the time constants was limited to

\[
\forall i: T_{pi} \leq T_{p,\text{max}} = 10^4 \text{s},
\]

which was chosen as a time constant significantly larger than any of the dynamic effects that can be expected based on knowledge of the system. For each input, the number of poles in Eq. (2) is a hyperparameter.

Additional inputs allow additional parts of the system dynamics to be identified. By selectively extending the model class \(\mathcal{M}\), this reduces underfitting. However, the inclusion of irrelevant inputs can increase overfitting. For each signal, the binary variable that decides whether to use the signal as model input is a hyperparameter.

Sequential system identification, used, e.g., by Loos et al. [1996], aims to correctly attribute system dynamics to input signals by performing multiple consecutive stages of system identification. Instead of identifying all models \(G\) in Eq. (3) at once, the inputs are ranked and split to be used sequentially. In the first stage, only a selection of inputs is used. In the second stage, the already-identified parts remain unchanged and additional inputs are added, etc. This reduces the number of degrees of freedom at any time in the identification algorithm and has proven effective in reducing overfitting [Loos et al., 1996]. In this work, three sequential stages are used. For each input, the stage number in which the input is considered for the first time is a hyperparameter. If it is known that a certain input is responsible for a major part of the system dynamics, it is always part of the first stage.

\(L_2\)-Regularization reduces overfitting by adding a penalty term of the form \(\lambda \|\theta\|^2\) to Eq. (6). This penalizes large \(\theta\) values, reducing the complexity of the model [Ljung, 2010]. For each stage, \(\lambda\) is a hyperparameter.

A low MSE can be obtained if the sweet spot between overfitting and underfitting is found. This requires good hyperparameter tuning, which can be defined as the tuning of hyperparameters \(\eta\) influencing the model class structure or system identification optimization aiming to find

\[
\hat{\eta} = \arg\min_{\eta \in D_{\eta}} J(\eta).
\]

In this equation, \(D_{\eta}\) is the domain of \(\eta\). The procedure used to tune the hyperparameters is illustrated in Fig. 2 and described below.

A prerequisite for hyperparameter tuning in this context is a performance metric which reflects the model performance on unseen data. \(K\)-fold cross-validation is a popular method through which such metrics can be obtained [Arlot and Celisse, 2010]. Given a set \(\mathcal{E}\) of \(N_E\) experiments which are available for system identification, divide the experiments in \(K\) groups or folds, each group \(k\) containing experiments \(\mathcal{E}_k\). For each fold \(k \in \mathcal{K} = \{1, \ldots, K\}\), find the optimal model \(\mathcal{M}(\hat{\theta}_k^\eta)\) with

\[
\hat{\theta}_k^\eta = \arg\min_{\theta \in D_{\theta}} \sum_{i \in \mathcal{E} \setminus \mathcal{E}_k} \text{MSE}(\theta|\eta) \big|_i,
\]

in which \(\text{MSE}(\theta|\eta) \big|_i\) is the evaluation of MSE for experiment \(i\) using parameters \(\theta\) and hyperparameters \(\eta\). The evaluation metric \(J(\eta)\) is defined as

\[
J(\eta) = \frac{1}{N_E} \sum_{k \in \mathcal{K}} \sum_{i \in \mathcal{E}_k} \text{MSE}(\hat{\theta}_k^\eta|\eta) \big|_i.
\]

Note that using \(K\)-fold cross-validation means that the optimization in Eq. (9) needs to be done \(K\) times, significantly increasing the evaluation time of the algorithm.

There are several methods for tuning hyperparameters, the most naive being grid search or random search, which test several sets of hyperparameters in a structured or random way. If the computational cost of the underlying optimization is small and the hyperparameter space \(D_{\eta}\) is low-dimensional with limited domain, these approaches are suitable. The problem we consider, a multi-input system identification procedure of a complex system, has an expensive optimization function and \(D_{\eta}\) is high-dimensional, with a large domain in some dimensions. This makes naive search algorithms inefficient. A more intelligent approach would use the already observed locations in \(D_{\eta}\) and the observations made, which can be summarized as \(\mathcal{D} = \{(\eta, J(\eta)) \}\), to determine the next \(\eta\) to evaluate.

Bayesian Optimization (BO) is a method that uses past observations to select the new observation point. It approaches the hyperparameter tuning task (8) as an optimization problem. BO has been successfully applied in related fields, such as controller tuning [Brunzema et al., 2022]. In BO, the objective function \(J(\eta)\) is modelled as a Gaussian process (GP) \(\tilde{J}(\eta|\mathcal{D})\) with \(\mathcal{D}\) the set of past observation points and observed \(J(\eta)\) [Garnett, 2023]. Based on the GP, an acquisition

## Page 7

function \(\alpha\) is constructed, whose maximum dictates the next location in \(D_{\eta}\) to observe. The acquisition function contains a trade-off between exploiting regions of \(D_{\eta}\) in which the expected value of \(\tilde{J}(\eta | \mathcal{D})\) is low, so that \(J(\eta)\) is probably good, and exploring regions in which \(\tilde{J}(\eta | \mathcal{D})\) has high uncertainty, so that \(J(\eta)\) is possibly good. The BO algorithm is summarized in Algorithm 1.

Algorithm 1 Bayesian Optimization algorithm [Garnett, 2023].

Require: Initial dataset \(\mathcal{D}\) can be empty

1: \(\tilde{J}_{\eta} \leftarrow \infty\)

2: repeat

3: Update GP \(\tilde{J}\) and acquisition function \(\alpha\)

4: \(\eta \leftarrow \arg \max_{\eta' \in D_{\eta}} \alpha (\eta' | \mathcal{D})\) get next location

5: \(J_{\eta} \leftarrow J(\eta)\) observe location (Eq. (10))

6: \(\mathcal{D} \leftarrow \mathcal{D} \cup \{(\eta, J_{\eta})\}\) update dataset

7: if \(J_{\eta} < \tilde{J}_{\eta}\): \(\left(\hat{\eta}, \tilde{J}_{\eta}\right) \leftarrow (\eta, J_{\eta})\) update best location

8: until termination condition e.g. max iterations

9: return \(\hat{\eta}\)

Although BO introduces an additional computational cost for the construction and evaluation of the Gaussian process and acquisition function, this cost is low compared to the cost to evaluate \(J\), so that the targeted search for \(\hat{\eta}\) is computationally less expensive than a naive search algorithm. By choosing a maximum number of 300 iterations as a termination condition, we ensure that the process could be completed in under 10 hours on a standard personal computer. The BO hyperparameter tuning is implemented using built-in MATLAB functions, with the default ARD Matern 5/2 kernel for the Gaussian process and the ‘Expected Improvement’ acquisition function \(\alpha (\eta | \mathcal{D})\), which evaluates how much the optimization objective \(J\) is likely to improve if the next evaluation is done at \(\eta\) given \(\mathcal{D}\) [The MathWorks Inc., 2023]. The MATLAB implementation allows for evaluating additional constraint functions, for example, to check the feasibility of a solution. As a feasibility constraint, Eq. (7) was implemented; if the optimal model at the observation location has a pole with value \(T_{\text{p,max}}\), the observation location is marked as infeasible.

3 Model

Two models of the MSW grate incineration plant are created. The first one, called Basic Model, applies the described system identification procedure with hyperparameter tuning (SysID-HP) a single time on the complete closed-loop system. The second model divides the system into multiple connected subsystems that represent parts of the process. Most of the subsystems are identified using the SysID-HP method, some make use of algebraic equations instead. The resulting model is called Comprehensive Model, as it offers more insight in the process by providing additional intermediate physical quantities as extra outputs. Because the goal of the models is low-order modelling for unit control purposes, the models focus on the steam load dynamics. The complete models are given in A.

3.1 Plant Data and Data Preprocessing

Measurement data was available from a MSW plant in Europe with a rated steam capacity of 32.2 MW at 50 bar and 430 °C. All signals discussed in the Introduction and given in Fig. 1 are available for 10 consecutive days in 5 s resolution. The plant varies its operating point in a daily rhythm, between a steam load of 90 to 100 % during the day and a part load of circa 65 % during the night. Since the setpoint is changed manually by the plant operator, the exact transition between the regimes varies from day to day, sometimes consisting of a few large setpoint changes, sometimes of several small changes spread over a large or a small time span. Minor changes to the \(\varphi_{\text{def}}^{\text{O}_2}\) setpoint (also operated manually) often occur together with a change in the setpoint of the steam load. The dynamics associated with these \(\varphi_{\text{def}}^{\text{O}_2}\) setpoint changes can not be observed separately. Therefore, the \(\varphi_{\text{def}}^{\text{O}_2}\) setpoint is not considered as input in this work.

The frequent changes in the load setpoint make the data particularly suitable for testing the proposed system identification method. It should be noted that this operation method is not common for waste incineration plants, which, if sufficient waste is available and no regulatory restrictions apply, normally run continuously at full load. However, any waste incineration plants could ramp up and down the steam load, providing data similar to the available data. Also, the high-load parts of start-up and shut-down processes can provide similar data, if the auxiliary burners of the plant are not in operation.

## Page 8

Data standardization of the form  

\[x^{*} = \frac{x - \bar{x}}{\max (x) - \min (x)} \quad (11)\]  

is used for all measurement signals. Not only does this compensate offsets, it also maps all signals to a similar range, avoiding signals with a larger magnitude from dominating the MSE.  

The dataset needs to be split into multiple experiments, which are assigned to two groups, the training data and the test data, in agreement with Fig. 2. The data is split and assigned as follows:  

1. The data is split automatically based on the steam load setpoint, splitting 10 minutes before a major setpoint change, resulting in 27 experiments.  

2. The experiments are randomly split in 20 training and 7 validation experiments.  

3. The training experiments are randomly split into \(K = 5\) groups for cross-validation, so that each group consists of 4 experiments.  

The measurement of the position of the ram feeder, \(x_{\mathrm{ram}}\) , is transformed to a variable proportional to the volumetric fuel flow, \(\dot{V}_{\mathrm{fuel}}\) . The position of the ram varies periodically between far from and close to the grate. We split this movement in periods which start when the ram feeder is at its farthest point from the grate at time \(t_i\) . \(t_{i + 1}\) is the next time such a minimum position is observed. The volumetric fuel flow can then be approximated from \(x_{\mathrm{ram}}\) and the surface area of the ram, \(A_{\mathrm{ram}}\) , as  

\[\dot{V}_{\mathrm{fuel}}(t) = A_{\mathrm{ram}}\frac{\max_{\tau \in [t_i,t_{i + 1}]}(x_{\mathrm{ram}}(\tau)) - x_{\mathrm{ram}}(t_i)}{t_{i + 1} - t_i} \quad (12)\]  

Because of the data standardization (Eq. (11)), it is not necessary to know \(A_{\mathrm{ram}}\) to be able to use \(\dot{V}_{\mathrm{fuel}}\) . Due to the varying density of the waste, the identified correlation cannot be extended to the fuel mass flow. The reference plant has two parallel ram feeders, so that \(\dot{V}_{\mathrm{fuel}}\) is calculated for each ram feeder individually, and the average \(\dot{V}_{\mathrm{fuel}}\) is used.  

The steam load of the plant can be expressed as the mass flow rate, \(\dot{m}_{\mathrm{s}}\) , or the thermal power, \(\dot{Q}_{\mathrm{s}}\) . The two are related through  

\[\dot{Q}_{\mathrm{s}} = \dot{m}_{\mathrm{s}}\left(h_{\mathrm{s}} - h_{\mathrm{feedwater}}\right). \quad (13)\]  

The thermal power formulation is used in this work, because it is more robust, as the nonlinear dependency of the water enthalpy on pressure and temperature is compensated. An additional advantage of using \(\dot{Q}_{\mathrm{s}}\) instead of \(\dot{m}_{\mathrm{s}}\) is the generalizability of the approach, as \(\dot{Q}_{\mathrm{s}}\) will be less sensitive to changes in operating mode (for example, between plants which have sliding pressure and constant pressure mode).  

### 3.2 Basic Model  

#### 3.2.1 Setup  

The basis of the system to be identified is  

\[\dot{Q}_{\mathrm{s}} = G\left(\dot{Q}_{\mathrm{s,SP}}\right). \quad (14)\]  

From our knowledge of the process, variables that might influence the system are made available as system inputs, which the SysID-HP might choose to use. The fuel composition is known to be a disturbance with a strong effect on the steam load. Although not measured, information about the composition of the fuel on the grate is contained in the volumetric concentration measurements of the flue gas at the end of the boiler. The measured concentrations of \(\mathrm{CO}_{2}\) , \(\mathrm{H}_{2}\mathrm{O}\) , and \(\mathrm{O}_{2}\) are linked to the combustion processes shortly before, and the \(\mathrm{H}_{2}\mathrm{O}\) measurement is also related to the fuel drying process. If steady-state conditions were present, these measurements, in combination with air flow measurements, could be used to determine the fuel composition [David et al., 2023]. Dynamically, this is not possible. However, \(\phi_{\mathrm{dfg}}^{\mathrm{CO}_{2}}\) , \(\phi_{\mathrm{wfg}}^{\mathrm{H}_{2}\mathrm{O}}\) and \(\phi_{\mathrm{dfg}}^{\mathrm{O}_{2}}\) still contain additional information about the current combustion process, under the assumption that the transport time of the flue gas between the grate and the boiler end is small compared to the time span in which the fuel composition on the grate undergoes significant changes. This assumption is justified, considering that the residence time of the solids on the grate is typically between half an hour and one hour [Buekens, 2013]. It is also known that the temperature of the preheated primary air \(T_{\mathrm{pa}}\) has an effect on the fuel drying process and the steam load.

## Page 9

The resulting system to be identified is given as

\[
\dot{Q}_s = G \left( \dot{Q}_{s,SP}, T_{pa}, \varphi_{\text{wfg}}^{H_2O}, \varphi_{\text{dfg}}^{CO_2}, \varphi_{\text{dfg}}^{O_2} \right) \tag{15a}
\]

\[
= G \left( \dot{Q}_{s,SP}, \delta \right), \tag{15b}
\]

in which \(\delta\) summarizes the additional inputs.

### 3.2.2 Results

The SysID-HP procedure was run and found the best performance using all 5 inputs in a single stage, with one pole for inputs \(\dot{Q}_{s,SP}, T_{pa}\) and \(\varphi_{\text{dfg}}^{O_2}\) and two poles for \(\varphi_{\text{wfg}}^{H_2O}\) and \(\varphi_{\text{dfg}}^{CO_2}\). The resulting \(R^2\) was 91.9% on the training and 91.5% on the test data, showing that the presented procedure is well suited for this complex system. The resulting output for one of the seven test/validation experiments is shown in Fig. 3. It is seen that the general behaviour of the complex system is well-modelled. Based on the covariance of the estimated system parameters, the 95% confidence interval of the identified system is also shown, which always encompasses the measured signal.

![Figure 3: Validation experiment 1/7. Top: dimensionless steam load setpoint. Bottom: measured steam load and Basic Model output with 95% confidence interval.](image)

Depending on the application, one might be interested in using the model as a multistep ahead predictor, in which case the additional model inputs \(\delta\) would not be available for the time within the prediction horizon. In this case, a good estimate is to use a rolling mean of previous \(\delta\) measurements as input. One could also leave out the influence of the additional inputs \(\delta\) completely, by setting the standardized input to 0.

### 3.3 Comprehensive Model

#### 3.3.1 Setup

A disadvantage of the Basic Model is the lack of insight in the process, notably the lack of information about the flue gas parameters \(T_{\text{fg}}\) and \(\dot{m}_{\text{fg}}\). It is possible to extend the Basic Model to include these and other variables of interest as additional outputs. However, with the used process model structure (Eqs. (2), (3)), there would not be any coupling between the outputs. This might lead to unphysical results and would not make optimal use of the available measurement signals. State-space models could overcome this problem, but introduce a large amount of extra degrees of freedom, increasing the risk of overfitting. This was observed when attempting identification using state-space models.

---

1 Dimensionless means relative to a reference value; a dimensionless value of 1 corresponds to the reference value. See Table 1 for the used references.

## Page 10

As an alternative, it is possible to use measurements taken at different locations in the process to identify different subprocesses, after which these can be coupled in series. Dynamically, the behaviour of the closed-loop plant can be split into the incineration controller, the fuel and air supply, the heat release, and the steam generation. These subprocesses and their inputs and outputs are illustrated schematically in Fig. 4. Due to the availability of signals in the closed-loop identification setup, the controller cannot be identified separately, but can be identified together with the fuel and air supply.

The models for each output of the subprocesses can be found using the SysID-HP method. Knowledge of the physical system can sometimes be used instead, to algebraically formulate the output quantity as a function of the input or to construct additional meaningful inputs from available signals.

The volumetric fuel flow, which is an output of the first subprocess, would be proportional to the steam load setpoint if fuel properties were constant. It can be modelled as

\[
\dot{V}_{\text{fuel}} = K_{\text{P}} \dot{Q}_{\text{s,SP}} + \Delta \dot{V}_{\text{fuel}},
\]

(16)

in which \( K_{\text{P}} \) is a proportionality constant that can be identified and \( \Delta \dot{V}_{\text{fuel}} \) contains deviations from the proportional relationship, which originate from the unknown variations of fuel properties and variations in the stoker efficiency (which could be expressed as variations in effective \( A_{\text{ram}} \) in Eq. (12)).

The flue gas mass flow rate \( \dot{m}_{\text{fg}} \) can also be expressed algebraically in function of measurement signals. This is done by balancing the volumetric flow rates of the air with the flue gas concentration measurements, similar to the balancing done by Beckmann et al. [2005]. This requires the assumption that the dynamics of air and flue gas travelling through, respectively, the grate and the boiler, are fast compared with the main system dynamics (the incineration process and heat transfer in the steam generator). The air at the inlet is taken as a mixture of \( O_2 \) and \( N_2 \), which is assumed to be inert, and it is assumed that the only substantial constituents of the flue gas are \( N_2 \), \( O_2 \), \( CO_2 \), and \( H_2O \), so that

\[
\varphi_{\text{wfg}}^{N_2} = 1 - \varphi_{\text{wfg}}^{H_2O} - \varphi_{\text{wfg}}^{O_2} - \varphi_{\text{wfg}}^{CO_2},
\]

(17)

in which the wet flue gas concentration of \( O_2 \) is calculated as

\[
\varphi_{\text{wfg}}^{O_2} = \varphi_{\text{dfg}}^{O_2} \left( 1 - \varphi_{\text{wfg}}^{H_2O} \right)
\]

(18)

and analogously for \( CO_2 \). The wet flue gas volumetric flow rate under standard conditions, \( \dot{V}_{\text{fg}} \) and the flue gas mass flow are given by

\[
\dot{V}_{\text{fg}} = \frac{\varphi_{\text{air}}^{N_2}}{\varphi_{\text{wfg}}^{N_2}} \left( \dot{V}_{\text{pa}} + \dot{V}_{\text{sa}} \right),
\]

(19)

\[
\dot{m}_{\text{fg}} = \dot{V}_{\text{fg}} V_{\text{m}} \sum_{i \in \{N_2, O_2, H_2O, CO_2\}} \varphi_{\text{wfg}}^{i} \text{MM}_i.
\]

(20)

Here, \( \text{MM}_i \) is the molar mass of component \( i \) and \( V_{\text{m}} \) is the molar volume of an ideal gas under standard conditions. This algebraic method does not need any parametrization and can be used without having a measurement of \( \dot{m}_{\text{fg}} \) available.

Additional inputs are made available to the SysID-HP procedure, as was done for the Basic Model. Because the volumetric flue gas concentrations \( \varphi_{\text{dfg}}^{CO_2} \), \( \varphi_{\text{wfg}}^{H_2O} \), and \( \varphi_{\text{dfg}}^{O_2} \) contain information about the fuel properties in the combustion process, they are taken as inputs for the ‘heat release’-subprocess. They are also taken as inputs for the first subprocess,

## Page 11

where the controller might have access to these measurements and could act on them. The primary air temperature, \( T_{\text{pa}} \), which can influence the combustion processes, is also taken as an additional input for these subprocesses. For the 'steam generation'-subprocess, a different additional input, namely,  

\[\Gamma = T_{\mathrm{fg}} \dot{m}_{\mathrm{fg}}, \quad (21)\]  

is available. This is motivated based on the relation  

\[\begin{array}{rl} & {\dot{Q}_{\mathrm{s}} = \Delta h_{\mathrm{s}} \dot{m}_{\mathrm{s}}}\\ & {\qquad = \Delta h_{\mathrm{wfg}} \dot{m}_{\mathrm{fg}}}\\ & {\qquad = c_{\mathrm{p}} \left(T_{\mathrm{wfg,in}} - T_{\mathrm{wfg,out}}\right) \dot{m}_{\mathrm{fg}},} \end{array} \quad (22b)\]  

in which \(c_{\mathrm{p}}\) is the average specific heat capacity of the flue gas and indices 'in' and 'out' stand for the beginning and ending of the flue gas passes in the steam generator. In Eq. (22), the product of the flue gas temperature and mass flow rate is proportional to \(\dot{Q}_{\mathrm{s}}\), motivating the use of \(\Gamma\).  

### 3.3.2 Results  

The SysID-HP procedure was performed for all outputs of the different subprocesses shown in Fig. 4, except for the volumetric fuel flow, for which Eq. (16) was parametrized, and the flue gas mass flow, for which Eq. (20) was used. For each of the identified models, the SysID-HP found hyperparameter combinations that perform significantly better than the combinations that were provided to the BO algorithm (Algorithm 1) as the initial data set \(\mathcal{D}\). The initial dataset consisted of educated guesses, ranging from very simple models with few of the available inputs used to elaborate models, such as second-order systems, for all available inputs. Some optimal models did not include all available inputs or used multiple stages. This shows that the procedure correctly selects and ranks inputs. If desired, the number of used inputs can be further reduced by reducing the maximum allowed time constant in Eq. (7).  

Model performance metrics for the Subprocess Models, as well as for the Basic and complete Comprehensive Model (the complete configuration shown in Fig. 4), are shown in Table 1. It is seen that the Comprehensive Model is slightly inferior to the Basic Model with respect to overall performance. However, the Subprocess identification works very well considering the complexity of the process and disturbance influences. The overall high \(R^2\) and low MSE indicate that there is no underfitting. The small differences in performance between the training and the test data indicate that there is no overfitting either.  

Table 1: Model performance metrics for Basic and Comprehensive (Comp.) Model, as well as for the Comp. Subprocess Models. The MSE is given for the standardized variables (Eq.(11)).   

<table><td rowspan="2"><td colspan="2">Estimation<td colspan="2">ValidationMSE [-]R² [%]MSE [-]R² [%]Basic2.46·10⁻³91.912.61·10⁻³91.53Comp.3.96·10⁻³87.363.71·10⁻³88.12Vpa3.69·10⁻³72.333.76·10⁻³70.87Vsa3.84·10⁻³76.594.99·10⁻³71.87Tfg3.81·10⁻³76.944.27·10⁻³81.52Q&#x27;s2.72·10⁻³90.913.40·10⁻³89.30</table>  

The first and second subprocess identifications perform the worst and have the largest performance differences between estimation and validation. This can be explained by the strong nonlinearities in these processes that contain the incineration processes and controller. The steam generator subprocess is less complex. This is reflected in better performance of the identified system. It is remarkable that the performance of the complete comprehensive model is similarly good as the last subprocess. This can be explained by the low-pass behaviour of the last subprocess. Thanks to the inertia of the steam generator, fast fluctuations or inaccuracies of the previous subprocesses are smoothed out.  

The performance of the Comprehensive Model subprocesses is also illustrated for one validation experiment in Fig. 5. It is clear that the models capture the main dynamics of each of the subprocesses. The fast dynamics in the volumetric air flows are not captured by the models. These dynamics might be associated with soot blowing and cannot be modelled with the model inputs used. The 95% confidence interval of these models does encompass most of the measured points. The furnace temperature and steam load, shown in Fig. 5, have significantly smaller confidence intervals than the air flow models, also encompassing most of the measurements. This shows that the identification procedure works excellently for the identified processes: both the model prediction and the confidence interval are meaningful for unseen validation (i.e. test) data. It can also be seen that some fast dynamics are captured, which is thanks to the additional inputs considered in the identification procedure.

## Page 12

Figure 5: Validation results comparing the dimensionless Comprehensive Subprocess Model outputs and confidence intervals with corresponding measurements (validation experiment 1/7).

## Page 13

## 4 Model Comparison and Discussion

All models are successful in predicting their respective outputs, as seen in Table 1, Fig. 3 and Fig. 5. They also provide significant confidence intervals, conveying information about the uncertainty associated with the varying fuel composition and the process itself.

![Validation results showing the dimensionless steam load setpoint, corresponding measurement and the output of both the Basic and the complete Comprehensive Model (validation experiment 1/7).](image)

Validation results of both the Basic and Comprehensive Model are shown in Fig. 6, together with the setpoint and measurement of the steam load. Both models agree well with the measurement data and give very similar results, both at times with major setpoint changes and times when disturbances dominate the dynamic behaviour. The similar performance indicates that the coupling of multiple subprocesses using process knowledge and the use of additional sensor measurements (as was done for the Comprehensive Model) does not deteriorate, nor improve the model quality.

![Simulated step on the steam load setpoint with constant additional inputs \(\delta\). Top: Steam load setpoint and model responses. Bottom: additional outputs of the Comprehensive Model.](image)

The results of a simulated step in the steam load setpoint are shown in Fig. 7. It is seen that the Basic and Comprehensive model have very similar responses, with the characteristic slow response, typical for grate-firing. The inlet air flows already show these slow dynamics, which means that the main inertia of the model is located in the first subprocess. This is consistent with field knowledge and other research [Bauer et al., 2010]; because of the long fuel conversion times on the grate, the air flows slowly react on a changing steam load (and changing fuel supply).

## Page 14

The consistent performance and results of the Basic Model and the Comprehensive Model are positive, and indicate that the Basic Model should be used if only the steam load output is required. The Comprehensive Model is more complex to create, but offers additional outputs which match the measured variables well for validation data. Depending on the specific control application, the additional outputs can be useful, e.g. for monitoring the flue gas temperature while a model-based controller plans an operating schedule.

5 Final Remarks

The proposed system identification method with hyperparameter tuning successfully combines system identification with multiple methods that find their origin in machine learning: cross-validation, regularization and Bayesian optimization. Using the method, it is possible to identify the closed-loop dynamics of grate-fired municipal solid waste (MSW) incineration plants, which are known for their heavy disturbances resulting from the fluctuating fuel composition. This implies that the same method could be used for other complex processes or systems with heavy disturbances. The combination of sequential system identification with Bayesian optimization could be particularly useful for the closed-loop identification of over-actuated systems. The use of Bayesian optimization for hyperparameter tuning looks promising even for other system identification procedures, as in this work it systematically outperformed estimated guesses in the selection of inputs and model structure.

The combination of the system identification method with physics-based knowledge to yield additional outputs, as was done for the Comprehensive Model, did not improve, nor deteriorate, the model performance. The main advantage of this method is thus the availability of additional model outputs, which must be weighed against the additional modelling effort. However, making additional signals available as inputs for the models improved model performance, as these signals were chosen by the Bayesian optimization to be part of the final model.

The system identification in this work focused on the dynamics of the steam load in a closed-loop identification procedure. The method can be extended to include, for example, the dynamics of oxygen setpoint changes or open-loop identification, if the appropriate data is available.

The presented method can be easily applied to industrial MSW grate incineration plants to obtain a low-order closed-loop system model, which cannot be achieved by any literature approach known to the authors. The models can be used as part of unit control schemes, allowing for a more flexible operation of MSW incineration plants, adapted to the needs of the power system.

Another possible application is the evaluation of the current condition of existing incineration plants: models could be created for different plants, and by using the model responses and confidence intervals, experts could evaluate whether a plant could profit from different operating methods, maintenance, or a retrofit, e.g., when observing exceptionally slow dynamics or large confidence intervals. The developed models, which were created in order to evaluate the method, are disclosed in A and can also be used for further research, the development of unit control schemes, the qualitative assessment of the influence of fuel variations on process outputs, or the combination with steam cycle models such as [Lips and Lens, 2022].

6 CRediT Author Statement

Johannes Lips: Conceptualization, Methodology, Validation, Writing – Original Draft. Stefan DeYoung: Data Curation, Writing – Review and Editing. Max Schönsteiner: Data Curation, Writing – Review and Editing. Hendrik Lens: Supervision, Writing – Review and Editing.

7 Acknowledgements

This research is part of the project “CHP 4.0 – Regional combined heat and power plants in a changing energy system.” It is funded by the German Federal Ministry for Economic Affairs and Climate Action under grant number FKZ 03EE5031 E.

A Identified Models

All models are identified using standardized variables (Eq. (11)), which require scaling and offsetting. For easier use in independent research, the full models are given below using offset dimensionless variables as in- and outputs. As before, dimensionless variables are defined as normalized on a reference value, so that their typical regular range is

## Page 15

[0, 1]. For concentrations, 100% is taken as a reference. As concentrations of CO₂, O₂, and H₂O are normally one order of magnitude smaller than 100%, the gains associated with these inputs are sometimes high without this indicating a major influence of this input on the output. A list of variables, offsets and reference values as used in this work is given in Table 1. The in-/ output \(x^\bullet\) of the system relates to the dimensionless variable \(x\) as

\[
x^\bullet = x - \Delta_c.
\]  

(23)

The transformation between \(x^\bullet\) and \(x\) needs to be done before and after applying the model. Inputs that were available to the SysID-HP procedure, but not selected as part of the final model, are not included in the model description given below. Although dead times \(T_d\) were possible in the model structure (2), any identified delays were negligible compared with the governing system dynamics, and they are left out in the model descriptions, i.e. \(T_d = 0\), resulting in fully linear models.

### Table 1: Model variables, offsets, reference values and units.

| Variable | Offset \(\Delta_c\) | Reference | Units |
|----------|------------------|------------|-------|
| \(Q_s\)   | 0.817581          | 32.2       | MW    |
| \(\dot{V}_{pa}\) | 0.781564         | 3.95 \(\cdot 10^4\) | Nm³/h |
| \(\dot{V}_{sa}\) | 0.857033         | 1.76 \(\cdot 10^4\) | Nm³/h |
| \(T_{pa}\)  | 1.029000         | 120 \(\circ\)C  |       |
| \(T_{fg}\)  | 0.944238         | 880 \(\circ\)C  |       |
| \(\dot{m}_{fg}\) | 0.802818         | 23 kg/s    |       |
| \(\Gamma\)   | 0.758052         | 2.02 \(\cdot 10^4\) | K kg/s |
| \(\varphi_{dfg}^{\text{CO}_2}\) | 0.078830 | 100 \(\%\) |       |
| \(\varphi_{dfg}^{\text{H}_2\text{O}}\) | 0.112913 | 100 \(\%\) |       |
| \(\varphi_{wfg}^{\text{H}_2\text{O}}\) | 0.144002 | 100 \(\%\) |       |

### A.1 Basic Model

The Basic Model takes the form

\[
Y = GU,
\]  

(24)

with

\[
y = \dot{Q}_s,
\]
\[
u = \left[ \dot{Q}_{s,\text{SP}} \quad T_{\text{pa}} \quad \varphi_{wfg}^{\text{H}_2\text{O}} \quad \varphi_{dfg}^{\text{CO}_2} \quad \varphi_{dfg}^{\text{O}_2} \right]^\text{T},
\]
\[
G(s) = \left[ \frac{0.98703}{1525.2s+1} \quad \frac{0.082006}{38.561s+1} \quad \frac{0.10116}{(566.98s+1)^2} \right.
\]
\[
\left. \frac{-0.7977}{(7635.1s+1)^2} \quad \frac{-1.4063}{320.17s+1} \right].
\]

### A.2 Comprehensive Model

The subprocesses of the Comprehensive Model take the same form as the Basic Model. The primary air volumetric flow model is given by:

\[
y = \dot{V}_{pa},
\]
\[
u = \left[ \dot{Q}_{s,\text{SP}} \quad T_{\text{pa}} \quad \varphi_{wfg}^{\text{H}_2\text{O}} \quad \varphi_{dfg}^{\text{CO}_2} \quad \varphi_{dfg}^{\text{O}_2} \right]^\text{T},
\]
\[
G(s) = \left[ \frac{0.68754}{799.67s+1} \quad \frac{0.33679}{4025.5s+1} \quad \frac{0.89669}{836.38s+1} \right.
\]
\[
\left. \frac{-0.75509}{(4686.5s+1)^2} \quad \frac{-0.79057}{5182s+1} \right].
\]

The secondary air volumetric flow model is given by:

\[
y = \dot{V}_{sa},
\]
\[
u = \left[ \dot{Q}_{s,\text{SP}} \quad \varphi_{wfg}^{\text{H}_2\text{O}} \quad \varphi_{dfg}^{\text{CO}_2} \quad \varphi_{dfg}^{\text{O}_2} \right]^\text{T},
\]
\[
G(s) = \left[ \frac{0.83353}{830.16s+1} \quad \frac{-0.17113}{96.153s+1} \quad \frac{-1.4383}{(8367.7s+1)^2} \quad -1.271 \right].
\]

## Page 16

The flue gas temperature model is given by:

\[
y = T_{\text{fg}}, \\
u = \left[ \dot{V}_{\text{pa}} \quad \dot{V}_{\text{sa}} \quad \dot{Q}_{\text{s,SP}} \quad \varphi_{\text{wfg}}^{\text{H}_2\text{O}} \right]^{\text{T}}, \\
G(s) = \left[ \frac{-0.057537}{(6113s+1)(4262.9s+1)} \quad \frac{0.34828}{(213.55s+1)(3.638s+1)} \quad \frac{0.016756}{(2114.7s+1)(2004.7s+1)} \quad \frac{0.0041691}{1} \right].
\]

The flue gas mass flow model is analytically described in Eq. (20).

The product of flue gas temperature and mass flow, \(\Gamma\), is defined in Eq. (21) and used as input for the steam generator model. The identified steam generator model is given by:

\[
y = \dot{Q}_{\text{s}}, \\
u = \left[ \Gamma \quad \dot{m}_{\text{fg}} \quad T_{\text{fg}} \right]^{\text{T}}, \\
G(s) = \left[ \frac{0.81495}{(189.63s+1)(181.22s+1)} \quad \frac{0.14197}{9479.9s+1} \quad \frac{0.67983}{30.29s+1} \right].
\]

References

Luke Makarichi, Warangkana Jutidamrongphan, and Kua-Anan Techato. The evolution of waste-to-energy incineration: A review. *Renewable and Sustainable Energy Reviews*, 91:812–821, August 2018. ISSN 1364-0321. doi:10.1016/j.rser.2018.04.088.

Yufei Qin, Yan Bai, Zhongli Shen, and Keming Zhang. Design of Combustion Control System for MSW Incineration Plant. In *2008 International Conference on Intelligent Computation Technology and Automation (ICICTA)*, pages 341–344, Changsha, Hunan, October 2008. IEEE. ISBN 978-0-7695-3357-5. doi:10.1109/ICICTA.2008.309.

M. Leskens, L.B.M. Van Kessel, and P.M.J. Van den Hof. MIMO closed-loop identification of an MSW incinerator. *Control Engineering Practice*, 10(3):315–326, March 2002. ISSN 09670661. doi:10.1016/S0967-0661(01)00139-3.

Elisa Magnanelli, Olaf Lehn Tranás, Per Carlsson, Jostein Mosby, and Michael Beci dan. Dynamic modeling of municipal solid waste incineration. *Energy*, 209:118426, October 2020. ISSN 03605442. doi:10.1016/j.energy.2020.118426.

Falah Alobaid, Wisam Abed Kattea Al-Maliki, Thomas Lanz, Martin Haaf, Andreas Brachthäuser, Bernd Epple, and Ingo Zorbach. Dynamic simulation of a municipal solid waste incinerator. *Energy*, 149:230–249, April 2018. ISSN 0360-5442. doi:10.1016/j.energy.2018.01.170.

Zihong Xia, Peng Shan, Caixia Chen, Hailiang Du, Jie Huang, and Li Bai. A two-fluid model simulation of an industrial moving grate waste incinerator. *Waste Management*, 104:183–191, March 2020. ISSN 0956-053X. doi:10.1016/j.wasman.2020.01.016.

VDI/VDE-Gesellschaft Mess- und Automatisierungstechnik (GMA). VDI/VDE 3508 Unit control of thermal power stations. VDI/VDE-Richtlinie, VDI-Verlag, Düsseldorf, September 2003.

Robert Bauer, Markus Gölles, Thomas Brunner, Nicolaos Dourdoumas, and Ingwald Obernberger. Modelling of grate combustion in a medium scale biomass furnace for control purposes. *Biomass and Bioenergy*, 34(4):417–427, April 2010. ISSN 09619534. doi:10.1016/j.biombioe.2009.12.005.

Jukka Kortela and Sirkka-Liisa Jamsa-Jounela. Fault-tolerant model predictive control (FTMPC) for the BioGrate boiler. In *2015 IEEE 20th Conference on Emerging Technologies & Factory Automation (ETFA)*, pages 1–6, Luxembourg, Luxembourg, September 2015. IEEE. ISBN 978-1-4673-7929-8. doi:10.1109/ETFA.2015.7301478.

H. Loos, E. Hokka, and H.P. Jörgl. Dynamic Modeling of the Combustion Zone of a Waste Incineration Plant. *IFAC Proceedings Volumes*, 29(1):6897–6902, June 1996. ISSN 14746670. doi:10.1016/S1474-6670(17)58791-1.

Lennart Ljung. *System Identification Toolbox User’s Guide*. MathWorks, 2023a edition, 2023.

Lennart Ljung, Tianshi Chen, and Biqiang Mu. A shift in paradigm for system identification. *International Journal of Control*, 93(2):173–180, February 2020. ISSN 0020-7179. doi:10.1080/00207179.2019.1578407.

Mohammad Khosravi, Andrea Iannelli, Mingzhou Yin, Anilkumar Parsi, and Roy S. Smith. Regularized System Identification: A Hierarchical Bayesian Approach. *IFAC-PapersOnLine*, 53(2):406–411, January 2020. ISSN 2405-8963. doi:10.1016/j.ifacol.2020.12.200.

## Page 17

Paul Tacc, Robin de Rozario, and Tom Oomen. Model Order Selection in Robust-Control-Relevant System Identification. IFAC-PapersOnLine, 54(7):1–6, January 2021. ISSN 2405-8963. doi:10.1016/j.ifacol.2021.08.325.

Matheus Sena, M. Sezer Erkilinc, Thomas Dippon, Behnam Shariati, Robert Emmerich, Johannes Karl Fischer, and Ronald Freund. Bayesian Optimization for Nonlinear System Identification and Pre-Distortion in Cognitive Transmitters. Journal of Lightwave Technology, 39(15):5008–5020, August 2021. ISSN 1558-2213. doi:10.1109/JLT.2021.3083676.

E.M.M. Lizan Kivits and Paul M.J. Van den Hof. A dynamic network approach to identification of physical systems. In 2019 IEEE 58th Conference on Decision and Control (CDC), pages 4533–4538, December 2019. doi:10.1109/CDC40024.2019.9030041.

Lennart Ljung. Perspectives on system identification. Annual Reviews in Control, 34(1):1–12, April 2010. ISSN 13675788. doi:10.1016/j.arcontrol.2009.12.001.

Sylvain Arlot and Alain Celisse. A survey of cross-validation procedures for model selection. Statistics Surveys, 4 (none):40–79, January 2010. ISSN 1935-7516. doi:10.1214/09-SS054.

Paul Brunzema, Alexander Von Rohr, and Sebastian Trimpe. On Controller Tuning with Time-Varying Bayesian Optimization. In 2022 IEEE 61st Conference on Decision and Control (CDC), pages 4046–4052, December 2022. doi:10.1109/CDC51059.2022.9992649.

Roman Garnett. Bayesian Optimization. Cambridge University Press, March 2023. ISBN 978-1-108-42578-0.

The MathWorks Inc. Statistics and Machine Learning Toolbox User's Guide. MathWorks, 2023a edition, 2023.

Antje David, Daniel Bernhardt, Michael Beckmann, Anna Krein, and Stefan Vodegel. Determination of the fuel composition during operation to optimise the combustion behaviour. Fuel, 343:127903, July 2023. ISSN 00162361. doi:10.1016/j.fuel.2023.127903.

Alfons Buekens. Incineration Technologies. SpringerBriefs in Applied Sciences and Technology. Springer New York, New York, NY, 2013. ISBN 978-1-4614-5751-0 978-1-4614-5752-7. doi:10.1007/978-1-4614-5752-7.

Michael Beckmann, Martin Horeni, Jörg Metschke, Jörg Krüger, Georg Papa, Ludwig Englmaier, and Michael Busch. Possibilities of Process Optimization in Municipal Solid Waste Incineration Plants by an Online Balancing Program. In Proceedings of the International Conference on Incineration and Thermal Treatment Technologies, Galveston, USA, 2005.

J. Lips and H. Lens. Dynamic Modelling and Simulation of the Steam Cycle Utility System of a Waste Incineration Cogeneration Plant. IFAC-PapersOnLine, 55(20):139–144, January 2022. ISSN 2405-8963. doi:10.1016/j.ifacol.2022.09.085.

