# 25. Moods of the third and fourth figures; conditional syllogisms

**Objective:** Derive the productive moods of the third and fourth figures from their conditions, notice where the printed fourth-figure rule and table overcount, and state the rules of conjunctive and exceptive conditional syllogisms.

## Key terms
| Arabic | Transliteration | Meaning |
|---|---|---|
| شَكْل ثَالِث | shakl thālith | third figure: the middle term is the subject in both premises |
| شَكْل رَابِع | shakl rābiʿ | fourth figure: the middle term is the subject of the minor and the predicate of the major |
| ضَرْب مُنْتِج | ḍarb muntij | productive mood: a pairing that gives a conclusion |
| عَكْس التَّرْتِيب | ʿaks al-tartīb | reversing the order of the two premises (used to reduce the fourth figure to the first) |
| اِقْتِرَانِي شَرْطِي | iqtirānī sharṭī | conditional conjunctive syllogism: not composed of two categorical premises |
| مُتَّصِلَة / مُنْفَصِلَة | muttaṣilah / munfaṣilah | connected / separated conditional proposition |
| عَيْن الْمُقَدَّم / نَقِيض التَّالِي | ʿayn al-muqaddam / naqīḍ al-tālī | the antecedent itself / the contradictory of the consequent |
| مَانِعَة الْجَمْع / مَانِعَة الْخُلُوّ | māniʿat al-jamʿ / māniʿat al-khuluww | disjunction forbidding both together / forbidding both lacking |
| أَدْوَن | adwan | weaker (premise): negative is weaker in quality, particular in quantity |

## Explanation
[Taysir 20](../taysir/20-kinds-of-qiyas-figures.md) named the four figures. Lesson 24 derived the first two sets of moods; here we derive the last two, using the same method: list the sixteen pairings, apply the stated conditions, and check each survivor.

**Third figure.** Conditions (Notes p108): the minor is affirmative and one of the two premises is universal. The affirmative-minor rule removes eight pairings, the universality rule two more, so six remain: AA, AE, IA, IE, AI, AO (minor, major). Their conclusions are always particular. All six are proved by reductio (Mir p.79, ḥāshiyah 3).

**Fourth figure.** The note printed between the two tables on Mir p.80 (small print, below the rule, so not the matn, which says these conditions are left to the longer works) states a condition in two alternatives: both premises affirmative with a universal minor, or the premises differ in quality with one universal. Applied literally, this admits eight pairings: AA, AI (first alternative) and AE, AO, IE, EA, EI, OA (second). The Notes (p109-111) also give eight moods, with a list of conditions that is garbled in the extracted text. But only five produce a conclusion, as the note's proof methods show:
- **Reverse the order of the premises** (so the first figure applies), then convert the conclusion. This needs an affirmative major in the fourth figure and a universal minor, and it works for AA, AI and EA. It fails for EI, because the first-figure result is a particular negative, which does not convert.
- **Convert both premises.** This needs a negative major and an affirmative minor, and it works for AE and IE.
- AO, EI and OA are admitted by the printed rule but fail. In each case the first model makes the premises true and "some C is not A" false; the second makes them true and "some C is A" false; so nothing follows. AO (major "some A is not B", minor "all B is C"): A = {a, b}, B = {b}, C = {b}; then A = {a}, B = {b}, C = {b}. EI (major "some A is B", minor "no B is C"): A = {a, c}, B = {a}, C = {c}; then A = {a}, B = {a}, C = {c}. OA (major "all A is B", minor "some B is not C"): A = {a}, B = {a, b}, C = {a}; then A = {a}, B = {a, b}, C = {b}.

So the fourth figure has five productive moods, not eight. This is the discrepancy flagged in the scan table (the cells in the fourth-figure table for AO, EI and OA); this lesson does not copy those cells.

**Conditional syllogisms.** The matn says (Mir p.81) the conclusion follows the weaker premise (negative is weaker in quality, particular in quantity). Al-Bushra notes that Ibn Sīnā corrected this as not absolute (Mir p.81, ḥāshiyah 1). A conjunctive conditional syllogism (iqtirānī sharṭī) has the same figures and conditions as the categorical one, built with muttaṣilah or munfaṣilah premises.

**Exceptive (istithnāʾī).** It has two premises, a conditional and a categorical, with the word of exception between them (Notes pp 111-113; Mir pp 82-83).
- **Connected:** affirming the antecedent gives the consequent; denying the consequent gives the denial of the antecedent. The other two forms give nothing.
- **Separated, real (ḥaqīqiyyah):** all four forms give a conclusion.
- **Excluding joint truth:** affirming one part denies the other, but denying one part gives nothing.
- **Excluding joint falsity:** denying one part affirms the other, but affirming one part gives nothing.

## Diagram
Third figure (minor first, then major):

| Mood | Minor | Major | Conclusion | Example |
|---|---|---|---|---|
| 1 | A | A | I | every human is rational; every human is an animal, so some rational thing is an animal |
| 2 | A | E | O | every human is an animal; no human is a stone, so some animal is not a stone |
| 3 | I | A | I | some human is an animal; every human is rational, so some animal is rational |
| 4 | I | E | O | some human is an animal; no human is a stone, so some animal is not a stone |
| 5 | A | I | I | every human is an animal; some human is a writer, so some animal is a writer |
| 6 | A | O | O | every human is an animal; some human is not a writer, so some animal is not a writer |

Fourth figure (derived; the three printed extra moods are omitted):

| Minor | Major | Conclusion | How it is proved |
|---|---|---|---|
| A | A | I | reverse the order, then convert the conclusion |
| A | I | I | reverse the order, then convert the conclusion |
| E | A | E | reverse the order, then convert the conclusion |
| A | E | O | convert both premises |
| I | E | O | convert both premises |

## Worked examples
- "Every human is an animal; some writer is human; so some animal is a writer" (Mir p.75): fourth figure, minor A and major I.
- "Every human is an animal; no animal is a stone; so no stone is a human": fourth figure, minor E and major A. Reverse the order: "every human is an animal; no animal is a stone" gives "no human is a stone" (first figure), whose conversion is the conclusion.
- "If the sun has risen the day exists; but the day does not exist; so the sun has not risen": denying the consequent.
- "This number is even or odd; but it is even; so it is not odd": real separation, affirming one part.
- "This thing is a tree or a stone; but it is a tree; so it is not a stone": excludes joint truth, and affirming one part works only in that direction.

## Common confusions
- Third-figure conclusions are always particular, even from two universal premises (AA gives I).
- In the fourth figure "differ in quality with one universal" is necessary but not sufficient. Check each survivor.
- In a connected conditional, the antecedent entails the consequent, not the reverse, because the consequent may be more general. So affirming the consequent gives nothing.
- A disjunction excluding joint falsity (māniʿat al-khuluww) works the opposite way to one excluding joint truth.

## From the ḥāshiyah
- Why the third figure needs an affirmative minor and one universal premise: each missing condition removes pairings, and all six remaining moods are proved by reductio (Mir p.79, ḥāshiyah 3).
- Why the fourth figure's conditions are "of little use": the matn says they are many and of little benefit, so they are left to the longer treatises (Mir p.80, matn).
- Why affirming the antecedent works but affirming the consequent does not: the antecedent entails the consequent, and the consequent may be more general (Mir p.82, ḥāshiyah 3).

## Check yourself
:::question
How many productive moods does the third figure have, and what is the quantity of its conclusion?

Six moods; the conclusion is always particular.
:::

:::question
Why is the pairing "every A is B (major), some B is not C (minor)" not productive in the fourth figure, even though the printed rule admits it?

Counter-model: A = {a}, B = {a, b}, C = {a}. Both premises are true, but "some C is not A" is false.
:::

## Sources
Notes pp 108-113 (ch. 34.1-36.1); Mir scan pp 79-83 (third and fourth figure tables, conditional syllogisms, exceptive syllogism). The fourth-figure moods here are derived from the stated rules (Notes pp 105-110) and the matn's proof methods; the scan table cells in Mir p.80 for AO, EI and OA do not hold in standard logic and are not used. Builds on: Taysir 20.
