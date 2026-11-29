# 23. قِيَاس, اِسْتِقْرَاء and تَمْثِيل

**Objective:** Define the three kinds of ḥujjah, explain the parts and kinds of qiyās, and show how induction, analogy and reductio syllogism work and how far they can be trusted.

## Key terms
| Arabic | Transliteration | Meaning |
|---|---|---|
| حُجَّة | ḥujjah | argument: the known assents that lead to an unknown assent |
| قِيَاس | qiyās | syllogism: a composed statement of two or more propositions which, once accepted, necessitates another statement |
| مُقَدِّمَة | muqaddimah | premise: a proposition that is a part of a qiyās |
| نَتِيجَة | natījah | conclusion |
| أَصْغَر / أَكْبَر | aṣghar / akbar | minor term / major term: subject / predicate of the conclusion |
| صُغْرَى / كُبْرَى | ṣughrā / kubrā | minor premise / major premise |
| حَدّ أَوْسَط | ḥadd awsaṭ | middle term: the term repeated in the two premises |
| قَرِينَة / ضَرْب | qarīnah / ḍarb | pairing / mood: the joining of the minor and major premises |
| قِيَاس اِقْتِرَانِي | qiyās iqtirānī | categorical (coupled) syllogism: neither the conclusion nor its contradictory is stated in it |
| قِيَاس اِسْتِثْنَائِي | qiyās istithnāʾī | exceptive syllogism: the conclusion or its contradictory is stated in it, with a word of exception |
| اِسْتِقْرَاء | istiqrāʾ | induction: judging a whole by following most of its particulars |
| تَمْثِيل | tamthīl | analogy: proving a ruling in one particular from its presence in another through a common cause |
| أَصْل / فَرْع | aṣl / farʿ | base case / derived case |
| عِلَّة | ʿillah | cause (of the ruling) |
| قِيَاس الْخُلْف | qiyās al-khulf | reductio syllogism: proves a claim by the falsity of its contradictory |

## Explanation
[Taysir 19](../taysir/19-kinds-of-hujjah.md) and [Taysir 21](../taysir/21-istiqra-and-tamthil.md) gave the three kinds of ḥujjah and their basic examples. Mirqat adds the reasons and the finer points.

**Why three, and why qiyās first.** Syllogism is the aim of this discipline, since it is the main means of obtaining assent (تَصْدِيق). Induction and analogy are treated as its attachments (Mir p.72, ḥāshiyah 2-3).

**The definition.** قِيَاس is "a composed statement from propositions from which another statement follows once they are granted". Each phrase excludes something. "Propositions" means two or more, so one proposition entailing its converse is not a qiyās. "Follows" means essential entailment, which excludes the "syllogism of equals" (A equals B, B equals C, so A equals C needs the outside rule that the equal of an equal is equal). "After granting" means the premises need not be true: "man is a stone; every stone is lifeless" yields "man is lifeless" (Mir p.73, ḥāshiyah 2-4).

**Parts.** The Notes (p100-101) give the terms: aṣghar is the subject of the conclusion, akbar its predicate, and the ḥadd awsaṭ is dropped to obtain the conclusion. Mirqat says aṣghar is so called because it usually has fewer individuals, akbar because it usually has more (Mir p.74).

**Two kinds.** If the conclusion or its contradictory is stated in it, it is istithnāʾī ("if Zayd is human he is an animal, but he is human, so he is an animal"). Otherwise it is iqtirānī, which is ḥamlī (all categorical) or sharṭī (not composed of two categorical propositions; Notes p103). A conjunctive syllogism has three terms: the subject and predicate of the aim, and the repeated term.

**Induction.** Complete induction covers all particulars and gives certainty (it is the "divided syllogism": every body is mineral, animal or plant, each occupies space, so every body occupies space). Incomplete induction follows most particulars and gives only dominant conjecture, because one case may differ (the crocodile moves its upper jaw; Mir p.83-84).

**Analogy.** The aṣl and farʿ share a meaning that is the ʿillah ("the world is composed so it is originated, like the house"). Two ways to prove that the shared meaning is the cause are concomitant variation (دَوَرَان) and testing and division (سَبْر وَتَقْسِيم). Both are weak (Mir p.84, ḥāshiyah 4).

**Reductio.** It reduces to two syllogisms, the first a conjunctive of two connected conditionals, the second an exceptive one. Claim "every human is an animal": if it were not true, "some human is not an animal" would be true; that entails an absurdity; the absurdity is not so the claim holds (Mir pp.85-86).

## Diagram
```mermaid
flowchart TD
H["ḥujjah — حُجَّة"] --> Q["qiyās — قِيَاس"]
H --> I["istiqrāʾ — اِسْتِقْرَاء"]
H --> T["tamthīl — تَمْثِيل"]
Q --> QI["iqtirānī — اِقْتِرَانِي"]
Q --> QS["istithnāʾī — اِسْتِثْنَائِي"]
QI --> QH["ḥamlī — حَمْلِي"]
QI --> QSh["sharṭī — شَرْطِي"]
QS --> QT["ittiṣālī — اِتِّصَالِي"]
QS --> QF["infiṣālī — اِنْفِصَالِي"]
I --> IT["tāmm — تَامّ"]
I --> IN["nāqiṣ — نَاقِص"]
```

## Worked examples
- "The universe changes; everything that changes is created; so the universe is created" (Notes p100): "universe" is the aṣghar, "created" the akbar, "changing" the ḥadd awsaṭ; the first premise is the ṣughrā, the second the kubrā.
- "If the sun has risen the day exists; but the sun has risen; so the day exists": istithnāʾī, since the conclusion is stated in the first premise.
- "Every animal moves its lower jaw when chewing", after following humans, horses, camels, donkeys, birds and beasts of prey: incomplete induction, so conjecture only.
- "Khamr intoxicates; cocaine intoxicates; the ruling is ḥarām" (Notes p104): khamr is the aṣl, cocaine the farʿ, intoxication the ʿillah.

## Common confusions
- Istithnāʾī is decided by whether the conclusion or its contradictory is stated, not by the presence of a word of exception alone.
- A syllogism may have false premises and still be a qiyās in form, since the definition says "after granting".
- Complete induction is certain, incomplete induction only probable. Mirqat applies the name "divided syllogism" to the complete kind.
- Concomitant variation shows that two things go together, not necessarily that one causes the other, because the last part of a full cause also varies with the effect.

## From the ḥāshiyah
- Why the premises need only be granted: false premises still count if, once granted, they would yield a conclusion; truth of matter is a different question, left to the five arts (Mir p.73, ḥāshiyah 4).
- Why the name khulf: with a fatḥa "khalf" means "behind"; with a ḍammah "khulf" means "the false, the impossible". The syllogism is so named because the claim comes from "behind" the false, i.e. from refuting its contradictory (Mir p.85, ḥāshiyah 3).
- How reductio differs from direct proof: it aims first at refuting the contradictory, not at the claim; it includes a premise that contradicts the claim; and it does not require its premises to be granted in themselves (Mir p.85, ḥāshiyah 3).

## Check yourself
:::question
Name the aṣghar, akbar and ḥadd awsaṭ in: "Zayd is human; every human is an animal; so Zayd is an animal."

Aṣghar: Zayd. Akbar: animal. Ḥadd awsaṭ: human.
:::

:::question
Why does incomplete induction give only conjecture?

Because it follows only most of the particulars, and some unexamined individual may differ (the crocodile moves its upper jaw).
:::

## Sources
Notes pp 100-105 (ch. 31); Mir scan pp 72-73 (qiyās, its definition, iqtirānī and istithnāʾī) and 83-85 (istiqrāʾ, tamthīl, qiyās al-khulf). Builds on: Taysir 19, 21.
