# Chapter 6: Chemical Reactions and Equations (plus moles and mole ratios).
# Sources (David's Drive, Pre-AP Chemistry/Chapter 6 and Midterm 2026): Midterm Study Guide, Ch6 lecture notes,
# Stoichiometry worksheet + key, Ch6 test practice + key, Activity Series worksheet + key, Predicting Products
# reference guide + key, Balancing & Classifying, Reaction Type and Prediction test. Problems are our own.
# Run: python3 scripts/content-src/ch06.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chemgen import f, Seq, mcq, tf, lab, frq, write

UNIT = "ch06-reactions"

DECKS = [
("Writing Chemical Equations (Ch 6)", "A chemical equation is a recipe in symbols: reactants on the left, products on the right. Atoms are only rearranged, so an equation must balance.", [
 ("Parts of an equation", "Read → as \"yields.\" Coefficients (big numbers in front) count units; subscripts (small numbers) are part of each formula.", [
  ("Chemical reaction", "A process where substances rearrange their atoms to form new substances.", "Atoms rearranged."),
  ("Reactants", "The starting substances, written left of the arrow.", "Left side."),
  ("Products", "The new substances formed, written right of the arrow.", "Right side."),
  ("Yields arrow (→)", "Separates reactants from products and is read \"yields\" or \"produces.\"", "Becomes."),
  ("Word equation", "A reaction written in words: \"Hydrogen plus oxygen yields water.\"", "Words, not symbols."),
  ("Coefficient", "The whole number in front of a formula that tells how many units of it react or form.", "Big number in front."),
  ("Subscript", "The small number in a formula that tells how many atoms of an element are in one unit; it sets the substance's identity.", "Small number, don't touch."),
 ]),
 ("States of matter in equations", "Each formula can carry a label for its physical state.", [
  ("(s)", "Solid.", "Solid."),
  ("(l)", "Liquid (a pure liquid such as water).", "Liquid."),
  ("(g)", "Gas.", "Gas."),
  ("(aq)", "Aqueous: dissolved in water.", "In water."),
 ]),
 ("Balancing", "Atoms are never created or destroyed, so the same number of each kind of atom must appear on both sides.", [
  ("Law of conservation of mass", "In a chemical reaction, the total mass of the products equals the total mass of the reactants.", "Mass in = mass out."),
  ("Balanced equation", "An equation with the same number of each kind of atom on both sides.", "Atoms match."),
  ("Balance with coefficients only", "Change only the numbers in front; changing a subscript would turn a formula into a different substance.", "Never touch subscripts."),
  ("Diatomic elements", "H, N, O, F, Cl, Br and I exist as two-atom molecules (H₂, O₂, Cl₂…) when they stand alone.", "H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂."),
  ("Lowest whole-number ratio", "A balanced equation uses the smallest whole-number coefficients (2H₂ + O₂ → 2H₂O, not 4H₂ + 2O₂ → 4H₂O).", "Reduce the coefficients."),
 ]),
]),
("Types of Reactions (Ch 6)", "Your midterm guide lists five patterns. Recognizing the pattern lets you predict the products.", [
 ("The five general types", "Match the pattern of letters: A and X stand for elements or groups.", [
  ("Synthesis", "Two or more substances combine into one product: A + X → AX.", "Many → one."),
  ("Decomposition", "One compound breaks into two or more simpler substances: AX → A + X.", "One → many."),
  ("Single displacement", "An element trades places with an element in a compound: A + BX → AX + B.", "One swap."),
  ("Double displacement", "Two compounds trade partners: AX + BY → AY + BX.", "Partner swap."),
  ("Combustion", "A hydrocarbon (or CₓHᵧOH) burns in oxygen to make carbon dioxide and water.", "Burns in O₂ → CO₂ + H₂O."),
 ]),
 ("Synthesis patterns", "Your Predicting Products guide gives three kinds of synthesis.", [
  ("Metal + nonmetal synthesis", "A metal and a nonmetal combine into an ionic compound: 2Mg + O₂ → 2MgO.", "Makes a salt."),
  ("Metal oxide + water", "Combine to form a base (a metal hydroxide): CaO + H₂O → Ca(OH)₂.", "Makes a base."),
  ("Nonmetal oxide + water", "Combine to form an acid: SO₃ + H₂O → H₂SO₄.", "Makes an acid."),
 ]),
 ("Decomposition patterns", "What a compound breaks into depends on what kind of compound it is.", [
  ("Binary compound decomposing", "Breaks into its two elements: 2HgO → 2Hg + O₂.", "Back to elements."),
  ("Metal carbonate decomposing", "Breaks into a metal oxide and carbon dioxide: CaCO₃ → CaO + CO₂.", "Gives off CO₂."),
  ("Metal chlorate decomposing", "Breaks into a metal chloride and oxygen gas: 2KClO₃ → 2KCl + 3O₂.", "Gives off O₂."),
  ("Metal hydroxide decomposing", "Breaks into a metal oxide and water: Ca(OH)₂ → CaO + H₂O.", "Gives off water."),
 ]),
 ("Combustion", "Every complete combustion of a CₓHᵧ fuel makes the same two products.", [
  ("Combustion products", "Carbon dioxide and water.", "CO₂ + H₂O."),
  ("Balancing combustion", "Balance C first, then H, then O last (O₂ is an element, so it's easiest to adjust).", "C, H, then O."),
 ]),
]),
("Activity Series and Predicting Products (Ch 6)", "A single displacement happens only if the free element is more reactive than the one it would replace. A double displacement happens only if it makes a precipitate, water or a gas.", [
 ("Activity series", "The activity series lists metals from most to least reactive. A metal can replace any metal BELOW it.", [
  ("Activity series", "A list of elements ranked from most to least reactive, used to predict single displacements.", "Higher replaces lower."),
  ("More reactive metal replaces less reactive", "A free metal displaces a metal ion lower on the series: Zn + CuSO₄ → ZnSO₄ + Cu.", "Higher kicks out lower."),
  ("No reaction (NR)", "If the free element is below the one in the compound, nothing happens: Cu + ZnSO₄ → NR.", "Lower can't replace higher."),
  ("Metals above hydrogen", "Replace hydrogen from acids, making a salt and H₂ gas: Zn + 2HCl → ZnCl₂ + H₂.", "Above H: acid fizzes."),
  ("Metals below hydrogen", "Copper, mercury, silver, platinum and gold don't react with acids like HCl.", "Below H: no fizz."),
  ("Most active metals and water", "Li, K, Ba, Sr, Ca and Na react with cold water to make a metal hydroxide and H₂: 2Na + 2H₂O → 2NaOH + H₂.", "Very active + water → base + H₂."),
  ("Less reactive metals lose electrons less readily", "Metals low on the series hold their electrons more tightly, so they react less.", "Low = stubborn."),
 ]),
 ("Halogens", "Halogens have their own order: F₂ > Cl₂ > Br₂ > I₂.", [
  ("Halogen activity order", "F₂ is the most reactive halogen, then Cl₂, Br₂ and I₂.", "F, Cl, Br, I."),
  ("Halogen replaces a lower halide", "A halogen displaces a halide ion below it: Cl₂ + 2KI → 2KCl + I₂.", "Higher halogen wins."),
 ]),
 ("Double displacement", "Swap the partners, then check: is something leaving the solution?", [
  ("Driving force", "A double displacement only happens if it forms a precipitate, water or a gas; if every product stays aqueous, it's NR.", "Solid, water or gas."),
  ("Carbonic acid breaks down", "H₂CO₃ formed in a double displacement breaks into CO₂ gas and water.", "H₂CO₃ → CO₂ + H₂O."),
 ]),
]),
("Moles and Mole Ratios (Ch 6)", "Coefficients count particles, so they also count moles. The mole ratio from a balanced equation converts moles of one substance to moles of another.", [
 ("The mole", "A mole is a counting number for particles, like a dozen but much bigger.", [
  ("Mole", "The amount of a substance that contains 6.022 × 10²³ particles.", "Chemist's dozen."),
  ("Avogadro's number", "6.022 × 10²³, the number of particles in one mole.", "6.022 × 10²³."),
  ("Moles to particles", "Multiply moles by 6.022 × 10²³ particles/mol.", "× Avogadro."),
  ("Particles to moles", "Divide the number of particles by 6.022 × 10²³.", "÷ Avogadro."),
 ]),
 ("Mole ratios", "Use the coefficients of the BALANCED equation, wanted on top and given on the bottom.", [
  ("Coefficients as moles", "In 2H₂ + O₂ → 2H₂O, the coefficients mean 2 mol H₂ react with 1 mol O₂ to make 2 mol H₂O.", "Coefficients = mol."),
  ("Mole ratio", "A conversion factor from the coefficients of a balanced equation, such as 2 mol H₂O / 1 mol O₂.", "Wanted over given."),
  ("Mole-to-mole conversion", "Moles given × (coefficient wanted ÷ coefficient given) = moles wanted.", "One ratio step."),
  ("Moles to molecules of another substance", "Use the mole ratio first, then multiply by Avogadro's number.", "Ratio, then Avogadro."),
 ]),
]),
]

A = [
("Chemical reaction", "Which change is a chemical reaction?", "Baking soda fizzing in vinegar",
 [("Ice melting into liquid water on a warm kitchen counter", "Same substance: physical change."), ("Sugar dissolving", "Physical."), ("Cutting paper", "Physical.")],
 "Fizzing shows a gas forming: a new substance."),
("Reactants", "In 2Mg + O₂ → 2MgO, what are the reactants?", "Mg and O₂",
 [("MgO, because it is the substance that is written down twice", "MgO is the product."), ("Mg only", "O₂ also reacts."), ("O₂ and MgO", "MgO is formed.")],
 "Reactants are left of the arrow."),
("Products", "In CaCO₃ → CaO + CO₂, what are the products?", "CaO and CO₂",
 [("CaCO₃, because it is the substance that the reaction starts with", "That's the reactant."), ("CaO only", "CO₂ also forms."), ("Ca, C and O", "Elements aren't formed here.")],
 "Products are right of the arrow."),
("Yields arrow (→)", "How is \"2H₂ + O₂ → 2H₂O\" read aloud?", "Two H₂ plus one O₂ yields two H₂O",
 [("Two H₂ plus O₂ equals four hydrogen and oxygen atoms total", "The arrow means yields."), ("H₂O makes H₂ and O₂", "Backward."), ("Two waters plus oxygen", "Misreads the formulas.")],
 "The arrow is read \"yields\" or \"produces.\""),
("Word equation", "Which word equation matches 2Na + Cl₂ → 2NaCl?", "Sodium plus chlorine yields sodium chloride",
 [("Sodium chloride yields sodium plus chlorine when it is heated", "That's the reverse reaction."), ("Sodium plus chloride yields salt", "The element is chlorine."), ("Two sodiums make chlorine", "Wrong product.")],
 "Words in the same order as the formulas."),
("Coefficient", "In 3O₂, what does the 3 mean?", "Three O₂ molecules",
 [("Three oxygen atoms in total, one in each of three molecules", "Each O₂ has 2 atoms: 6 atoms."), ("O has a 3+ charge", "Not a charge."), ("A new substance O₃", "That would be a subscript.")],
 "A coefficient counts whole formula units: 3 × O₂ = 6 O atoms."),
("Subscript", "Why can't you balance H₂ + O₂ → H₂O by writing H₂O₂?", "It changes water into a different substance",
 [("H₂O₂ has too few atoms in it to balance the oxygen side", "It would balance O, but it's peroxide, not water."), ("Subscripts must be odd", "No such rule."), ("O₂ can't have a coefficient", "It can.")],
 "Subscripts set identity; H₂O₂ is hydrogen peroxide."),
("(s)", "Which formula with its state shows a solid that formed?", "AgCl(s)",
 [("AgCl(aq), since silver chloride dissolves when it is formed", "AgCl is a solid precipitate."), ("H₂O(l)", "Liquid."), ("CO₂(g)", "Gas.")],
 "(s) marks a solid."),
("(l)", "In 2H₂(g) + O₂(g) → 2H₂O(l), what state is the water?", "Liquid",
 [("Aqueous, because water is what things are dissolved in", "Pure water is (l)."), ("Gas", "That would be (g)."), ("Solid", "That would be (s).")],
 "(l) = liquid."),
("(g)", "Zinc fizzes in acid. How is the bubbling product written?", "H₂(g)",
 [("H₂(aq), since it is formed inside the water of the acid", "Bubbles leave as a gas."), ("H(g)", "Hydrogen is diatomic."), ("H₂(l)", "Not liquid.")],
 "Bubbles mean a gas: (g)."),
("(aq)", "What does NaCl(aq) mean?", "Sodium chloride dissolved in water",
 [("Solid sodium chloride crystals sitting at the bottom of water", "That would be (s)."), ("Melted sodium chloride", "That's (l)."), ("Sodium chloride gas", "That's (g).")],
 "Aqueous = dissolved in water."),
("Law of conservation of mass", "10.0 g of A reacts completely with 6.0 g of B in a sealed jar. What is the mass of the products?", "16.0 g",
 [("4.0 g, because the smaller mass is used up by the bigger one", "Mass adds; nothing is lost."), ("10.0 g", "B's mass is also in the products."), ("60. g", "Masses add, not multiply.")],
 "Mass of products = mass of reactants: 16.0 g."),
("Balanced equation", "Which equation is balanced?", "2H₂O → 2H₂ + O₂",
 [("H₂O → H₂ + O₂, because each element appears on both sides", "O: 1 on the left, 2 on the right."), ("2H₂O → H₂ + O₂", "H: 4 vs 2."), ("H₂O → 2H₂ + O₂", "H: 2 vs 4.")],
 "4 H and 2 O on each side."),
("Balance with coefficients only", "A student balances Na + Cl₂ → NaCl as Na + Cl₂ → NaCl₂. What's wrong?", "NaCl₂ is not sodium chloride",
 [("Nothing; the chlorine atoms now match on both sides", "It changed the product's identity."), ("Na needs a subscript", "Never change subscripts."), ("Cl₂ should be Cl", "Chlorine is diatomic.")],
 "Correct: 2Na + Cl₂ → 2NaCl."),
("Diatomic elements", "Which formula is correct for nitrogen gas on its own?", "N₂",
 [("N, because a single element has only one atom in it", "Nitrogen is diatomic."), ("N₃", "Not the element."), ("NH₃", "That's ammonia.")],
 "N, O, H and the halogens stand alone as two-atom molecules."),
("Lowest whole-number ratio", "Which set of coefficients is correct for N₂ + H₂ → NH₃?", "1, 3, 2",
 [("2, 6, 4, since it also has equal atoms on both sides of the arrow", "Balanced, but not lowest terms."), ("1, 1, 1", "H doesn't balance."), ("1, 3, 1", "N doesn't balance.")],
 "N₂ + 3H₂ → 2NH₃, in lowest terms."),
("Synthesis", "Which reaction is a synthesis?", "4Rb + O₂ → 2Rb₂O",
 [("2H₂O → 2H₂ + O₂, since it involves the elements hydrogen and oxygen", "One compound breaking apart: decomposition."), ("Zn + 2HCl → ZnCl₂ + H₂", "Single displacement."), ("CH₄ + 2O₂ → CO₂ + 2H₂O", "Combustion.")],
 "Two reactants combine into one product."),
("Decomposition", "Which reaction is a decomposition?", "2KClO₃ → 2KCl + 3O₂",
 [("CaO + CO₂ → CaCO₃, because it has carbon and oxygen in it", "Two combine into one: synthesis."), ("Cl₂ + 2KI → 2KCl + I₂", "Single displacement."), ("NaOH + HCl → NaCl + H₂O", "Double displacement.")],
 "One reactant breaks into two products."),
("Single displacement", "Which reaction is a single displacement?", "Fe + CuSO₄ → FeSO₄ + Cu",
 [("AgNO₃ + NaCl → AgCl + NaNO₃, because silver switches its partner", "Two compounds swap: double."), ("2Mg + O₂ → 2MgO", "Synthesis."), ("CaCO₃ → CaO + CO₂", "Decomposition.")],
 "An element replaces another element in a compound."),
("Double displacement", "Which reaction is a double displacement?", "BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl",
 [("Zn + 2AgNO₃ → Zn(NO₃)₂ + 2Ag, because there are two products", "An element reacts: single displacement."), ("2H₂ + O₂ → 2H₂O", "Synthesis."), ("C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", "Combustion.")],
 "Two compounds swap partners."),
("Combustion", "Which reaction is combustion?", "C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O",
 [("2Mg + O₂ → 2MgO, because magnesium burns with a bright flame", "No hydrocarbon; it's a synthesis by the class pattern."), ("CaCO₃ → CaO + CO₂", "Decomposition."), ("H₂CO₃ → H₂O + CO₂", "Decomposition.")],
 "A CₓHᵧ(OH) fuel + O₂ → CO₂ + H₂O."),
("Metal + nonmetal synthesis", "Predict the product: Ca + Cl₂ →", "CaCl₂",
 [("CaCl, because one calcium atom pairs with one chlorine atom", "Ca²⁺ needs two Cl⁻."), ("Ca₂Cl", "Wrong ratio."), ("CaCl₂ + H₂", "No hydrogen in the reactants.")],
 "Ca²⁺ and Cl⁻ crisscross to CaCl₂."),
("Metal oxide + water", "What forms when Na₂O reacts with water?", "NaOH, a base",
 [("H₂SO₄, an acid, because water always makes acids with oxides", "Metal oxides make bases."), ("Na + H₂O₂", "Not the pattern."), ("NaCl", "No chlorine.")],
 "Metal oxide + water → metal hydroxide (base): Na₂O + H₂O → 2NaOH."),
("Nonmetal oxide + water", "What forms when CO₂ reacts with water?", "H₂CO₃, an acid",
 [("A metal hydroxide base, because water is part of every base", "Nonmetal oxides make acids."), ("C + H₂O₂", "Not the pattern."), ("CH₄ + O₂", "Not the pattern.")],
 "Nonmetal oxide + water → acid: CO₂ + H₂O → H₂CO₃."),
("Binary compound decomposing", "Predict the products: 2NaCl → (electricity)", "2Na + Cl₂",
 [("Na₂ + Cl, keeping the same number of atoms as written", "Na is monatomic; chlorine is diatomic."), ("NaCl₂", "That's not decomposing."), ("Na + Cl", "Chlorine must be Cl₂.")],
 "A binary compound breaks into its elements; chlorine is diatomic."),
("Metal carbonate decomposing", "Heating MgCO₃ produces…", "MgO + CO₂",
 [("Mg + C + O₃, because every element separates when it is heated", "Carbonates give an oxide and CO₂."), ("MgO + CO", "It's CO₂."), ("Mg(OH)₂ + CO₂", "No hydrogen.")],
 "Carbonate → metal oxide + carbon dioxide."),
("Metal chlorate decomposing", "Heating NaClO₃ produces…", "NaCl + O₂",
 [("NaO + ClO₂, because the chlorate group splits in half", "Chlorates give a chloride and O₂."), ("Na + Cl₂ + O₂", "The chloride stays together."), ("NaClO + O", "Oxygen is O₂.")],
 "Chlorate → chloride + oxygen: 2NaClO₃ → 2NaCl + 3O₂."),
("Metal hydroxide decomposing", "Heating Mg(OH)₂ produces…", "MgO + H₂O",
 [("Mg + H₂ + O₂, since the compound breaks all the way into elements", "Hydroxides give an oxide and water."), ("MgH₂ + O₂", "Not the pattern."), ("MgO + H₂", "Water forms, not H₂.")],
 "Hydroxide → metal oxide + water."),
("Combustion products", "What are the products when butane, C₄H₁₀, burns completely?", "CO₂ and H₂O",
 [("C and H₂, because the fuel breaks back into its elements", "Combustion adds oxygen."), ("CO₂ and H₂", "Hydrogen ends up in water."), ("CH₄ and O₂", "Not products.")],
 "Every hydrocarbon burns to CO₂ + H₂O."),
("Balancing combustion", "Balance CH₄ + O₂ → CO₂ + H₂O. What is O₂'s coefficient?", "2",
 [("1, since there is only one methane molecule reacting here", "4 O are needed on the right."), ("3", "Count O: 2 + 2 = 4."), ("4", "4 O atoms is 2 O₂.")],
 "CH₄ + 2O₂ → CO₂ + 2H₂O: right side has 4 O, so 2 O₂."),
("Activity series", "On the activity series, Zn is above Cu. What does that tell you?", "Zn can replace Cu in its compounds",
 [("Cu can replace Zn in its compounds, since it's more valuable", "Lower metals can't replace higher ones."), ("Zn and Cu never react", "Zn displaces Cu²⁺."), ("Cu is more reactive", "Higher = more reactive.")],
 "A metal replaces any metal below it."),
("More reactive metal replaces less reactive", "Predict: Ni + Pb(NO₃)₂ →", "Ni(NO₃)₂ + Pb",
 [("NR, because nickel and lead are both transition-type metals", "Ni is above Pb, so it reacts."), ("NiPb + NO₃", "Not the pattern."), ("Ni(NO₃)₂ + PbO", "Lead comes out as an element.")],
 "Ni is above Pb: it takes lead's place."),
("No reaction (NR)", "Predict: Ag + KNO₃ →", "NR",
 [("AgNO₃ + K, since silver is a metal that can replace potassium", "Ag is far below K."), ("Ag₂O + KN", "No such pattern."), ("AgK + NO₃", "No.")],
 "Silver can't replace a more reactive metal: no reaction."),
("Metals above hydrogen", "Which metal will make H₂ bubbles in hydrochloric acid?", "Magnesium",
 [("Copper, because copper is a good conductor of electricity", "Cu is below H."), ("Silver", "Below H."), ("Gold", "Below H.")],
 "Metals above H replace hydrogen from acids: Mg + 2HCl → MgCl₂ + H₂."),
("Metals below hydrogen", "A copper wire is placed in HCl. What happens?", "No reaction",
 [("CuCl₂ and H₂ gas form, since copper is a reactive metal", "Cu is below H."), ("Copper melts", "Not from HCl."), ("Chlorine gas bubbles off", "No.")],
 "Cu is below hydrogen, so it can't replace H from acids."),
("Most active metals and water", "Predict: 2K + 2H₂O →", "2KOH + H₂",
 [("K₂O + H₂, since metals always form an oxide in water", "The most active metals make hydroxides."), ("NR", "K reacts with cold water."), ("2KH + O₂", "No.")],
 "Very active metals + cold water → hydroxide + hydrogen gas."),
("Less reactive metals lose electrons less readily", "Why does gold stay shiny for centuries?", "It holds its electrons tightly and rarely reacts",
 [("It is so soft that rust and tarnish simply rub off it", "Gold doesn't form rust to begin with."), ("It's coated with oil", "No."), ("It's very reactive", "It's at the bottom.")],
 "Metals low on the series lose electrons less readily."),
("Halogen activity order", "Which halogen is the most reactive?", "Fluorine",
 [("Iodine, because it is the largest halogen and holds the most", "Reactivity decreases down the group."), ("Bromine", "Below Cl."), ("Chlorine", "Below F.")],
 "F₂ > Cl₂ > Br₂ > I₂."),
("Halogen replaces a lower halide", "Predict: Br₂ + 2NaCl →", "NR",
 [("2NaBr + Cl₂, because bromine is the newer element in the mix", "Br₂ is below Cl₂, so it can't replace it."), ("NaBrCl", "No."), ("2Na + BrCl", "No.")],
 "A halogen only replaces halides below it."),
("Driving force", "KNO₃(aq) + NaCl(aq) → KCl + NaNO₃. All products are soluble. What happens?", "No reaction",
 [("A white precipitate forms, because two salts were mixed together", "All products stay dissolved."), ("Gas bubbles", "No gas forms."), ("Water forms", "No H⁺ or OH⁻.")],
 "No precipitate, water or gas: NR."),
("Carbonic acid breaks down", "Na₂CO₃ + 2HCl → 2NaCl + H₂CO₃. What do you actually see?", "Bubbling, from CO₂ gas",
 [("A solid H₂CO₃ precipitate forming at the bottom of the test tube", "H₂CO₃ breaks apart, it doesn't settle."), ("Nothing", "Gas forms."), ("A color change", "No color change listed.")],
 "H₂CO₃ → H₂O + CO₂(g), so it fizzes."),
("Mole", "Why do chemists count in moles?", "Atoms are far too small to count one by one",
 [("A mole is the mass of exactly one atom of carbon on a balance", "A mole is a count, not one atom's mass."), ("Moles are larger than atoms", "A mole is a number."), ("Grams can't be measured", "They can.")],
 "A mole groups 6.022 × 10²³ particles, like a giant dozen."),
("Avogadro's number", "How many molecules are in 1.00 mol of water?", "6.022 × 10²³",
 [("18.0 molecules, because that's the molar mass of water", "That's grams per mole."), ("3 molecules", "3 atoms per molecule."), ("6.022 × 10⁻²³", "Negative exponent is wrong.")],
 "One mole of anything = 6.022 × 10²³ particles."),
("Moles to particles", "How many atoms are in 2.50 mol of iron?", "1.51 × 10²⁴ atoms",
 [("2.41 × 10²³ atoms because you divide by Avogadro's number", "Multiply moles by Avogadro."), ("1.51 × 10²³ atoms", "2.5 × 6.022 = 15.06 → 1.51 × 10²⁴."), ("2.50 atoms", "Moles aren't atoms.")],
 "2.50 × 6.022 × 10²³ = 1.51 × 10²⁴."),
("Particles to moles", "How many moles is 1.204 × 10²⁴ molecules of CO₂?", "2.000 mol",
 [("7.25 × 10⁴⁷ mol because you multiply by Avogadro's number", "Divide particles by Avogadro."), ("0.500 mol", "Upside down."), ("1.204 mol", "Must divide.")],
 "1.204 × 10²⁴ ÷ 6.022 × 10²³ = 2.000 mol."),
("Coefficients as moles", "In N₂ + 3H₂ → 2NH₃, how many moles of H₂ react with 1 mol N₂?", "3 mol",
 [("2 mol, because that's the number in front of the product", "That's NH₃'s coefficient."), ("1 mol", "Read H₂'s coefficient."), ("6 mol", "That's H atoms in 3 H₂.")],
 "Coefficients give mole amounts: 3 mol H₂."),
("Mole ratio", "For 2Al + 3Cl₂ → 2AlCl₃, which mole ratio converts mol Cl₂ to mol AlCl₃?", "2 mol AlCl₃ / 3 mol Cl₂",
 [("3 mol Cl₂ / 2 mol AlCl₃, since Cl₂ is the one given in the problem", "Given goes on the bottom."), ("1 mol AlCl₃ / 1 mol Cl₂", "Use the coefficients."), ("6 mol AlCl₃ / 1 mol Cl₂", "No such ratio.")],
 "Wanted on top, given on the bottom."),
("Mole-to-mole conversion", "2H₂ + O₂ → 2H₂O. How many moles of water form from 4.0 mol O₂?", "8.0 mol",
 [("2.0 mol, because you divide by the coefficient of water", "Ratio is 2 H₂O : 1 O₂."), ("4.0 mol", "Ratio isn't 1:1."), ("16 mol", "Ratio is 2, not 4.")],
 "4.0 mol O₂ × 2 mol H₂O / 1 mol O₂ = 8.0 mol."),
("Moles to molecules of another substance", "N₂ + 3H₂ → 2NH₃. How many NH₃ molecules form from 0.50 mol N₂?", "6.0 × 10²³",
 [("3.0 × 10²³, because 0.50 mol is half of Avogadro's number", "Use the 2:1 ratio first: 1.0 mol NH₃."), ("1.0", "That's moles."), ("1.2 × 10²⁴", "Ratio is 2, not 4.")],
 "0.50 mol N₂ × 2 = 1.0 mol NH₃ × 6.022 × 10²³ = 6.0 × 10²³."),
]

S = Seq(61)
TIPS = ["Classify first: how many reactants and products, and are they elements or compounds?", "Single displacement: check the activity series before writing products. Double displacement: look for a solid, water or gas.", "Balance with coefficients only; write all coefficients including 1s when the question asks for them."]
COEF = "Type the coefficients in order, separated by commas, including 1s (for example 2,1,2)."
def co(s):  # accepted forms of a coefficient list
    return [s, s.replace(",", ", "), s.replace(",", " ")]
PROD = "Type the products, unbalanced is fine (for example ZnCl2 + Cu), or NR if there is no reaction."
def pr(*opts):
    out = []
    for o in opts:
        out += [o, o.replace("+", " + ").replace("  ", " ")]
        if " + " in o or "+" in o:
            parts = [p.strip() for p in o.split("+")]
            if len(parts) == 2: out += [parts[1] + " + " + parts[0]]
    if "NR" in opts: out += ["no reaction", "nr"]
    return out
PRACTICE = [
 dict(name="MCQ: equations and types", mode="practice", tips=TIPS, questions=[
  mcq(S, "A1", "Balancing", "When Fe₃O₄ + Al → Al₂O₃ + Fe is balanced in lowest terms, what is the coefficient of Fe?", "9",
      [("3, because there are three iron atoms on the left side", "Fe₃O₄ needs a coefficient of 3 first."), ("4", "That's O in one Fe₃O₄."), ("8", "That's Al.")], "3Fe₃O₄ + 8Al → 4Al₂O₃ + 9Fe."),
  mcq(S, "A2", "Balancing", "Which is the correctly balanced combustion of propane?", "C₃H₈ + 5O₂ → 3CO₂ + 4H₂O",
      [("C₃H₈ + O₂ → CO₂ + H₂O, since every element appears on both sides", "Not balanced."), ("C₃H₈ + 3O₂ → 3CO₂ + 4H₂O", "O: 6 vs 10."), ("C₃H₈ + 5O₂ → 3CO₂ + 8H₂O", "H: 8 vs 16.")], "C first (3), then H (4 H₂O), then O: 6 + 4 = 10 → 5 O₂."),
  mcq(S, "A3", "Reaction types", "2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O is which type?", "Combustion",
      [("Synthesis, because oxygen is combined with another substance", "Products are CO₂ and H₂O: combustion."), ("Decomposition", "Two reactants."), ("Single displacement", "No free element swaps in.")], "Hydrocarbon + O₂ → CO₂ + H₂O."),
  mcq(S, "A4", "Reaction types", "Pb(NO₃)₂ + 2KI → PbI₂ + 2KNO₃ is which type?", "Double displacement",
      [("Single displacement, because iodine replaces the nitrate", "Two compounds swap partners."), ("Synthesis", "Two products."), ("Decomposition", "Two reactants.")], "AX + BY → AY + BX."),
  mcq(S, "A5", "Predicting products", "Which reaction will NOT happen?", "Cu + FeSO₄ → Fe + CuSO₄",
      [("Fe + CuSO₄ → Cu + FeSO₄, because iron is the cheaper of the two metals", "Fe is above Cu, so this one happens."), ("Zn + 2HCl → ZnCl₂ + H₂", "Zn is above H."), ("Cl₂ + 2KI → 2KCl + I₂", "Cl₂ is above I₂.")], "Cu is below Fe, so it can't replace it."),
  mcq(S, "A6", "Predicting products", "Aluminum is placed in silver nitrate. Which balanced equation is right?", "Al + 3AgNO₃ → Al(NO₃)₃ + 3Ag",
      [("Al + AgNO₃ → AlNO₃ + Ag, since one atom swaps for one atom", "Al is 3+: Al(NO₃)₃."), ("Ag + AlNO₃ → AgNO₃ + Al", "Backward."), ("NR", "Al is above Ag.")], "Al³⁺ needs three NO₃⁻; three Ag form."),
  mcq(S, "A7", "Conservation of mass", "Why must equations be balanced?", "Atoms are neither created nor destroyed",
      [("Coefficients always need to add up to the same total on both sides", "Atoms balance, not coefficient sums."), ("To make products heavier", "Mass stays the same."), ("To show the speed", "Equations don't show speed.")], "Conservation of mass: same atoms on both sides."),
 ]),
 dict(name="MCQ: activity series and moles", mode="practice", tips=TIPS, questions=[
  mcq(S, "B1", "Activity series", "Metal X replaces copper from CuSO₄ but not zinc from ZnSO₄. Where is X?", "Between zinc and copper",
      [("Above zinc, because it was able to react with copper sulfate", "Then it would replace zinc too."), ("Below copper", "Then it couldn't replace copper."), ("Below hydrogen and copper", "It replaced copper.")], "It's above Cu but below Zn."),
  mcq(S, "B2", "Activity series", "Lithium is dropped into NaCl solution. What happens first?", "Li reacts with the water, making LiOH and H₂",
      [("Li replaces Na and solid sodium metal sinks to the bottom", "Li reacts with water first; Na can't exist in water."), ("Nothing; Li is below Na", "Li is above Na."), ("Chlorine gas forms", "Li doesn't displace Cl.")], "Very active metals react with cold water: 2Li + 2H₂O → 2LiOH + H₂."),
  mcq(S, "B3", "Moles", "N₂ + 3F₂ → 2NF₃. How many moles of NF₃ form from 2.5 mol N₂?", "5.0 mol",
      [("7.5 mol, because three fluorine molecules react with each nitrogen", "Use NF₃'s coefficient, 2."), ("1.25 mol", "Ratio flipped."), ("2.5 mol", "Ratio isn't 1:1.")], "2.5 × 2/1 = 5.0 mol NF₃."),
  mcq(S, "B4", "Moles", "2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O. How many mol O₂ react with 0.40 mol C₄H₁₀?", "2.6 mol",
      [("5.2 mol, because 13 oxygen molecules react with each butane", "Ratio is 13/2, not 13/1."), ("0.062 mol", "Ratio flipped."), ("1.6 mol", "That's for CO₂.")], "0.40 × 13/2 = 2.6 mol O₂."),
  mcq(S, "B5", "Moles", "2H₂ + O₂ → 2H₂O. How many water molecules form from 1.5 mol H₂?", "9.0 × 10²³",
      [("1.8 × 10²⁴, because two water molecules form from each H₂", "Ratio is 2:2 = 1:1."), ("1.5", "That's moles."), ("4.5 × 10²³", "Ratio isn't ½.")], "1.5 mol H₂ → 1.5 mol H₂O × 6.022 × 10²³ = 9.0 × 10²³."),
  mcq(S, "B6", "Moles", "HBr + KHCO₃ → H₂O + KBr + CO₂. How many CO₂ molecules form from 0.25 mol HBr?", "1.5 × 10²³",
      [("6.0 × 10²³, since each mole of acid makes one mole of gas", "0.25 mol, not 1 mol."), ("0.25", "That's moles."), ("4.2 × 10⁻²⁵", "Divided instead of multiplied.")], "1:1 ratio: 0.25 mol × 6.022 × 10²³ = 1.5 × 10²³."),
 ]),
 dict(name="Which type is it?", mode="practice", tips=[], questions=[
  lab("L1", "Reaction types", "Classify each reaction.", ["Synthesis", "Decomposition", "Single displacement", "Double displacement", "Combustion"], [
   ("CaO + CO2 -> CaCO3", 0, "Two combine into one."), ("NH4NO3 -> N2O + 2H2O", 1, "One breaks apart."),
   ("Cl2 + 2NaBr -> 2NaCl + Br2", 2, "An element swaps in."), ("H2SO4 + 2KOH -> K2SO4 + 2H2O", 3, "Partners swap."),
   ("C5H12 + 8O2 -> 5CO2 + 6H2O", 4, "Hydrocarbon burns."), ("PCl3 + Cl2 -> PCl5", 0, "Two combine."),
   ("2Al + 3CuCl2 -> 2AlCl3 + 3Cu", 2, "Al replaces Cu."), ("Ca(OH)2 -> CaO + H2O", 1, "Hydroxide breaks apart."),
  ]),
  lab("L2", "Predicting products", "Will each single displacement happen? Use the activity series.", ["Reaction", "No reaction"], [
   ("Zn + Pb(NO3)2", 0, "Zn is above Pb."), ("Cu + MgCl2", 1, "Cu is below Mg."), ("Fe + 2HCl", 0, "Fe is above H."),
   ("Ag + HCl", 1, "Ag is below H."), ("Cl2 + 2KBr", 0, "Cl₂ is above Br₂."), ("I2 + 2NaCl", 1, "I₂ is below Cl₂."),
   ("Ca + 2H2O", 0, "Ca reacts with cold water."), ("Ni + KCl", 1, "Ni is below K."),
  ]),
 ]),
 dict(name="Typed: balance it", mode="practice", tips=[COEF], questions=[
  frq("D1", "Balancing", "Balance these", "Give every coefficient in order.", [
   ("__Na + __Cl2 -> __NaCl", "2, 1, 2", co("2,1,2")),
   ("__Fe + __O2 -> __Fe2O3", "4, 3, 2", co("4,3,2")),
   ("__Al + __HCl -> __AlCl3 + __H2", "2, 6, 2, 3", co("2,6,2,3")),
   ("__N2 + __H2 -> __NH3", "1, 3, 2", co("1,3,2")),
  ]),
  frq("D2", "Balancing", "Balance these", "Give every coefficient in order.", [
   ("__CaCl2 + __Na3PO4 -> __Ca3(PO4)2 + __NaCl", "3, 2, 1, 6", co("3,2,1,6")),
   ("__C4H10 + __O2 -> __CO2 + __H2O", "2, 13, 8, 10", co("2,13,8,10")),
   ("__C2H5OH + __O2 -> __CO2 + __H2O", "1, 3, 2, 3", co("1,3,2,3")),
   ("__KClO3 -> __KCl + __O2", "2, 2, 3", co("2,2,3")),
  ]),
 ]),
 dict(name="Typed: predict the products", mode="practice", tips=[PROD], questions=[
  frq("P1", "Predicting products", "Single displacement", "Use the activity series.", [
   ("Zn + CuSO4 ->", "ZnSO4 + Cu", pr("ZnSO4+Cu")),
   ("Mg + HCl ->", "MgCl2 + H2", pr("MgCl2+H2")),
   ("Cu + ZnSO4 ->", "NR (Cu is below Zn)", pr("NR")),
   ("Cl2 + NaI ->", "NaCl + I2", pr("NaCl+I2")),
   ("Na + H2O ->", "NaOH + H2", pr("NaOH+H2")),
  ]),
  frq("P2", "Predicting products", "Synthesis and decomposition", "Predict the products.", [
   ("K + Br2 ->", "KBr", ["KBr"]),
   ("BaCO3 -> (heat)", "BaO + CO2", pr("BaO+CO2")),
   ("SO2 + H2O ->", "H2SO3", ["H2SO3"]),
   ("Li2O + H2O ->", "LiOH", ["LiOH"]),
  ]),
 ]),
 dict(name="Typed: mole ratios", mode="practice", tips=["Write the mole ratio from the balanced equation: wanted on top, given on the bottom.", "Type the number with its unit, like 4.0 mol."], questions=[
  frq("R1", "Moles", "Mole to mole", "2Al + 3Cl2 -> 2AlCl3", [
   ("Moles of AlCl3 from 0.90 mol Cl2?", "0.90 × 2/3 = 0.60 mol", ["0.60 mol", "0.60", "0.6 mol", "0.6"]),
   ("Moles of Cl2 needed for 5.0 mol Al?", "5.0 × 3/2 = 7.5 mol", ["7.5 mol", "7.5"]),
  ]),
  frq("R2", "Moles", "Mole to mole", "C3H8 + 5O2 -> 3CO2 + 4H2O", [
   ("Moles of O2 to burn 2.5 mol C3H8?", "2.5 × 5 = 12.5 mol", ["12.5 mol", "12.5", "13 mol"]),
   ("Moles of H2O from 0.60 mol C3H8?", "0.60 × 4 = 2.4 mol", ["2.4 mol", "2.4"]),
   ("Moles of CO2 from 10. mol O2?", "10. × 3/5 = 6.0 mol", ["6.0 mol", "6.0", "6 mol", "6"]),
  ]),
 ]),
 dict(name="Mock test", mode="exam", exam="Mock test", examTips=["Your Chapter 6 practice test mixes multiple choice on types, balancing and the activity series with balance-and-predict problems. This mock follows that shape.", "Turn the Timer on; finish both parts before you check."], tips=TIPS, questions=[
  mcq(S, "M1", "Reaction types", "2HgO → 2Hg + O₂ is an example of…", "Decomposition",
      [("Single displacement, because mercury is freed from oxygen", "One reactant breaking up is decomposition."), ("Synthesis", "One reactant."), ("Combustion", "No fuel burning.")], "One compound → elements."),
  mcq(S, "M2", "Activity series", "Which is the best reason aluminum replaces iron in Fe₂O₃?", "Aluminum is higher on the activity series",
      [("Iron is a heavier metal and is easier to push out of the compound", "Mass doesn't decide it."), ("Aluminum is a nonmetal", "It's a metal."), ("Iron is more reactive", "Then it wouldn't be replaced.")], "A higher metal displaces a lower one."),
  mcq(S, "M3", "Balancing", "In the balanced equation __Na + __H₂O → __NaOH + __H₂, the coefficient of H₂O is…", "2",
      [("1, because one water molecule reacts with each sodium atom", "H: 2 in H₂O vs 1 + 2 on the right; needs 2."), ("3", "Too many."), ("4", "Not lowest terms.")], "2Na + 2H₂O → 2NaOH + H₂."),
  mcq(S, "M4", "Moles", "2C₆H₁₀ + 17O₂ → 12CO₂ + 10H₂O. Moles of H₂O from 0.017 mol O₂?", "0.010 mol",
      [("0.029 mol, because you multiply by 17 and divide by 10", "Ratio is wanted/given = 10/17."), ("0.17 mol", "Times 10 only."), ("0.0034 mol", "Wrong ratio.")], "0.017 × 10/17 = 0.010 mol."),
  frq("M5", "Balancing", "Balance", COEF, [("__Mg + __HNO3 -> __Mg(NO3)2 + __H2", "1, 2, 1, 1", co("1,2,1,1")), ("__Fe2O3 + __C -> __Fe + __CO2", "2, 3, 4, 3", co("2,3,4,3"))]),
  frq("M6", "Predicting products", "Predict", PROD, [("Fe + CuCl2 ->", "FeCl2 + Cu", pr("FeCl2+Cu")), ("Au + HCl ->", "NR", pr("NR")), ("Br2 + KI ->", "KBr + I2", pr("KBr+I2"))]),
 ]),
]

MIDTERM_TIPS = ["These match the written part of your midterm checklist: word equations to formulas with states, does it react, ionic equations, redox and moles.", "Self-mark against the model, or use Grade with Gemini if you've set it up."]
PRACTICE.insert(len(PRACTICE) - 1, dict(name="Midterm written practice", mode="practice", tips=MIDTERM_TIPS, questions=[
  frq("X1", "Word equations", "Words to a balanced equation", "Aluminum metal reacts with oxygen gas to form solid aluminum oxide.", [
   ("Balanced equation with states", "4Al(s) + 3O2(g) -> 2Al2O3(s)"),
   ("Why is the product Al₂O₃ and not AlO?", "Al forms Al³⁺ and O forms O²⁻. The compound must be neutral: 2(+3) + 3(−2) = 0."),
   ("What type of reaction is it?", "Synthesis: two substances join into one product."),
  ]),
  frq("X2", "Word equations", "Words to a balanced equation", "Solid sodium is dropped into liquid water, forming aqueous sodium hydroxide and hydrogen gas.", [
   ("Balanced equation with states", "2Na(s) + 2H2O(l) -> 2NaOH(aq) + H2(g)"),
   ("Why is hydrogen written H₂, not H?", "Hydrogen is diatomic: alone it exists as H₂ molecules."),
   ("What type of reaction is it?", "Single displacement: Na replaces one H in water."),
  ]),
  frq("X3", "Moles", "Mole conversions", "A sample holds 9.00 g of water, H2O (molar mass 18.0 g/mol). Use Avogadro's number, 6.022 × 10²³.", [
   ("Moles of water", "9.00 g ÷ 18.0 g/mol = 0.500 mol"),
   ("Molecules of water", "0.500 mol × 6.022 × 10²³ = 3.01 × 10²³ molecules"),
   ("Atoms of hydrogen", "2 H per molecule: 6.02 × 10²³ H atoms"),
  ]),
 ]))

GUIDE = {
 "flows": [
  {"id": "F1", "title": "Balancing an equation", "deck": 1, "steps": ["Write correct formulas (diatomic elements as X₂)", "Count atoms of each element on both sides", "Change coefficients only, one element at a time (save H and O, or O₂, for last)", "Treat a polyatomic ion that appears on both sides as one unit", "Check every element; reduce to the lowest whole numbers"]},
  {"id": "F2", "title": "Predicting products", "deck": 3, "steps": ["Classify: one reactant → decomposition; two elements → synthesis; element + compound → single displacement; two compounds → double displacement; fuel + O₂ → combustion", "Single displacement: is the free element higher on the activity series? If not, NR", "Double displacement: swap partners; NR unless a precipitate, water or gas forms", "Write product formulas from ion charges (crisscross)", "Balance"]},
  {"id": "F3", "title": "Mole problems", "deck": 4, "steps": ["Balance the equation", "Moles given × (coefficient wanted ÷ coefficient given) = moles wanted", "Molecules wanted = moles wanted × 6.022 × 10²³", "Given molecules? Divide by 6.022 × 10²³ first"]},
 ],
 "tables": [
  {"title": "The five reaction types (midterm guide)", "deck": 2, "rows": [["Type", "Pattern", "Example"], ["Synthesis", "A + X → AX", "2Mg + O₂ → 2MgO"], ["Decomposition", "AX → A + X", "2HgO → 2Hg + O₂"], ["Single displacement", "A + BX → AX + B; Y + AX → AY + X", "Zn + CuSO₄ → ZnSO₄ + Cu"], ["Double displacement", "AX + BY → AY + BX", "BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl"], ["Combustion", "CₓHᵧ(OH) + O₂ → CO₂ + H₂O", "CH₄ + 2O₂ → CO₂ + 2H₂O"]]},
  {"title": "Activity series of metals (your Activity Series worksheet)", "deck": 3, "rows": [["Rank", "Metals", "Notes"], ["Most active", "Li, Rb, K, Cs, Ba, Sr, Ca, Na", "Replace H from cold water and acids"], ["", "Mg, Al, Ti, Mn, Zn, Cr, Fe, Co, Ni, Sn, Pb", "Replace H from acids only"], ["", "H", "Hydrogen"], ["Least active", "Cu, Hg, Ag, Pt, Au", "Don't replace H"]]},
  {"title": "Halogens", "deck": 3, "rows": [["Most active → least"], ["F₂ > Cl₂ > Br₂ > I₂"]]},
  {"title": "Decomposition patterns", "deck": 2, "rows": [["Compound", "Breaks into"], ["Binary compound", "Its two elements"], ["Metal carbonate", "Metal oxide + CO₂"], ["Metal chlorate", "Metal chloride + O₂"], ["Metal hydroxide", "Metal oxide + H₂O"]]},
 ],
 "cheat": [
  {"title": "Equation basics", "kind": "list", "items": ["Reactants → products; → reads \"yields\"", "(s) solid, (l) liquid, (g) gas, (aq) dissolved in water", "Balance with coefficients, never subscripts; lowest whole numbers", "Diatomic: H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂", "Conservation of mass: mass of reactants = mass of products"]},
  {"title": "Predicting", "kind": "list", "items": ["Metal replaces any metal below it; else NR", "Metals above H + acid → salt + H₂", "Li, K, Ba, Sr, Ca, Na + cold water → hydroxide + H₂", "Halogens: F₂ > Cl₂ > Br₂ > I₂", "Double displacement needs a precipitate, water or gas; H₂CO₃ → CO₂ + H₂O", "Metal oxide + water → base; nonmetal oxide + water → acid", "Combustion → CO₂ + H₂O; balance C, H, then O"]},
  {"title": "Moles", "kind": "list", "items": ["1 mol = 6.022 × 10²³ particles", "Mole ratio = coefficient wanted / coefficient given", "mol → molecules: × 6.022 × 10²³; molecules → mol: ÷"]},
 ],
}

TREES = ["""
REACTION TYPES
├─ One reactant → Decomposition
│  ├─ Binary → elements
│  ├─ Carbonate → oxide + CO₂
│  ├─ Chlorate → chloride + O₂
│  └─ Hydroxide → oxide + H₂O
├─ Fuel (CₓHᵧ) + O₂ → Combustion → CO₂ + H₂O
├─ Two reactants → one product → Synthesis
├─ Element + compound → Single displacement
│  └─ Element higher on the series? yes → swap; no → NR
└─ Two compounds → Double displacement
   └─ Precipitate, water or gas? yes → reaction; no → NR
"""]

WATCH = [
 (3, "Your two activity series lists differ. The Activity Series worksheet goes Li, Rb, K, Cs, Ba, Sr, Ca, Na, Mg, Al, Ti, Mn, Zn, Cr, Fe, Co, Ni, Sn, Pb, H, Cu, Hg, Ag, Pt, Au; the Predicting Products reference guide has Li, K, Ba, Sr, Ca, Na, Mg, Al, Mn, Zn, Cr, Fe, Cd, Co, Ni, Sn, Pb, H, Sb, Bi, Cu, Hg, Ag, Pt, Au (no Rb, Cs or Ti; adds Cd, Sb, Bi). They agree on every comparison the kit asks about; use the one your test gives."),
 (3, "Your Predicting Products key answers \"Ca + H₂O → CaO + H₂.\" By the reference guide's own rule (Li, K, Ba, Sr, Ca, Na + cold water → hydroxide + H₂), it should be Ca(OH)₂ + H₂."),
 (2, "Your Ch 6 review key writes the decomposition of K₃P as \"3K + LP\": that's a scanning error for 2K₃P → 6K + P (or with P₄). VERIFY the form your teacher wants for phosphorus."),
 (3, "The review key's AgNO₃ + Cd₃(PO₃)₂ answer reads \"2Ag,PO4\"; by the formulas given it should be Ag₃PO₃ (silver phosphite). VERIFY."),
 (3, "The review key gives Ti(OH)₂ + CaCO₃ → TiCO₃ + Ca(OH)₂ as a reaction. Both reactants are insoluble, so a double displacement between them isn't expected. VERIFY with your teacher."),
 (4, "Your Stoichiometry key gives 2.1 × 10²³ molecules for 0.45 mol HBr → CO₂ (1:1). 0.45 × 6.022 × 10²³ = 2.7 × 10²³, so the key looks wrong."),
 (4, "Avogadro's number: your Ch 6 lecture notes round it to 6.02 × 10²³; the midterm study guide uses 6.022 × 10²³. Either is fine for most answers; the kit uses 6.022."),
 (1, "Your Chapter 6 test practice file is titled \"Chapter 8 Test Practice\" (the textbook's chapter number). Same material."),
 (1, "Diatomic elements (H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂) are used all through your worksheets but never listed as a rule in your files."),
]

if __name__ == "__main__":
    write(globals())
