# Chapter 7: Reactions in Aqueous Solutions.
# Sources (David's Drive, Pre-AP Chemistry/Chapter 7 and Midterm 2026): Ch 7 aqueous notes (driving forces,
# solubility key, practice 9-14, Arrhenius, redox answers), Net Ionic Quizizz, Microchemistry lab, Mastering Net
# Ionic worksheet, Writing Net Ionic key, Midterm Study Guide. Problems are our own.
# Run: python3 scripts/content-src/ch07.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chemgen import f, Seq, mcq, tf, lab, frq, write

UNIT = "ch07-aqueous"

DECKS = [
("Aqueous Solutions and Driving Forces (Ch 7)", "Many reactions happen in water. Ionic compounds that dissolve break apart into ions, and a reaction happens when something pulls ions out of the solution.", [
 ("Aqueous solutions", "\"Aqueous\" means dissolved in water. A soluble ionic compound comes apart into its ions, which lets the solution conduct electricity.", [
  ("Aqueous solution", "A mixture in which a substance is dissolved in water, marked (aq).", "In water."),
  ("Dissociation", "A dissolving ionic compound separating into its ions: NaCl(aq) is really Na⁺ and Cl⁻.", "Comes apart into ions."),
  ("Electrolyte", "A substance whose water solution conducts electricity because it contains moving ions.", "Ions carry current."),
  ("Strong electrolyte", "A substance that breaks completely into ions in water, such as soluble salts, strong acids and strong bases.", "All ions."),
 ]),
 ("The four driving forces", "A reaction happens in solution when one of four things forms or moves.", [
  ("Driving force: a solid forms", "Two solutions make an insoluble product that drops out: a precipitation reaction.", "Precipitate."),
  ("Driving force: water forms", "An acid's H⁺ and a base's OH⁻ combine into H₂O: an acid-base reaction.", "H₂O forms."),
  ("Driving force: electrons transfer", "One substance loses electrons and another gains them: a redox reaction.", "e⁻ move."),
  ("Driving force: a gas forms", "A product escapes the solution as bubbles, such as CO₂ or H₂.", "Bubbles."),
  ("Precipitate", "An insoluble solid formed when two aqueous solutions are mixed.", "The solid that drops out."),
  ("Precipitation reaction", "A double displacement in which two solutions form a precipitate.", "Mix two clear → solid."),
 ]),
]),
("Solubility Rules (Ch 7)", "Solubility rules predict whether an ionic compound dissolves (aq) or stays solid (s). Your notes say to apply them in order from rule 1: the first rule that fits wins.", [
 ("Always soluble", "Some ions make every compound they're in dissolve.", [
  ("Apply the rules in order", "Start at rule 1 and use the first rule that fits the compound; a later exception doesn't override it.", "First match wins."),
  ("Alkali metal and ammonium compounds", "Compounds of Li⁺, Na⁺, K⁺ (group 1) and NH₄⁺ are soluble.", "Group 1 and NH₄⁺: soluble."),
  ("Nitrates", "Compounds with NO₃⁻ are soluble.", "Nitrates dissolve."),
  ("Acetates", "Compounds with C₂H₃O₂⁻ are soluble.", "Acetates dissolve."),
 ]),
 ("Soluble with exceptions", "These are usually soluble, except with certain metal ions.", [
  ("Halides", "Cl⁻, Br⁻ and I⁻ compounds are soluble, except with Ag⁺, Pb²⁺ and Hg₂²⁺.", "Except Ag, Pb, Hg₂."),
  ("Sulfates", "SO₄²⁻ compounds are soluble, except with Ba²⁺, Sr²⁺, Ca²⁺, Pb²⁺ and Ag⁺.", "Except Ba, Sr, Ca, Pb, Ag."),
 ]),
 ("Usually insoluble", "These are usually insoluble, except with group 1 ions and NH₄⁺.", [
  ("Hydroxides", "OH⁻ compounds are insoluble, except with alkali metals and NH₄⁺.", "OH⁻ precipitates."),
  ("Carbonates", "CO₃²⁻ compounds are insoluble, except with alkali metals and NH₄⁺.", "CO₃²⁻ precipitates."),
  ("Phosphates", "PO₄³⁻ compounds are insoluble, except with alkali metals and NH₄⁺.", "PO₄³⁻ precipitates."),
  ("Sulfides", "S²⁻ compounds are insoluble, except with alkali metals and NH₄⁺.", "S²⁻ precipitates."),
 ]),
]),
("Writing Ionic Equations (Ch 7)", "The same reaction can be written three ways. The net ionic equation keeps only what actually changes.", [
 ("Three kinds of equations", "Molecular → complete ionic → net ionic.", [
  ("Molecular equation", "The balanced equation with every compound written as a whole formula, with states: Pb(NO₃)₂(aq) + 2KI(aq) → PbI₂(s) + 2KNO₃(aq).", "Whole formulas."),
  ("Complete ionic equation", "Every strong electrolyte that is (aq) is split into its ions; solids, liquids and gases stay together.", "Split the (aq)."),
  ("Net ionic equation", "The complete ionic equation with the spectator ions removed; it shows only the ions that react.", "Only what changes."),
  ("Spectator ions", "Ions that appear unchanged on both sides of the complete ionic equation.", "Watch, don't react."),
 ]),
 ("Rules while writing", "Know what you may split into ions.", [
  ("Keep solids, liquids and gases together", "Only (aq) strong electrolytes split; a precipitate (s), water (l) or a gas (g) is written as one formula.", "Don't split (s), (l), (g)."),
  ("Keep polyatomic ions whole", "NO₃⁻, SO₄²⁻ and other polyatomic ions stay as one ion when a compound splits.", "NO₃⁻ stays NO₃⁻."),
  ("Coefficients carry into ions", "2KNO₃(aq) splits into 2K⁺ + 2NO₃⁻; subscripts of single ions become coefficients (CaCl₂ → Ca²⁺ + 2Cl⁻).", "Count the ions."),
  ("Steps for a net ionic equation", "Predict products, add states with the solubility rules, balance, write the complete ionic equation, cancel spectators.", "Predict, state, balance, split, cancel."),
 ]),
]),
("Acids, Bases and Redox (Ch 7)", "Two more driving forces: water forming (acid + base) and electrons moving (oxidation-reduction).", [
 ("Acids and bases", "Your notes use the Arrhenius definitions.", [
  ("Arrhenius acid", "A substance that produces H⁺ ions in water.", "Gives H⁺."),
  ("Arrhenius base", "A substance that produces OH⁻ ions in water.", "Gives OH⁻."),
  ("Strong acids", "Acids that break completely into ions: HCl, HNO₃ and H₂SO₄ in your notes.", "HCl, HNO₃, H₂SO₄."),
  ("Strong bases", "Bases that break completely into ions: NaOH and KOH in your notes.", "NaOH, KOH."),
  ("Neutralization", "A strong acid and a strong base react to form water and a salt.", "Acid + base → salt + water."),
  ("Salt", "The ionic compound left from the base's cation and the acid's anion: HCl + NaOH → NaCl + H₂O.", "Cation from base, anion from acid."),
  ("Acid-base net ionic equation", "For a strong acid and strong base, the net ionic equation is H⁺(aq) + OH⁻(aq) → H₂O(l).", "H⁺ + OH⁻ → H₂O."),
 ]),
 ("Oxidation and reduction", "Redox reactions move electrons. Charges (oxidation numbers) show who lost and who gained.", [
  ("Oxidation", "Losing electrons; the charge goes up.", "LEO: lose e⁻ = oxidized."),
  ("Reduction", "Gaining electrons; the charge goes down.", "GER: gain e⁻ = reduced."),
  ("Redox reaction", "A reaction where electrons move from one substance to another; one is oxidized while another is reduced.", "Both at once."),
  ("Charge of a free element", "An uncombined element (Na, Cl₂, Cu) has a charge (oxidation number) of 0.", "Elements = 0."),
  ("Hydrogen and oxygen in compounds", "Hydrogen bonded to nonmetals is +1; oxygen is usually −2.", "H +1, O −2."),
  ("Single displacements are redox", "The free metal is oxidized and the metal ion is reduced: Cu + 2Ag⁺ → Cu²⁺ + 2Ag.", "Free metal loses e⁻."),
 ]),
]),
]

A = [
("Aqueous solution", "Which label means \"dissolved in water\"?", "(aq)",
 [("(l), since water itself is a liquid at room temperature", "(l) is a pure liquid."), ("(s)", "Solid."), ("(g)", "Gas.")],
 "Aqueous = (aq)."),
("Dissociation", "What particles are in a solution of CaCl₂(aq)?", "Ca²⁺ and Cl⁻ ions",
 [("Whole CaCl₂ molecules floating among the water molecules", "Ionic compounds come apart."), ("Ca and Cl₂", "Not atoms or molecules."), ("Ca⁺ and Cl₂⁻", "Wrong ions.")],
 "CaCl₂ → Ca²⁺ + 2Cl⁻."),
("Electrolyte", "Why does salt water light a conductivity bulb but sugar water doesn't?", "Salt water has ions that move charge",
 [("Sugar water is thicker, so it blocks the electric current", "Thickness isn't why."), ("Sugar is a metal", "It isn't."), ("Salt water is warmer", "Not the reason.")],
 "Dissolved ions conduct; sugar stays as neutral molecules."),
("Strong electrolyte", "Which is a strong electrolyte?", "KNO₃(aq)",
 [("C₁₂H₂₂O₁₁(aq), because sugar dissolves completely in water", "Sugar doesn't form ions."), ("H₂O(l)", "Pure water barely conducts."), ("AgCl(s)", "Doesn't dissolve.")],
 "A soluble salt breaks completely into ions."),
("Driving force: a solid forms", "Two clear solutions are mixed and the mix turns cloudy yellow. Which driving force?", "A solid forms",
 [("Electrons transfer, because a color change always means redox", "Cloudiness means a precipitate."), ("Water forms", "No acid and base."), ("A gas forms", "No bubbles.")],
 "Cloudiness = a precipitate."),
("Driving force: water forms", "HNO₃(aq) + KOH(aq) → ? Which driving force makes it happen?", "Water forms",
 [("A solid forms, since potassium nitrate settles to the bottom", "KNO₃ is soluble."), ("A gas forms", "No gas."), ("Nothing; it's NR", "H⁺ + OH⁻ make water.")],
 "Acid + base → water + salt."),
("Driving force: electrons transfer", "Zinc metal in CuSO₄ solution turns coated with copper. Which driving force?", "Electrons transfer",
 [("Water forms, because the reaction happens in a water solution", "No acid-base."), ("A gas forms", "No gas."), ("A solid precipitate forms from two solutions", "Only one solution; a metal reacts.")],
 "Zn loses electrons to Cu²⁺: redox."),
("Driving force: a gas forms", "Na₂CO₃(aq) + HCl(aq) fizzes. Which driving force?", "A gas forms",
 [("A solid forms, because sodium chloride drops out as a solid", "NaCl is soluble."), ("Electrons transfer", "No charge changes."), ("None", "Bubbles show CO₂.")],
 "H₂CO₃ breaks into CO₂ gas and water."),
("Precipitate", "In AgNO₃(aq) + NaCl(aq) → AgCl(s) + NaNO₃(aq), what is the precipitate?", "AgCl",
 [("NaNO₃, because it is the second product written in the equation", "NaNO₃ is (aq)."), ("AgNO₃", "A reactant."), ("NaCl", "A reactant.")],
 "The (s) product is the precipitate."),
("Precipitation reaction", "Which reaction is a precipitation reaction?", "BaCl₂(aq) + Na₂SO₄(aq) → BaSO₄(s) + 2NaCl(aq)",
 [("HCl(aq) + NaOH(aq) → NaCl(aq) + H₂O(l), since a new salt is made", "Water forms, not a solid: acid-base."), ("Zn + 2HCl → ZnCl₂ + H₂", "Redox with gas."), ("2H₂ + O₂ → 2H₂O", "Synthesis.")],
 "Two solutions form a solid."),
("Apply the rules in order", "AgNO₃: nitrates are soluble (an early rule), but silver makes halides insoluble. Is AgNO₃ soluble?", "Yes; the nitrate rule applies first",
 [("No, because any compound with silver in it is insoluble in water", "Silver's exception is for halides and sulfates."), ("Only when heated", "It's soluble."), ("It depends on the amount", "Rules say soluble.")],
 "Use the first rule that fits: nitrates are soluble."),
("Alkali metal and ammonium compounds", "Which compound is soluble?", "Na₂CO₃",
 [("CaCO₃, since calcium is a metal like sodium is", "Carbonates are insoluble unless group 1 or NH₄⁺."), ("BaCO₃", "Insoluble."), ("PbCO₃", "Insoluble.")],
 "Sodium compounds are always soluble."),
("Alkali metal and ammonium compounds", "KBr(aq) + (NH₄)₂S(aq) are mixed. What happens?", "No precipitate forms",
 [("K₂S precipitates, because sulfides are usually insoluble in water", "K⁺ and NH₄⁺ compounds are soluble."), ("NH₄Br precipitates", "Soluble."), ("A gas forms", "No.")],
 "Both possible products have K⁺ or NH₄⁺: all soluble."),
("Nitrates", "Pb(NO₃)₂(aq) + AgNO₃(aq) are mixed. Precipitate?", "None; every possible product is a nitrate",
 [("PbAg forms, because two metals always combine in solution", "Metals don't pair up."), ("Ag₂O", "No oxide."), ("PbO", "No oxide.")],
 "Both share the nitrate ion: nothing new forms."),
("Acetates", "Is NH₄C₂H₃O₂ soluble?", "Yes",
 [("No, because the acetate ion has carbon in it like a carbonate", "Acetate isn't carbonate."), ("Only in acid", "It's soluble."), ("Only when hot", "It's soluble.")],
 "Ammonium and acetate compounds are soluble."),
("Halides", "Which halide is insoluble?", "PbI₂",
 [("KI, since iodides are always insoluble in water", "Halides are usually soluble."), ("NaCl", "Soluble."), ("NH₄Br", "Soluble.")],
 "Halides of Ag⁺, Pb²⁺ and Hg₂²⁺ are insoluble."),
("Halides", "Pb(NO₃)₂(aq) + 2NaCl(aq) → ? Which product precipitates?", "PbCl₂",
 [("NaNO₃, because sodium and nitrate pair together as a solid", "Nitrates and sodium are soluble."), ("PbNa₂", "Not a compound."), ("Cl₂", "Not formed.")],
 "Pb²⁺ is an exception to the halide rule."),
("Sulfates", "Which sulfate is insoluble?", "BaSO₄",
 [("Na₂SO₄, since sulfates are generally insoluble compounds", "Sulfates are usually soluble."), ("CuSO₄", "Soluble."), ("MgSO₄", "Soluble.")],
 "Ba, Sr, Ca, Pb, Ag sulfates are insoluble."),
("Hydroxides", "Which hydroxide is soluble?", "KOH",
 [("Cu(OH)₂, because copper compounds dissolve to give blue solutions", "Cu(OH)₂ is insoluble."), ("Fe(OH)₃", "Insoluble."), ("Mg(OH)₂", "Insoluble.")],
 "Hydroxides dissolve only with alkali metals or NH₄⁺."),
("Hydroxides", "Zn(NO₃)₂(aq) + 2NaOH(aq) → ? What forms?", "A Zn(OH)₂ precipitate",
 [("No reaction, because zinc and sodium are both metals", "Zn(OH)₂ is insoluble."), ("NaZn", "Not a compound."), ("H₂ gas", "No acid.")],
 "Zn(OH)₂ is an insoluble hydroxide."),
("Carbonates", "Which carbonate is insoluble?", "CaCO₃",
 [("(NH₄)₂CO₃, since ammonium is a large polyatomic ion", "NH₄⁺ compounds are soluble."), ("Na₂CO₃", "Soluble."), ("K₂CO₃", "Soluble.")],
 "Carbonates are insoluble unless group 1 or NH₄⁺."),
("Phosphates", "3CaCl₂(aq) + 2Na₃PO₄(aq) → ? What precipitates?", "Ca₃(PO₄)₂",
 [("NaCl, because table salt crystals form when the two are mixed", "NaCl is soluble."), ("CaNa", "Not a compound."), ("Cl₃PO₄", "Not a compound.")],
 "Calcium phosphate is insoluble."),
("Sulfides", "CaS(aq) + Al(NO₃)₃(aq) are mixed. Which product is the precipitate?", "Aluminum sulfide",
 [("Calcium nitrate, because calcium compounds are usually insoluble", "Nitrates are soluble."), ("Calcium sulfide", "A reactant."), ("Aluminum nitrate", "A reactant.")],
 "Sulfides are insoluble except group 1 and NH₄⁺: Al₂S₃ precipitates."),
("Molecular equation", "Which is a molecular equation?", "AgNO₃(aq) + KCl(aq) → AgCl(s) + KNO₃(aq)",
 [("Ag⁺(aq) + Cl⁻(aq) → AgCl(s), since it shows the actual reaction", "That's the net ionic equation."), ("Ag⁺ + NO₃⁻ + K⁺ + Cl⁻ → AgCl + K⁺ + NO₃⁻", "Complete ionic."), ("Ag + Cl → AgCl", "Missing charges.")],
 "Molecular equations show whole formulas."),
("Complete ionic equation", "How is 2KNO₃(aq) written in a complete ionic equation?", "2K⁺(aq) + 2NO₃⁻(aq)",
 [("K₂(NO₃)₂, since the coefficient becomes a subscript on each ion", "Coefficients stay in front of each ion."), ("K⁺ + NO₃⁻", "Lost the 2."), ("2K + 2N + 6O", "Polyatomic ions stay whole.")],
 "Split into ions, keeping the coefficient."),
("Net ionic equation", "Net ionic equation for Pb(NO₃)₂(aq) + 2KI(aq) → PbI₂(s) + 2KNO₃(aq)?", "Pb²⁺(aq) + 2I⁻(aq) → PbI₂(s)",
 [("2K⁺(aq) + 2NO₃⁻(aq) → 2KNO₃(aq), the soluble product formed", "Those are spectators."), ("Pb²⁺ + 2NO₃⁻ → Pb(NO₃)₂", "Reactant, not reaction."), ("PbI₂(s) → Pb²⁺ + 2I⁻", "Backward.")],
 "Only the ions that form the precipitate."),
("Spectator ions", "In NaCl(aq) + AgNO₃(aq) → AgCl(s) + NaNO₃(aq), which are the spectators?", "Na⁺ and NO₃⁻",
 [("Ag⁺ and Cl⁻, because they are the ions that show up on the left", "They form the precipitate."), ("Na⁺ and Cl⁻", "Cl⁻ reacts."), ("Ag⁺ and NO₃⁻", "Ag⁺ reacts.")],
 "Na⁺ and NO₃⁻ appear unchanged on both sides."),
("Keep solids, liquids and gases together", "In a complete ionic equation, how is the precipitate BaSO₄(s) written?", "BaSO₄(s), as one formula",
 [("Ba²⁺(aq) + SO₄²⁻(aq), because it's an ionic compound", "A solid isn't dissolved; it stays together."), ("Ba + S + 4O", "No."), ("BaSO₄(aq)", "It's a solid.")],
 "Only (aq) strong electrolytes split into ions."),
("Keep polyatomic ions whole", "How does Na₂SO₄(aq) split into ions?", "2Na⁺ + SO₄²⁻",
 [("2Na⁺ + S²⁻ + 4O²⁻, splitting every element into its own ion", "Polyatomic ions stay whole."), ("Na₂⁺ + SO₄⁻", "Wrong charges."), ("2Na + SO₄", "Charges are missing.")],
 "Sulfate stays together as SO₄²⁻."),
("Coefficients carry into ions", "How many Cl⁻ ions come from 3CaCl₂(aq)?", "6Cl⁻",
 [("3Cl⁻, because there are three CaCl₂ units in the equation", "Each CaCl₂ has 2 Cl⁻."), ("2Cl⁻", "Forgot the 3."), ("Cl₆⁻", "Not how ions are written.")],
 "3 × 2 = 6 Cl⁻."),
("Steps for a net ionic equation", "A student writes the net ionic equation before checking which product is solid. What step was skipped?", "Adding states with the solubility rules",
 [("Balancing the equation, which must always come as the very last step", "States come before splitting."), ("Naming the compounds", "Not a step."), ("Finding the molar mass", "Not needed.")],
 "You must know which product is (s) to know what stays together."),
("Arrhenius acid", "Which substance is an Arrhenius acid?", "HNO₃",
 [("NaOH, because it contains hydrogen in its formula", "It gives OH⁻: a base."), ("NaCl", "A salt."), ("CH₄", "Doesn't release H⁺.")],
 "An Arrhenius acid gives H⁺ in water."),
("Arrhenius base", "Which substance is an Arrhenius base?", "KOH",
 [("HCl, because it dissolves completely into ions in water", "It gives H⁺: an acid."), ("KCl", "A salt."), ("H₂O₂", "Not a base.")],
 "An Arrhenius base gives OH⁻ in water."),
("Strong acids", "Which is a strong acid from your notes?", "H₂SO₄",
 [("H₂O, since water has hydrogen and can give away H⁺ ions", "Water isn't a strong acid."), ("NaOH", "A strong base."), ("NH₃", "Not an acid.")],
 "Strong acids in your notes: HCl, HNO₃, H₂SO₄."),
("Strong bases", "Which is a strong base from your notes?", "NaOH",
 [("HNO₃, since it breaks apart completely into ions in water", "A strong acid."), ("NaCl", "A salt."), ("H₂SO₄", "A strong acid.")],
 "Strong bases in your notes: NaOH, KOH."),
("Neutralization", "What are the products of HCl + KOH?", "KCl + H₂O",
 [("KH + ClOH, because the ions simply trade places with each other", "Products are a salt and water."), ("K + Cl + H₂", "No."), ("No reaction", "Water forms.")],
 "Acid + base → salt + water."),
("Salt", "H₂SO₄ + 2NaOH → ? + 2H₂O. What is the salt?", "Na₂SO₄",
 [("NaSO₄, since one sodium matches the one sulfate in the acid", "Sulfate is 2−: needs 2 Na⁺."), ("NaOH", "A reactant."), ("H₂S", "Not a salt.")],
 "Cation from the base (Na⁺) + anion from the acid (SO₄²⁻)."),
("Acid-base net ionic equation", "What is the net ionic equation for HNO₃(aq) + KOH(aq)?", "H⁺(aq) + OH⁻(aq) → H₂O(l)",
 [("K⁺(aq) + NO₃⁻(aq) → KNO₃(s), since a salt is a product", "KNO₃ is soluble; K⁺ and NO₃⁻ are spectators."), ("HNO₃ + KOH → KNO₃ + H₂O", "That's the molecular equation."), ("H₂ + O₂ → H₂O", "No.")],
 "Every strong acid + strong base nets to H⁺ + OH⁻ → H₂O."),
("Oxidation", "Mg becomes Mg²⁺. What happened to magnesium?", "It was oxidized",
 [("It was reduced, because it gained a positive two charge", "Charge up = electrons lost = oxidized."), ("Nothing", "Its charge changed."), ("It gained electrons", "It lost 2.")],
 "Losing electrons raises the charge: oxidation."),
("Reduction", "Cu²⁺ becomes Cu. What happened to copper?", "It was reduced",
 [("It was oxidized, because it lost its positive charge entirely", "Gaining electrons lowers the charge: reduction."), ("It lost electrons", "It gained 2."), ("Nothing", "Its charge changed.")],
 "Charge down = gained electrons = reduced."),
("Redox reaction", "In 2Na + Cl₂ → 2NaCl, which is oxidized and which is reduced?", "Na oxidized; Cl reduced",
 [("Cl oxidized and Na reduced, since chlorine is the more reactive one", "Na goes 0 → +1; Cl goes 0 → −1."), ("Both oxidized", "One must be reduced."), ("Neither; it's synthesis", "Electrons move.")],
 "Na loses an electron (0 → +1); Cl gains one (0 → −1)."),
("Charge of a free element", "What is the charge (oxidation number) of the Cl atoms in Cl₂?", "0",
 [("−1, because chlorine always forms ions with a negative one charge", "Only in compounds; the free element is 0."), ("−2", "Not chlorine."), ("+1", "Not here.")],
 "Uncombined elements have an oxidation number of 0."),
("Hydrogen and oxygen in compounds", "In CH₄, H is +1. What is carbon's charge (oxidation number)?", "−4",
 [("+4, because carbon is in group 4A of the periodic table", "4 H at +1 = +4, so C must be −4."), ("0", "Only as a free element."), ("−1", "Must total 0.")],
 "C + 4(+1) = 0 → C = −4. In CO₂ it's +4, so burning CH₄ oxidizes C."),
("Single displacements are redox", "Zn + 2HCl → ZnCl₂ + H₂. Which is reduced?", "Hydrogen (H⁺ → H₂)",
 [("Zinc, because it becomes part of a compound with chlorine", "Zn: 0 → +2 is oxidation."), ("Chlorine", "Stays −1: spectator."), ("Nothing", "Electrons move.")],
 "H⁺ gains electrons (+1 → 0): reduced."),
]

S = Seq(71)
TIPS = ["Solubility: start at rule 1 and stop at the first rule that fits.", "Only (aq) strong electrolytes split into ions; (s), (l) and (g) stay together.", "Oxidized = charge goes up (lost e⁻); reduced = charge goes down (gained e⁻)."]
PPT = ["Type the formula of the precipitate (for example PbI2), or none if no precipitate forms. Formulas are case-sensitive: Co is not CO."]
def none_(): return ["none", "NR", "nr", "no precipitate"]
PRACTICE = [
 dict(name="MCQ: solubility and precipitates", mode="practice", tips=TIPS, questions=[
  mcq(S, "A1", "Solubility", "Which list has only soluble compounds?", "Calcium nitrate, copper(II) chloride, ammonium phosphate",
      [("Silver chloride, sodium nitrate and potassium sulfate in water", "AgCl is insoluble."), ("Barium sulfate, sodium chloride, KNO₃", "BaSO₄ is insoluble."), ("Calcium carbonate, KCl, NaNO₃", "CaCO₃ is insoluble.")], "Nitrate, chloride (not Ag/Pb/Hg₂), and ammonium: all soluble."),
  mcq(S, "A2", "Precipitates", "AgNO₃(aq) + CuCl₂(aq) are mixed. What is the precipitate?", "AgCl",
      [("Cu(NO₃)₂, because copper compounds are colored solids", "Nitrates are soluble."), ("CuAg", "Not a compound."), ("No precipitate", "AgCl forms.")], "Ag⁺ + Cl⁻ → AgCl(s)."),
  mcq(S, "A3", "Precipitates", "Which mixture forms a precipitate?", "AgNO₃(aq) + NaOH(aq)",
      [("KCl(aq) + NaNO₃(aq), because two salt solutions always react", "All products soluble."), ("NaCl(aq) + KNO₃(aq)", "All soluble."), ("HCl(aq) + NaNO₃(aq)", "All soluble.")], "AgOH is an insoluble hydroxide."),
  mcq(S, "A4", "Solubility", "Which is insoluble in water?", "Cu(OH)₂",
      [("Cu(NO₃)₂, because copper is a heavy transition metal", "Nitrates are always soluble."), ("CuSO₄", "Soluble (Cu isn't an exception)."), ("CuCl₂", "Soluble.")], "Hydroxides are insoluble except group 1 and NH₄⁺."),
  mcq(S, "A5", "Microchemistry", "In a well plate, SrCl₂ is mixed with each sodium salt. Which gives NO precipitate?", "NaNO₃",
      [("Na₂CO₃, since sodium carbonate is soluble in water by itself", "SrCO₃ forms and is insoluble."), ("Na₂SO₄", "SrSO₄ is insoluble."), ("Na₃PO₄", "Sr₃(PO₄)₂ is insoluble.")], "Sr(NO₃)₂ and NaCl are both soluble."),
 ]),
 dict(name="MCQ: ionic equations", mode="practice", tips=TIPS, questions=[
  mcq(S, "B1", "Net ionic", "What is the net ionic equation for BaCl₂(aq) + Na₂SO₄(aq)?", "Ba²⁺(aq) + SO₄²⁻(aq) → BaSO₄(s)",
      [("2Na⁺(aq) + 2Cl⁻(aq) → 2NaCl(s), the salt from the swap", "NaCl is soluble; those are spectators."), ("BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl", "Molecular equation."), ("Ba²⁺ + 2Cl⁻ → BaCl₂(s)", "BaCl₂ is soluble.")], "Only Ba²⁺ and SO₄²⁻ change."),
  mcq(S, "B2", "Spectators", "Which pair could be spectator ions in a reaction?", "NH₄⁺ and Cl⁻",
      [("Ag⁺ and Cl⁻, since both are common ions found in solutions", "They form AgCl(s)."), ("Ba²⁺ and SO₄²⁻", "Form BaSO₄(s)."), ("H⁺ and OH⁻", "Form water.")], "NH₄⁺ and Cl⁻ stay dissolved."),
  mcq(S, "B3", "Net ionic", "Fe₂(SO₄)₃(aq) + 3Na₂S(aq) → Fe₂S₃(s) + 3Na₂SO₄(aq). Net ionic equation?", "2Fe³⁺(aq) + 3S²⁻(aq) → Fe₂S₃(s)",
      [("Fe³⁺(aq) + S²⁻(aq) → FeS(s), using one ion of each kind", "Charges and the formula must match Fe₂S₃."), ("6Na⁺ + 3SO₄²⁻ → 3Na₂SO₄", "Spectators."), ("Fe₂S₃(s) → 2Fe³⁺ + 3S²⁻", "Backward.")], "2 Fe³⁺ and 3 S²⁻ make Fe₂S₃."),
  mcq(S, "B4", "Complete ionic", "In the complete ionic equation for Pb(NO₃)₂(aq) + 2KCl(aq), how is the left side written?", "Pb²⁺ + 2NO₃⁻ + 2K⁺ + 2Cl⁻",
      [("Pb²⁺ + NO₃⁻ + K⁺ + Cl⁻, one ion of each type", "Coefficients and subscripts set ion counts."), ("Pb(NO₃)₂ + 2KCl", "Not split."), ("Pb + 2N + 6O + 2K + 2Cl", "Polyatomic ions stay whole.")], "Each (aq) splits into ions with counts."),
  mcq(S, "B5", "Net ionic", "Al(C₂H₃O₂)₃(aq) + 3LiOH(aq) → ? Which net ionic equation is right?", "Al³⁺(aq) + 3OH⁻(aq) → Al(OH)₃(s)",
      [("Li⁺(aq) + C₂H₃O₂⁻(aq) → LiC₂H₃O₂(s), lithium acetate solid", "Acetates and Li⁺ are soluble."), ("Al³⁺ + OH⁻ → AlOH", "Charges don't balance."), ("No reaction", "Al(OH)₃ precipitates.")], "Al(OH)₃ is insoluble."),
 ]),
 dict(name="MCQ: acids, bases and redox", mode="practice", tips=TIPS, questions=[
  mcq(S, "C1", "Acids and bases", "H₂SO₄(aq) + 2KOH(aq) → ? What are the products?", "K₂SO₄(aq) + 2H₂O(l)",
      [("KSO₄(aq) + H₂O(l), one potassium for the sulfate ion", "SO₄²⁻ needs two K⁺."), ("K₂S + H₂O₂", "Not the products."), ("No reaction", "Water forms.")], "Acid + base → salt + water, balanced."),
  mcq(S, "C2", "Redox", "Cu + 2AgNO₃ → Cu(NO₃)₂ + 2Ag. Which is oxidized?", "Cu",
      [("Ag⁺, because it turns into shiny silver metal on the wire", "Ag⁺ gains an electron: reduced."), ("NO₃⁻", "Spectator."), ("Nothing", "Cu loses electrons.")], "Cu: 0 → +2, oxidized."),
  mcq(S, "C3", "Redox", "Cl₂ + 2NaI → 2NaCl + I₂. What happens to iodine?", "I⁻ is oxidized to I₂",
      [("I⁻ is reduced, since it ends up as a free element", "−1 → 0 is a loss of electrons."), ("I is a spectator", "Its charge changes."), ("I gains electrons", "It loses them.")], "−1 → 0: oxidized; Cl is reduced."),
  mcq(S, "C4", "Redox", "CH₄ + 2O₂ → CO₂ + 2H₂O. What happens to carbon?", "Oxidized, from −4 to +4",
      [("Reduced, from +4 to −4, as oxygen is added to it", "It goes −4 → +4: oxidized."), ("No change: it's combustion", "Charges change."), ("Oxidized, from 0 to +4", "C in CH₄ is −4.")], "H is +1, so C is −4 in CH₄; in CO₂ it's +4."),
  mcq(S, "C5", "Acids and bases", "What is the net ionic equation for HCl(aq) + NaOH(aq)?", "H⁺(aq) + OH⁻(aq) → H₂O(l)",
      [("Na⁺(aq) + Cl⁻(aq) → NaCl(s), since salt is formed", "NaCl is soluble: spectators."), ("HCl + NaOH → NaCl + H₂O", "Molecular."), ("H⁺ + Cl⁻ → HCl", "HCl is a strong acid.")], "Strong acid + strong base: H⁺ + OH⁻ → H₂O."),
 ]),
 dict(name="Soluble or not?", mode="practice", tips=[], questions=[
  lab("L1", "Solubility", "Use the solubility rules: soluble (aq) or insoluble (s)?", ["Soluble", "Insoluble"], [
   ("NaCl", 0, "Sodium compounds are soluble."), ("CaCO3", 1, "Carbonates are insoluble except group 1 and NH₄⁺."),
   ("AlPO4", 1, "Phosphates are insoluble except group 1 and NH₄⁺."), ("AgNO3", 0, "Nitrates are soluble."),
   ("Ca(OH)2", 1, "Hydroxides are insoluble except group 1 and NH₄⁺ (your notes' rule)."), ("HNO3", 0, "Nitrates (and strong acids) dissolve."),
   ("Na2SO4", 0, "Sodium compounds and most sulfates are soluble."), ("PbSO4", 1, "Pb²⁺ is a sulfate exception."),
   ("Li2S", 0, "Lithium compounds are soluble."), ("BeSO4", 0, "Be isn't one of the sulfate exceptions."),
   ("Cu3(PO4)2", 1, "Phosphate."), ("KI", 0, "Potassium compounds are soluble."),
  ]),
  lab("L2", "Driving forces", "Which driving force makes each reaction go?", ["A solid forms", "Water forms", "Electrons transfer", "A gas forms"], [
   ("Pb(NO3)2(aq) + 2KI(aq) -> PbI2(s) + 2KNO3(aq)", 0, "Precipitate."), ("HCl(aq) + KOH(aq) -> KCl(aq) + H2O(l)", 1, "Acid-base."),
   ("Zn(s) + CuSO4(aq) -> ZnSO4(aq) + Cu(s)", 2, "Redox."), ("K2CO3(aq) + 2HNO3(aq) -> 2KNO3(aq) + H2O(l) + CO2(g)", 3, "CO₂ bubbles."),
  ]),
 ]),
 dict(name="Typed: find the precipitate", mode="practice", tips=PPT, questions=[
  frq("P1", "Precipitates", "Which product is the precipitate?", "Predict the products and type the precipitate's formula, or none.", [
   ("Ba(NO3)2(aq) + K2SO4(aq)", "BaSO4", ["BaSO4"]),
   ("AgNO3(aq) + NaBr(aq)", "AgBr", ["AgBr"]),
   ("NiCl2(aq) + 2NaOH(aq)", "Ni(OH)2", ["Ni(OH)2"]),
   ("KCl(aq) + NaNO3(aq)", "none: KNO₃ and NaCl are both soluble", none_()),
   ("2AgNO3(aq) + K2CO3(aq)", "Ag2CO3", ["Ag2CO3"]),
   ("Pb(ClO4)2(aq) + 2NaI(aq)", "PbI2", ["PbI2"]),
  ]),
  frq("P2", "Spectators", "Name a spectator", "Type ONE spectator ion's formula without its charge (for example Na).", [
   ("Na2SO4(aq) + CaBr2(aq) -> CaSO4(s) + 2NaBr(aq)", "Na⁺ or Br⁻", ["Na", "Br"]),
   ("Fe2(SO4)3(aq) + 3Na2S(aq) -> Fe2S3(s) + 3Na2SO4(aq)", "Na⁺ or SO₄²⁻", ["Na", "SO4"]),
   ("HNO3(aq) + KOH(aq) -> KNO3(aq) + H2O(l)", "K⁺ or NO₃⁻", ["K", "NO3"]),
  ]),
 ]),
 dict(name="Write all three equations", mode="practice", tips=["Follow your notes' steps: predict, states, balance, complete ionic, cancel spectators.", "Self-mark against the model, or use Grade with Gemini if you've set it up."], questions=[
  frq("W1", "Net ionic", "Molecular, complete ionic, net ionic", "AgNO3(aq) + K3PO4(aq)", [
   ("Balanced molecular equation with states", "3AgNO3(aq) + K3PO4(aq) -> Ag3PO4(s) + 3KNO3(aq)"),
   ("Complete ionic equation", "3Ag⁺(aq) + 3NO₃⁻(aq) + 3K⁺(aq) + PO₄³⁻(aq) → Ag₃PO₄(s) + 3K⁺(aq) + 3NO₃⁻(aq)"),
   ("Net ionic equation", "3Ag⁺(aq) + PO₄³⁻(aq) → Ag₃PO₄(s)"),
   ("Spectator ions", "K⁺ and NO₃⁻"),
  ]),
  frq("W2", "Net ionic", "Molecular, complete ionic, net ionic", "HClO4(aq) + LiOH(aq)", [
   ("Balanced molecular equation with states", "HClO4(aq) + LiOH(aq) -> LiClO4(aq) + H2O(l)"),
   ("Complete ionic equation", "H⁺(aq) + ClO₄⁻(aq) + Li⁺(aq) + OH⁻(aq) → Li⁺(aq) + ClO₄⁻(aq) + H₂O(l)"),
   ("Net ionic equation", "H⁺(aq) + OH⁻(aq) → H₂O(l)"),
   ("Spectator ions", "Li⁺ and ClO₄⁻"),
  ]),
 ]),
 dict(name="Mock test", mode="exam", exam="Mock test", examTips=["Your midterm guide asks for solubility, net ionic steps, acid-base products and what's oxidized or reduced. This mock covers each once.", "Turn the Timer on; finish before you check."], tips=TIPS, questions=[
  mcq(S, "M1", "Solubility", "Which of these is soluble?", "(NH₄)₃PO₄",
      [("Ca₃(PO₄)₂, since calcium compounds are found dissolved in milk", "Phosphates are insoluble except group 1 and NH₄⁺."), ("AlPO₄", "Insoluble."), ("Ag₃PO₄", "Insoluble.")], "Ammonium compounds are soluble."),
  mcq(S, "M2", "Net ionic", "Net ionic equation for 2AgNO₃(aq) + (NH₄)₂S(aq)?", "2Ag⁺(aq) + S²⁻(aq) → Ag₂S(s)",
      [("2NH₄⁺(aq) + 2NO₃⁻(aq) → 2NH₄NO₃(s), a new solid salt", "NH₄NO₃ is soluble."), ("Ag⁺ + S²⁻ → AgS(s)", "Charges: Ag₂S."), ("No reaction", "Ag₂S precipitates.")], "Sulfides precipitate with Ag⁺."),
  mcq(S, "M3", "Spectators", "In Pb(NO₃)₂(aq) + 2NaCl(aq) → PbCl₂(s) + 2NaNO₃(aq), the spectators are…", "Na⁺ and NO₃⁻",
      [("Pb²⁺ and Cl⁻, since they start out as dissolved ions", "They form PbCl₂(s)."), ("Na⁺ and Cl⁻", "Cl⁻ reacts."), ("Pb²⁺ and NO₃⁻", "Pb²⁺ reacts.")], "Ions unchanged on both sides."),
  mcq(S, "M4", "Redox", "2Al + 3CuCl₂ → 2AlCl₃ + 3Cu. Which is reduced?", "Cu²⁺",
      [("Al, because aluminum ends up inside a compound with chlorine", "Al: 0 → +3 is oxidation."), ("Cl⁻", "Spectator."), ("AlCl₃", "A product, not a change.")], "Cu²⁺ → Cu: gains electrons."),
  mcq(S, "M5", "Acids and bases", "Which pair is an Arrhenius acid and an Arrhenius base?", "HNO₃ and KOH",
      [("NaCl and H₂O, since both form when an acid meets a base", "Those are products."), ("NaOH and KOH", "Two bases."), ("HCl and H₂SO₄", "Two acids.")], "Acid gives H⁺; base gives OH⁻."),
  frq("M6", "Precipitates", "Precipitate", PPT[0], [("CuSO4(aq) + 2KOH(aq)", "Cu(OH)2", ["Cu(OH)2"]), ("NH4Cl(aq) + NaNO3(aq)", "none", none_())]),
 ]),
]

MIDTERM_TIPS = ["These match the written part of your midterm checklist: word equations to formulas with states, does it react, ionic equations, redox and moles.", "Self-mark against the model, or use Grade with Gemini if you've set it up."]
PRACTICE.insert(len(PRACTICE) - 1, dict(name="Midterm written practice", mode="practice", tips=MIDTERM_TIPS, questions=[
  frq("X1", "Net ionic", "Does it react? Then all three equations", "Aqueous calcium chloride is mixed with aqueous sodium carbonate.", [
   ("Does a reaction occur? Use the solubility rules.", "Yes: CaCO₃ is insoluble (carbonates precipitate except with group 1 and NH₄⁺), so a solid forms."),
   ("Balanced molecular equation with states", "CaCl2(aq) + Na2CO3(aq) -> CaCO3(s) + 2NaCl(aq)"),
   ("Complete ionic equation", "Ca²⁺(aq) + 2Cl⁻(aq) + 2Na⁺(aq) + CO₃²⁻(aq) → CaCO₃(s) + 2Na⁺(aq) + 2Cl⁻(aq)"),
   ("Net ionic equation", "Ca²⁺(aq) + CO₃²⁻(aq) → CaCO₃(s)"),
   ("Spectator ions", "Na⁺ and Cl⁻"),
  ]),
  frq("X2", "Activity series", "Does it react? (activity series)", "Solid copper is placed in aqueous zinc nitrate. In a second beaker, solid zinc is placed in aqueous copper(II) nitrate.", [
   ("Copper in zinc nitrate: reaction or NR? Why?", "NR: copper is below zinc on the activity series, so it can't replace zinc."),
   ("Zinc in copper(II) nitrate: balanced equation with states", "Zn(s) + Cu(NO3)2(aq) -> Zn(NO3)2(aq) + Cu(s)"),
   ("Net ionic equation for the zinc beaker", "Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)"),
   ("Which is oxidized and which is reduced?", "Zn is oxidized (0 → +2, loses electrons); Cu²⁺ is reduced (+2 → 0, gains electrons)."),
  ]),
  frq("X3", "Net ionic", "Does it react? (no precipitate)", "Aqueous potassium nitrate is mixed with aqueous sodium chloride.", [
   ("Predict the products with states", "KCl(aq) + NaNO3(aq)"),
   ("Does a reaction occur? Why?", "No: KCl and NaNO₃ are both soluble (group 1 and nitrates), so no solid, gas or water forms. Write NR."),
   ("What is left in the beaker?", "K⁺, NO₃⁻, Na⁺ and Cl⁻ ions, all still dissolved: every ion is a spectator."),
  ]),
 ]))

GUIDE = {
 "flows": [
  {"id": "F1", "title": "Writing a net ionic equation (your notes' steps)", "deck": 3, "steps": ["Predict the products (swap partners)", "Write states with the solubility rules", "Balance the molecular equation", "Complete ionic: split every (aq) strong electrolyte into ions", "Cancel ions that appear unchanged on both sides (spectators)", "What's left is the net ionic equation"]},
  {"id": "F2", "title": "Oxidized or reduced?", "deck": 4, "steps": ["Free element: 0", "Ion: its charge; H with nonmetals +1; O usually −2", "Charges in a compound add to 0", "Charge went up → oxidized (lost e⁻)", "Charge went down → reduced (gained e⁻)"]},
 ],
 "tables": [
  {"title": "Solubility rules (apply in order)", "deck": 2, "rows": [["Ion", "Rule", "Exceptions"], ["Li⁺, Na⁺, K⁺ (group 1), NH₄⁺", "Soluble", "None"], ["NO₃⁻", "Soluble", "None"], ["C₂H₃O₂⁻", "Soluble", "None"], ["Cl⁻, Br⁻, I⁻", "Soluble", "Ag⁺, Pb²⁺, Hg₂²⁺"], ["SO₄²⁻", "Soluble", "Ba²⁺, Sr²⁺, Ca²⁺, Pb²⁺, Ag⁺"], ["OH⁻", "Insoluble", "Group 1, NH₄⁺"], ["CO₃²⁻", "Insoluble", "Group 1, NH₄⁺"], ["PO₄³⁻", "Insoluble", "Group 1, NH₄⁺"], ["S²⁻", "Insoluble", "Group 1, NH₄⁺"]]},
  {"title": "The four driving forces", "deck": 1, "rows": [["Force", "Reaction", "Sign"], ["A solid forms", "Precipitation", "Cloudy"], ["Water forms", "Acid-base", "Heat; no visible change"], ["Electrons transfer", "Redox", "Metal coats or dissolves"], ["A gas forms", "Gas-forming", "Bubbles"]]},
 ],
 "cheat": [
  {"title": "Key rules", "kind": "list", "items": ["(aq) strong electrolytes split into ions; (s), (l), (g) stay together", "Polyatomic ions stay whole; coefficients carry into ion counts", "Spectators: unchanged on both sides; cancel them", "Strong acids: HCl, HNO₃, H₂SO₄. Strong bases: NaOH, KOH", "Strong acid + strong base → salt + water; net: H⁺ + OH⁻ → H₂O", "Oxidation = lose e⁻ (charge up); reduction = gain e⁻ (charge down)", "Free elements are 0; H +1 with nonmetals; O usually −2"]},
 ],
}

TREES = ["""
SOLUBLE OR NOT? (first rule that fits)
├─ Group 1 or NH₄⁺? → soluble
├─ Nitrate or acetate? → soluble
├─ Cl⁻, Br⁻, I⁻? → soluble unless Ag⁺, Pb²⁺, Hg₂²⁺
├─ SO₄²⁻? → soluble unless Ba²⁺, Sr²⁺, Ca²⁺, Pb²⁺, Ag⁺
└─ OH⁻, CO₃²⁻, PO₄³⁻, S²⁻? → insoluble (precipitate)
""", """
THREE WAYS TO WRITE IT
├─ Molecular: whole formulas with states
├─ Complete ionic: (aq) strong electrolytes split
└─ Net ionic: spectators cancelled
"""]

WATCH = [
 (2, "Your notes say to apply the solubility rules in order from rule 1, but the numbered table itself wasn't in the files the kit could read. The rules here come from your notes' solubility key (halides, carbonates, sulfates, hydroxides) plus your worksheets' answers (nitrates, group 1 and NH₄⁺, phosphates, sulfides) and the standard rule for acetates. VERIFY the order against your class table."),
 (2, "Ca(OH)₂: by your notes' hydroxide rule (insoluble except group 1 and NH₄⁺) it's insoluble; some tables call it slightly soluble. The kit marks it insoluble."),
 (2, "Your Reaction Type and Prediction test lists \"HgCl.\" Mercury(I) chloride is written Hg₂Cl₂ (the Hg₂²⁺ ion); either way it's insoluble."),
 (4, "Your notes define strong acids as HCl, HNO₃ and H₂SO₄ and strong bases as NaOH and KOH. The Mastering Net Ionic worksheet also treats HClO₄, LiOH and Ba(OH)₂ as strong; the kit uses them only in practice."),
 (4, "The midterm guide's redox section is cut off in the file the kit read (\"identify which element is oxidized and which is reduced\"). The kit follows your notes' examples."),
]

if __name__ == "__main__":
    write(globals())
