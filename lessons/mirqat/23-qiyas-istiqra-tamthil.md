# 23. قِيَاس (syllogism), اِسْتِقْرَاء (induction) and تَمْثِيل (analogy)

**Objective:** Name the three kinds of proof, define the syllogism and its parts, divide it into conjunctive and exceptive, and explain induction, analogy and the reductio syllogism.

## Key terms
| Arabic | Transliteration | Meaning |
|---|---|---|
| حُجَّة | ḥujjah | proof: the known assents by which unknown assents are learned |
| قِيَاس | qiyās | syllogism: a statement composed of propositions from which another statement follows once they are granted |
| مُقَدِّمَة | muqaddimah | premise: a proposition that is a part of a syllogism |
| نَتِيجَة | natījah | conclusion |
| أَصْغَر / أَكْبَر | aṣghar / akbar | minor term / major term: subject / predicate of the conclusion |
| صُغْرَى / كُبْرَى | ṣughrā / kubrā | minor premise / major premise |
| حَدّ أَوْسَط | ḥadd awsaṭ | middle term: the term repeated in the two premises |
| قَرِينَة / ضَرْب | qarīnah / ḍarb | pairing / mood: the joining of the minor premise to the major |
| قِيَاس اِقْتِرَانِيّ | qiyās iqtirānī | conjunctive syllogism: neither the conclusion nor its contradictory is stated in it |
| قِيَاس اِسْتِثْنَائِيّ | qiyās istithnāʾī | exceptive syllogism: the conclusion or its contradictory is stated in it |
| اِسْتِقْرَاء | istiqrāʾ | induction: judging a whole by following most of its particulars |
| تَمْثِيل | tamthīl | analogy: establishing a ruling in one particular because it exists in another, through a shared meaning |
| أَصْل / فَرْع | aṣl / farʿ | base case / derived case |
| عِلَّة | ʿillah | cause (of the ruling) |
| قِيَاس الْخُلْف | qiyās al-khulf | reductio syllogism: proves a claim by the falsity of its contradictory |

## Explanation
[Taysir 19](../taysir/19-kinds-of-hujjah.md) and [Taysir 21](../taysir/21-istiqra-and-tamthil.md) gave the three kinds of proof and their basic examples. Al-Mirqāt adds the reasons and the finer points.

### Why three, and why syllogism first

With the conversions finished, the discussion turns to the proof, which is the highest aim of the discipline, since it is the mainstay for obtaining assent.^[Mir p.72, ḥāshiyah 2.] It is of three kinds, because proof moves either from the universal to the particular or from the particular to the universal: syllogism, induction and analogy.^[Mir p.72, matn and ḥāshiyah 3.] The syllogism is the mainstay and the one that gives certainty, so induction and analogy are treated as its attachments.^[Mir p.72, ḥāshiyah 3.]

### The definition

A syllogism is "composed of propositions from which another statement follows once those propositions are granted". "Propositions" means two or more, so one proposition entailing its converse is not a syllogism.^[Mir p.73, ḥāshiyah 2.] "Follows" means essential entailment, which excludes the syllogism of equals (A equals B, B equals C, so A equals C), where the conclusion comes through an outside rule that the equal of an equal is equal.^[Mir p.73, ḥāshiyah 3.] "Once granted" means the premises need not be true in themselves.^[Mir p.73, ḥāshiyah 4.] Their example is "man is a stone; every stone is lifeless", which yields "man is lifeless".^[Mir p.73, ḥāshiyah 4.]

#### Two kinds

If the conclusion or its contradictory is stated in it, it is exceptive, as in "if Zayd is human he is an animal, but he is human", so "he is an animal". If neither is stated, it is conjunctive, as in "Zayd is human and every human is an animal", so "Zayd is an animal".^[Mir p.73.] The conjunctive syllogism is either categorical or conditional, and a conditional one is not composed of two categorical propositions.^[Mir p.73, ḥāshiyah 6; Notes p.103.] The categorical one has three terms: the subject and predicate of the aim, and the term repeated between the premises.^[Mir p.73, ḥāshiyah 5.]

#### Parts

The subject of the conclusion is called the minor term because it usually has fewer members; its predicate is the major term because it usually has more. The premise holding the minor term is the minor premise, and the one holding the major term is the major premise. The repeated part is the middle term.^[Mir p.74, matn.] Dropping the middle term from the two premises leaves the conclusion.^[Notes p.101.]

### Induction

Induction is judging a whole by following most of its particulars.^[Mir p.83, matn.] It does not give certainty, only a dominant conjecture, because not all members of the universal may be in the same state, as the crocodile moves its upper jaw.^[Mir p.83-84, matn; the sentence crosses the page break.] Complete induction covers all the particulars and gives certainty; it is the divided syllogism.^[Mir p.83, ḥāshiyah 4.]

### Analogy

Analogy establishes a ruling in one particular because it exists in another, through a shared meaning. The two main ways to show that the shared meaning is the cause are concomitant variation (دَوَرَان) and testing and division (سَبْر وَتَقْسِيم). Both are weak.^[Mir p.84, matn and ḥāshiyah 4.]

### Reductio

The reductio syllogism reduces to two syllogisms: a conjunctive one of two connected conditionals, and an exceptive one in which the consequent is denied.^[Mir p.85, matn; Mir p.86, matn.]

## Diagram
```mermaid
flowchart TD
H["ḥujjah — حُجَّة"] --> Q["qiyās — قِيَاس"]
H --> I["istiqrāʾ — اِسْتِقْرَاء"]
H --> T["tamthīl — تَمْثِيل"]
Q --> QI["iqtirānī — اِقْتِرَانِيّ"]
Q --> QS["istithnāʾī — اِسْتِثْنَائِيّ"]
QI --> QH["ḥamlī — حَمْلِيّ"]
QI --> QSh["sharṭī — شَرْطِيّ"]
I --> IT["tāmm — تَامّ"]
I --> IN["nāqiṣ — نَاقِص"]
```

## Matn

<!-- p072b -->
فصل: وإذ قد فرغنا عن مباحث القضايا والعكوس التي كانت من مبادئ الحجة، فحريّ بنا أن نتكلم في مباحث الحجة، فنقول: الحجة على ثلاثة أقسام: أحدها: القياس، وثانيها: الاستقراء، وثالثها: التمثيل، فلنبين هذه الثلاثة في ثلاثة فصول.

#### فصل في القياس:

وهو قول مؤلّف <!-- p073 --> من قضايا يلزم عنها قول آخر بعد تسليم تلك القضايا. فإن كان النتيجة أو نقيضها مذكورا فيه يسمّى استثنائيا، كقولنا: "إن كان زيد إنسانا كان حيوانا لكنه إنسان" ينتج "فهو حيوان". "وإن كان زيد حمارا كان ناهقا لكنه ليس بناهق" ينتج أنه "ليس بحمار". وإن لم تكن النتيجة ونقيضها مذكورا يسمّى اقترانيا كقولك: "زيد إنسان وكل إنسان حيوان" ينتج "زيد حيوان".

#### فصل في القياس الاقتراني:

وهو قسمان: حملي وشرطي. وموضوع النتيجة في القياس <!-- p074 --> يسمّى أصغر؛ لكونه أقل أفرادا في الأغلب، ومحموله يسمّى أكبر؛ لكونه أكثر أفرادا غالبا. والقضية التي جعلت جزء قياس يسمّى مقدّمة، والمقدّمة التي فيها الأصغر تسمّى صغرى، والتي فيها الأكبر كبرى، والجزء الذي تكرر بينهما يسمّى حدّا أوسط.

<!-- p083b -->
#### فصل:

الاستقراء هو الحكم على كل بتتبّع أكثر الجزئيات كقولنا: "كل حيوان يحرّك فكّه الأسفل عند المضغ"؛ لإنا استقرينا – أي تتبّعنا – الإنسان والفرس والبعير والحمير والطيور والسباع فوجدنا كلها كذلك، فحكمنا بعد تتبّع هذه الجزئيات المستقرية أن كل حيوان يحرّك فكّه الأسفل عند المضغ، والاستقراء لا يفيد اليقين، <!-- p084 --> وإنما يحصل الظن الغالب؛ لجواز أن لا يكون جميع أفراد هذا الكلي بهذه الحالة كما يقال: "إن التمساح ليس على هذه الصفة، بل يحرّك فكّه الأعلى."

#### فصل:

التمثيل وهو إثبات حكم في جزئي لوجوده في جزئي آخر لمعنىً جامعٍ مشترك بينهما، كقولنا: "العالم مؤلّف فهو حادث كالبيت". ولهم في إثبات أن الأمر المشترك فيه علة للحكم المذكور طرق عديدة مذكورة في الأصول. والعمدة فيها طريقان: أحدهما: الدوران عند المتأخرين، والقدماء كانوا يسمّونها بالطرد والعكس: وهو أن يدور الحكم مع المعنى المشترك وجودا وعدما، أي إذا وجد المعنى وجد الحكم، وإذا انتفى المعنى انتفى الحكم؛ فالدوران دليل على كون المدار (أعني المعنى) علة للدائر (أي الحكم). والطريق الثاني: السبر والتقسيم. وهو أنهم يعدّون أوصاف الأصل، <!-- p085 --> ثم يثبتون أن ما وراء المعنى المشترك غير صالح لاقتضاء الحكم؛ وذلك لوجود تلك الأوصاف في محل آخر مع تخلف الحكم عنه، مثلا في المثال المذكور يقولون: إن علة حدوث البيت إما الإمكان، أو الوجود، أو الجوهرية، أو الجسمية، أو التأليف، ولا شيء من المذكورات غير التأليف بصالح؛ لكونه علة للحدوث وإلا لكان كل ممكن، وكل جوهر، وكل موجود، وكل جسم حادثا مع أن الواجب تعالى، والجواهر المجردة، والأجسام الأثيرية ليست كذلك.

#### فصل:

ومن الأقيسة المركبة قياس يسمّى قياس الخُلف، ومرجعه إلى قياسين: أحدهما: اقتراني شرطي مركّب من المتصلتين، وثانيهما: استثنائي إحدى مقدمتيه لزومية <!-- p086 --> أعني: نتيجة القياس الأول، والمقدمة الأخرى مما استثني فيه نقيض التالي. وتقريره أن يقال: المدّعى ثابت؛ لأنه لو لم يثبت المدّعى يثبت نقيضه، وكلما يثبت نقيضه ثبت المحال" ينتج "لو لم يثبت المدّعى ثبت المحال". وهذا أول القياسين. ثم نجعل النتيجة المذكورة صغرى ونقول: "لو لم يثبت المدّعى ثبت المحال" ونضمّ إليه كبرى استثنائيا، ونقول: "لكن المحال ليس بثابت، فبالضرورة ثبت المدّعى و إلا لزم ارتفاع النقيضين".

وإن اشتهيت فهم هذا المعنى في مثال جزئي تقول: "كل إنسان حيوان" صادق؛ لأنه لو لم يصدق لصدق "بعض الإنسان ليس بحيوان" وكلما صدق "بعض الإنسان ليس بحيوان" لزم المحال، يُنتج "كلما لم يصدق المدّعى لزم المحال، لكن المحال ليس بثابت، فعدم ثبوت المدّعى ليس بثابت، فالمدّعى ثابت".

## Worked examples
- "The universe changes; everything that changes is created; so the universe is created": the universe is the minor term, "created" the major term, and "changing" the middle term; the first premise is the minor premise and the second the major.^[Notes p.100.]
- "If Zayd is an ass he brays; but he does not bray; so he is not an ass": the contradictory of the conclusion is stated, so it is exceptive.^[Mir p.73, matn.]
- "Every animal moves its lower jaw when chewing", reached after following humans, horses, camels, donkeys, birds and beasts of prey: incomplete induction, so a conjecture only.^[Mir p.83, matn.]
- "Wine (خَمْر) intoxicates; cocaine intoxicates; the ruling is forbidden (حَرَام)": wine is the base case, cocaine the derived case, intoxication the cause.^[Notes p.104.]
- "Every human is an animal" is true, for if it were not, "some human is not an animal" would be true, and from that the impossible follows; the impossible does not hold; so the claim holds: a reductio.^[Mir p.86, matn.]

## Common confusions
- A syllogism is called exceptive because its conclusion or its contradictory is stated in it, together with a word of exception.^[Mir p.73, matn; Mir p.82, matn; Notes p.103.]
- A syllogism may have false premises and still be a syllogism, since the definition says "once granted".^[Mir p.73, ḥāshiyah 4.]
- Complete induction is certain; incomplete induction gives only a dominant conjecture.^[Mir p.83, ḥāshiyah 4.]
- Concomitant variation is weak because the last part of the complete cause, and the equal condition, also vary with the effect without being the cause.^[Mir p.84, ḥāshiyah 4.]

## From the ḥāshiyah
- Why the premises need only be granted: false premises still count if, once granted, they would yield a conclusion.^[Mir p.73, ḥāshiyah 4.]
- Why the name خُلْف: with fatḥah, "khalf" means "behind"; with ḍammah, "khulf" means the false and impossible. The syllogism is so named because the claim comes from "behind" the false, that is, from the falsity of its contradictory.^[Mir p.85, ḥāshiyah 3.]
- How reductio differs from direct proof: it aims first at refuting the contradictory, not at the claim; it includes what contradicts the claim; and it does not require its premises to be granted in themselves.^[Mir p.85, ḥāshiyah 4.]

## Check yourself
:::question
Name the minor term, major term and middle term in: "the universe changes; everything that changes is created; so the universe is created."

Minor term: the universe. Major term: created. Middle term: changing.
:::

:::question
Why does incomplete induction give only a conjecture?

It follows only most of the particulars, and some unexamined individual may differ, as the crocodile moves its upper jaw.
:::

## Sources
- Notes p.100-104 (ch. 31: the terms of the syllogism, the two kinds, induction, analogy, reductio).
- Mir p.72-74 (matn and ḥāshiyah on the three kinds of proof, the definition of the syllogism, the conjunctive and exceptive kinds, the parts) and p.83-86 (induction, analogy, reductio).
- Builds on: Taysir 19, 21.
