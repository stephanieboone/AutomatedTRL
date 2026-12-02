# TRL GUIDANCE DEF/EXAMPLES

#%%
# Source: Mankins, Technology Readiness Levels: A White Paper
trl_summary = {
    1: "Basic principles observed and reported",
    2: "Technology concept and/or application formulated",
    3: "Analytical and experimental critical function and/or characteristic proof-of-concept",
    4: "Component and/or breadboard validation in laboratory environment",
    5: "Component and/or breadboard validation in relevant environment",
    6: "System/subsystem model or prototype demonstration in a relevant environment (ground or space)",
    7: "System prototype demonstration in a space environment",
    8: "Actual system completed and “flight qualified” through test and demonstration (ground or space)",
    9: "Actual system “flight proven” through successful mission operations"
}


# Source: Mankins, Technology Readiness Levels: A White Paper
trl_discription = {
    1: {
        "summary": "Basic principles observed and reported",
        "discussion": """This is the lowest “level” of technology maturation. At this level, scientific research 
                         begins to be translated into applied research and development. Examples might include
                         studies of basic properties of materials (e.g., tensile strength as a function of
                         temperature for a new fiber).""",
        "cost": """Cost to Achieve: Very Low ‘Unique’ Cost
                (investment cost is borne by scientific research programs)"""
    },
    2: {
        "summary": "Technology concept and/or application formulated",
        "discussion": """Once basic physical principles are observed, then at the next level of maturation,
                         practical applications of those characteristics can be ‘invented’ or identified. For
                         example, following the observation of high critical temperature (Htc) superconductivity,
                         potential applications of the new material for thin film devices (e.g., SIS mixers) and in
                         instrument systems (e.g., telescope sensors) can be defined. At this level, the
                         application is still speculative: there is not experimental proof or detailed analysis to
                         support the conjecture.""",
        "cost": """Cost to Achieve: Very Low ‘Unique’ Cost
                   (investment cost is borne by scientific research programs)"""
    },
    3: {
        "summary": "Analytical and experimental critical function and/or characteristic proof-of-concept",
        "discussion": """At this step in the maturation process, active research and development (R&D) is
                         initiated. This must include both analytical studies to set the technology into an
                         appropriate context and laboratory-based studies to physically validate that the
                         analytical predictions are correct. These studies and experiments should constitute
                         “proof-of-concept” validation of the applications/concepts formulated at TRL 2. For
                         example, a concept for High Energy Density Matter (HEDM) propulsion might depend
                         on slush or super-cooled hydrogen as a propellant: TRL 3 might be attained when the
                         concept-enabling phase/temperature/pressure for the fluid was achieved in a laboratory.""",
        "cost": "Cost to Achieve: Low ‘Unique’ Cost (technology specific)"
    },
    4: {
        "summary": "Component and/or breadboard validation in laboratory environment",
        "discussion": """Following successful “proof-of-concept” work, basic technological elements must be
                         integrated to establish that the “pieces” will work together to achieve concept-enabling
                         levels of performance for a component and/or breadboard. This validation must devised
                         to support the concept that was formulated earlier, and should also be consistent with
                         the requirements of potential system applications. The validation is relatively “lowfidelity”
                         compared to the eventual system: it could be composed of ad hoc discrete
                         components in a laboratory. For example, a TRL 4 demonstration of a new ‘fuzzy logic’
                         approach to avionics might consist of testing the algorithms in a partially computerbased,
                         partially bench-top component (e.g., fiber optic gyros) demonstration in a
                         controls lab using simulated vehicle inputs.""",
        "cost": """Cost to Achieve: Low-to-moderate ‘Unique’ Cost
                   (investment will be technology specific, but probably
                   several factors greater than investment required for TRL 3)"""
    },
    5: {
        "summary": "Component and/or breadboard validation in relevant environment",
        "discussion": """At this, the fidelity of the component and/or breadboard being tested has to increase
                         significantly. The basic technological elements must be integrated with reasonably
                         realistic supporting elements so that the total applications (component-level, sub-system
                         level, or system-level) can be tested in a ‘simulated’ or somewhat realistic environment.
                         From one-to-several new technologies might be involved in the demonstration. For
                         example, a new type of solar photovoltaic material promising higher efficiencies would
                         at this level be used in an actual fabricated solar array ‘blanket’ that would be integrated
                         with power supplies, supporting structure, etc., and tested in a thermal vacuum chamber
                         with solar simulation capability.""",
        "cost": """Cost to Achieve: Moderate ‘Unique’ Cost
                   (investment cost will be technology dependent, but likely to be several factors
                    greater that cost to achieve TRL 4)"""
    },
    6: {
        "summary": "System/subsystem model or prototype demonstration in a relevant environment (ground or space)",
        "discussion": """A major step in the level of fidelity of the technology demonstration follows the
                         completion of TRL 5. At TRL 6, a representative model or prototype system or system
                         — which would go well beyond ad hoc, ‘patch-cord’ or discrete component level
                         breadboarding — would be tested in a relevant environment. At this level, if the only 
                         ‘relevant environment’ is the environment of space, then the model/prototype must be
                         demonstrated in space. Of course, the demonstration should be successful to represent
                         a true TRL 6. Not all technologies will undergo a TRL 6 demonstration: at this point the
                         maturation step is driven more by assuring management confidence than by R&D
                         requirements. The demonstration might represent an actual system application, or it
                         might only be similar to the planned application, but using the same technologies. At
                         this level, several-to-many new technologies might be integrated into the demonstration.
                         For example, a innovative approach to high temperature/low mass radiators, involving
                         liquid droplets and composite materials, would be demonstrated to TRL 6 by actually
                         flying a working, sub-scale (but scaleable) model of the system on a Space Shuttle or
                         International Space Station ‘pallet’. In this example, the reason space is the ‘relevant’
                         environment is that microgravity plus vacuum plus thermal environment effects will
                         dictate the success/failure of the system — and the only way to validate the technology
                         is in space.""",
        "cost": """Cost to Achieve: Technology and demonstration specific; a fraction
                   of TRL 7 if on ground; nearly the same if space is required"""
    },
    7: {
        "summary": "System prototype demonstration in a space environment",
        "discussion": """TRL 7 is a significant step beyond TRL 6, requiring an actual system prototype
                         demonstration in a space environment. It has not always been implemented in the past.
                         In this case, the prototype should be near or at the scale of the planned operational
                         system and the demonstration must take place in space. The driving purposes for
                         achieving this level of maturity are to assure system engineering and development
                         management confidence (more than for purposes of technology R&D). Therefore, the
                         demonstration must be of a prototype of that application. Not all technologies in all
                         systems will go to this level. TRL 7 would normally only be performed in cases where
                         the technology and/or subsystem application is mission critical and relatively high risk.
                         Example: the Mars Pathfinder Rover is a TRL 7 technology demonstration for future
                         Mars micro-rovers based on that system design. Example: X-vehicles are TRL 7, as
                         are the demonstration projects planned in the New Millennium spacecraft program.""",
        "cost": """Cost to Achieve: Technology and demonstration specific,
                   but a significant fraction of the cost of TRL 8
                   (investment = “Phase C/D to TFU” for demonstration system)"""
    },
    8: {
        "summary": "Actual system completed and “flight qualified” through test and demonstration (ground or space)",
        "discussion": """By definition, all technologies being applied in actual systems go through TRL 8. In
                         almost all cases, this level is the end of true ‘system development’ for most technology
                         elements. Example: this would include DDT&E through Theoretical First Unit (TFU) for
                         a new reusable launch vehicle. This might include integration of new technology into an
                         existing system. Example: loading and testing successfully a new control algorithm into 
                         the onboard computer on Hubble Space Telescope while in orbit.""",
        "cost": """Cost to Achieve: Mission specific; typically highest unique cost for a new technology
                   (investment = “Phase C/D to TFU” for actual system)"""
    },
    9: {
        "summary": "Actual system “flight proven” through successful mission operations",
        "discussion": """By definition, all technologies being applied in actual systems go through TRL 9. In
                         almost all cases, the end of last ‘bug fixing’ aspects of true ‘system development’. For
                         example, small fixes/changes to address problems found following launch (through ‘30
                         days’ or some related date). This might include integration of new technology into an
                         existing system (such operating a new artificial intelligence tool into operational mission
                         control at JSC). This TRL does not include planned product improvement of ongoing or
                         reusable systems. For example, a new engine for an existing RLV would not start at
                         TRL 9: such ‘technology’ upgrades would start over at the appropriate level in the TRL
                         system.""",
        "cost": """Cost to Achieve: Mission Specific; less than cost of TRL 8
                   (e.g., cost of launch plus 30 days of mission operations)"""
    }
}

#https://www.nasa.gov/directorates/somd/space-communications-navigation-program/technology-readiness-levels/
trl_narrative = """When a technology is at TRL 1, scientific research is beginning and those results are being translated into future 
research and development. TRL 2 occurs once the basic principles have been studied and practical applications can be applied to those 
initial findings. TRL 2 technology is very speculative, as there is little to no experimental proof of concept for the technology. When 
active research and design begin, a technology is elevated to TRL 3. Generally both analytical and laboratory studies are required at 
this level to see if a technology is viable and ready to proceed further through the development process. Often during TRL 3, a 
proof-of-concept model is constructed. Once the proof-of-concept technology is ready, the technology advances to TRL 4. During TRL 4, 
multiple component pieces are tested with one another. TRL 5 is a continuation of TRL 4, however, a technology that is at 5 is 
identified as a breadboard technology and must undergo more rigorous testing than technology that is only at TRL 4. Simulations should 
be run in environments that are as close to realistic as possible. Once the testing of TRL 5 is complete, a technology may advance to 
TRL 6. A TRL 6 technology has a fully functional prototype or representational model. TRL 7 technology requires that the working model 
or prototype be demonstrated in a space environment. TRL 8 technology has been tested and “flight qualified” and it's ready for 
implementation into an already existing technology or technology system. Once a technology has been “flight proven” during a successful 
mission, it can be called TRL 9."""


# https://doi-org.ezproxy.lib.vt.edu/10.1016/j.actaastro.2009.03.058
trl_detailed = {
    1: """TRL 1: Basic principles observed and reported. “TRL 1” is the lowest “level” of technology maturation. At this level, basic scientific research has resulted in the 
    observation and reporting of basic principles, and these begin to be translated into more applied research and development. 
    Examples of “TRL 1” might include studies of basic properties of materials (e.g., tensile strength as a function of temperature 
    for a new fiber). Such activities would typically be pursued by scientific research organizations such as the US National Science 
    Foundation, or by individuals such as university researchers. The costs to achieve “TRL 1” can range from very “low” to very, very 
    high, depending on the discipline are of the research involved. In other words, they may range from a very small fraction of the 
    costs of an eventual system application involving the basic principles being observed, to even more that the system itself. Also, 
    these costs tend to be “unique”—namely, these costs can vary significantly from one research discipline to another. For example, the 
    costs of a fundamental discovery in aerodynamics or biochemistry, using a large infrastructure (wind tunnels or laboratories, and 
    supercomputers) will be significantly greater than that of the discovery of a new computational algorithms, involving one or more 
    researcher, a white board and the desktop computer.""",

    2: """TRL 2: Technology concept and/or application formulated. Once basic physical principles are observed, then at the next level 
    of maturation—“TRL 2”—practical applications of those characteristics can be identified or “invented”. For example, in the late 
    1980s, following the observation of high critical temperature (Htc) superconductivity in a novel class of materials, potential 
    applications of the new material could then be defined—such as their use in thin film devices (e.g., SIS mixers) and in instrument 
    systems (e.g., telescope sensors). Similarly, in the 1990s, following the discovery of Buckminster Fullerenes and carbon nanotubes 
    (CNTs), an array of novel applications of this new material were conceived, ranging from improved sensors to “space elevators”! At 
    TRL 2, the applications are still rather speculative; at this point, there is no specific experimental proof or detailed analysis to 
    support the conjecture. The costs to achieve “TRL 2” are typically “low”—in other words, they usually a very small fraction of the 
    costs of an eventual system application involving the basic principles being observed. Also, as in the case of TRL 1, these costs 
    tend to be “unique”—namely, the costs can vary significantly from one research discipline or invention to the next. Such activities 
    may be undertaken by almost any kind of organization, but would most often arise among universities, small businesses, individual 
    entrepreneurs, etc.""",
    
    3: """TRL 3:Analytical and experimental critical function and/or characteristic proof-of-concept. At this step in the maturation 
    process, active research and development is initiated. This must include both analytical studies to set the technology into an 
    appropriate context and laboratory based studies to physically validate that the analytical predictions are correct. These studies 
    and experiments should constitute “proofof-concept” validation of the applications/concepts formulated at TRL 2. For example, a 
    concept for High Energy Density Matter (HEDM) propulsion might depend on the use of slush hydrogen or super-cooled hydrogen as a 
    propellant: TRL 3 might be attained when the “right” (i.e., concept-enabling) combination of phase, temperature and pressure for the 
    fluid was achieved in a laboratory. TRL 3 includes both “analytical” and “experimental” approaches to proving a particular concept. 
    Which approach is appropriate depends in part on the physical phenomena involved in the invention. For example, relatively 
    straightforward physical or chemical systems concepts might be able to be “proven” even at the “chalkboard level”. Similarly, new 
    algorithms or computational techniques may be “proven” analytically. However, other inventions will require physical experimental 
    validation—such as those involving highly complicated concepts or those involving environmentally dependent phenomena or novel 
    materials effects. The costs to achieve “TRL 3” are typically “low to moderate”—in other words, they would usually represent a small 
    to modest fraction of the costs of an eventual system application involving the critical characteristics or functions being proven. 
    Again, these costs tend to be largely “technology unique”—namely, the costs can vary significantly from one area of research and 
    development to another. Such activities might be undertaken by almost any kind of organization, but (because of the increasing costs) 
    would more often involve some formal sponsorship (e.g., through government or industry investments). Because of the relatively high 
    risk and long lead times, it is less likely that funding at TRL 3 or below would be available from most types of venture funding sources.""",
    
    4: """TRL 4: Component and/or breadboard validation in a laboratory environment. Following successful “proof-of-concept” for critical 
    functions or characteristics, the basic technological elements involved in an invention must be integrated to establish that the 
    “pieces” will work together to achieve concept-enabling levels of performance at the level of a component and/or breadboard. This 
    validation at “TRL 4” must be devised to best support the concept that was formulated earlier, and should also be consistent with the 
    requirements of potential system applications. However, validation at this level is relatively “low-fidelity” compared to the 
    eventual system applications. Validation at TRL 4 could involve the “patchcord” integration and testing of ad hoc discrete electronic 
    components in a laboratory. Alternatively, a TRL 4 demonstration of a new “fuzzy logic” approach to avionics might consist of testing 
    the algorithms in a partially computer-based, partially bench-top component (e.g., fiber optic gyros) demonstration in a controls lab 
    using simulated vehicle inputs. In the case of “TRL 4”, costs might typically be expected to be “moderate”. In other words, they would 
    usually be a modest fraction of the costs of an eventual system application involving the concepts and components being tested. Again, 
    these costs tend to be largely “technology specific”—but, would most likely be greater (perhaps several times greater) than the 
    investment(s) required to achieve TRL 3 in the same topic. Such activities could be undertaken by various formal R&D organizations, 
    but (because of the increasing costs) would very likely involve some formal sponsorship (e.g., through government or industry 
    investments). Because of the decreasing risk and reduced lead times, it is more likely that funding at TRL 4 or greater could (in 
    appropriate cases) come from most types of venture funding sources.""",

    5: """TRL 5: Component and/or breadboard validation in relevant environment. At TRL 5, the fidelity of the component and/or 
    breadboard being tested increases significantly. The basic technological elements must be integrated with reasonably realistic 
    supporting elements so that the total applications (component-level, sub-system level, or system-level) can be tested in a 
    “simulated” or somewhat realistic environment. From one-to-several new technologies might be involved in the demonstration. For 
    example, a new type of solar photovoltaic material promising higher efficiencies would at this level be used in an actual fabricated 
    solar array “blanket” that would be integrated with power supplies, supporting structure, etc., and tested in a thermal vacuum 
    chamber with solar simulation capability. In this case, R&D costs might typically be expected to still be “moderate to high”, and 
    would tend to be largely “technology specific”. These costs would most likely be similar to, but greater than (perhaps two or more 
    times greater) than the investment(s) required to achieve TRL 4 in the same topic area. These activities would almost certainly be 
    undertaken by a formal R&D organization (such as a corporate laboratory), but (because of the increasing costs) would very likely 
    involve some formal sponsorship (e.g., through government or industry investments, or venture funding where appropriate).""",

    6: """TRL 6: System/sub-system model or prototype demonstration in a relevant environment. A major step in the level of fidelity of 
    the technology demonstration follows the completion of TRL 5. At TRL 6, a representative model or prototype system or system—which 
    would go well beyond ad hoc, “patch-cord” or discrete component level “bread boarding”—would be tested in a relevant environment. 
    At this level, if the only “relevant environment” is the environment of space, the model and/or prototype must be demonstrated in 
    space. Of course, the demonstration should be successful to represent a true TRL 6. Not all technologies will undergo a TRL 6 
    demonstration: at this point the maturation step is driven more by assuring management confidence than by R&D requirements. The 
    demonstration might represent an actual system application, or it might only be similar to the planned application, but using the 
    same technologies. At this level, several-to-many new technologies might be integrated into the demonstration. For example, a 
    innovative approach to high temperature/low mass radiators, involving liquid droplets and composite materials, would be demonstrated 
    to TRL 6 by actually flying a working, sub-scale (but scaleable) model of the system on a Space Shuttle or International Space 
    Station (ISS) “pallet”. In this example, the reason space is the “relevant” environment is that microgravity plus vacuum plus thermal 
    environment effects will dictate the success/failure of the system—and the only way to validate the technology is in space. For TRL 6, 
    R&D costs might typically be expected to be “high”, and would tend to be largely “specific to the technology or demonstration to be 
    performed”. These costs would most likely be similar to, but less than (perhaps a factor of two or more times less) the investment(s) 
    to reach TRL 7 (see below) in the same topic area. These activities could only be undertaken by an appropriate formal “project-like” 
    organization, and (because of the significantly increased costs) would almost always involve formal sponsorship (e.g., through 
    government or industry investments, or venture funding where appropriate).""",

    7: """TRL 7: System prototype demonstration in the expected operational environment. TRL 7 is a significant maturation step beyond 
    TRL 6, requiring an actual system prototype demonstration in the expected operational environment (e.g., in space in the case of 
    NASA). It has not always been implemented in past programs and is not always necessary. In the case of TRL 7, the prototype should 
    be near or at the scale of the planned operational system and the demonstration must take place in the actual expected operational 
    environment. The driving purpose for achieving this level of maturity must be tied to assuring system engineering and development 
    management confidence (more than for purposes of technology R&D). Therefore, the demonstration must be of a prototype of an actual 
    planned application. Of course, not all technologies in all systems must be demonstrated at this level. This programmatic maturation 
    step would normally only be performed in cases where the technology and/or sub-system application is both mission critical and 
    relatively high risk. Example: the Mars Pathfinder Rover was a TRL 7 technology demonstration for future Mars micro-rovers based on 
    that system design. Some examples include: “X-vehicles” (such as the demonstration aircraft in the Joint Strike Fighter (JSF) program) 
    are TRL 7, as are major technology demonstration projects (such as those planned during the 1990s as part of NASA's New millennium 
    spacecraft program). For TRL 7, R&D costs would typically be “very high”, and could be a significant fraction of the cost to develop 
    the ultimate system application, depending on the scale and the fidelity of the system prototype demonstration being implemented. 
    (In the original NASA nomenclature, these costs could be a significant fraction of the costs of “Phase C/D to theoretical first unit 
    (TFU)”— i.e., the costs of “system design and development through the TFU”.) These costs would most likely be similar to, but greater 
    than (perhaps two or more times greater) the investment(s) to reach TRL 6 (see above) in the same topic area. These activities could 
    only be undertaken by an appropriate formal “project” organization, and (because of the dramatically increased costs) would always 
    involve formal sponsorship (e.g., through government or industry investments, or venture funding where appropriate).""",

    8:"""TRL 8: Actual system completed and “qualified” through test and demonstration. By definition, all technologies being applied in 
    actual systems go through TRL 8. In almost all cases, this level is the end of true “system development” for most technology elements. 
    Example: in the case of a space system being development by NASA, TRL 8 might include the Design, Development, Test and Evaluation 
    (DDT&E) through theoretical first unit for a new type of personnel launch vehicle. TRL 8 might also involve cases in which a new 
    technology is being integrated into an existing system (rather than the development of an entirely new system). Example: developing, 
    loading and testing successfully a new control algorithm into the onboard computer on Hubble Space Telescope while it is in orbit 
    could comprise TRL 8. These costs are specific to the mission and functional requirements that the new system must address, but 
    would be typically “very high”. In fact, these costs would, in most cases, be greater than the combined costs of all prior TRL 
    levels by a factor of 5–10 times. (In the original NASA nomenclature, these costs could be a significant fraction of the costs of 
    “Phase C/D to TFU”—i.e., the costs of “system design and development through the theoretical first unit”.) These costs would most 
    likely be similar to, but greater than (perhaps two or more times greater) the investment(s) to reach TRL 6 (see above) in the same 
    topic area. Of course, system development efforts would in almost all cases only be undertaken by an appropriate and highly formal 
    “project” organization, and (because of the dramatically increased costs) would always involve formal sponsorship (e.g., through 
    government or industry investments, or venture funding where appropriate).""",

    9: """TRL 9: Actual system “flight proven” through successful mission operations. By definition, all technologies that succeed in 
    being applied in actual systems go eventually to TRL 9. However, in almost all cases, the end of last “bug fixing” aspects of true 
    “system development” do not occur until an actual system is first deployed; this is “TRL 9”. For example, in a space system, there 
    may be a need for small fixes (such as a software change) or changes operational procedures to address problems found following 
    launch (typically, through a period of some “30 days” following launch). Such changes might include integration of new technology 
    into an existing system (such operating a new artificial intelligence tool into an operational mission control center, such as the 
    one at the NASA Johnson Space Center (JSC)). The central difference between TRLs 8 and 9 is “operations”. So, building a new aircraft, 
    or spacecraft is TRL 8. Launching that spacecraft or aircraft and operating it during an actual mission is TRL 9. However, this TRL 
    does not typically include pre-planned product improvement (P3I) of ongoing or reusable systems. For example, a new engine for an 
    existing reusable launch vehicle (RLV) would not start at TRL 9: such “technology” upgrades would start over at the appropriate level 
    in the TRL system. These costs are specific to the mission to be accomplished; they would be typically “high”, but usually 
    significantly less than the cost of TRL 8 (full-scale system development). Obviously, these activities could only be undertaken by a 
    formal “mission” or “operations” organization."""
}





#%% Standardized Guidance Conditions

guidance_conditions = {

    "summary": trl_summary,

    "expanded": {
        level: " ".join(
            (details["summary"] + ". " + details["discussion"]).split()
        )
        for level, details in trl_discription.items()
    },

    "narrative": trl_narrative,

    "detailed": trl_detailed
}
# %%
