# intern batch 02 (1 Dec, 08:17 slot): 8 3D reels. Facts only from topics.FACTS_INTERN. Curriculum: glossary explainers (internship,
# apprentice / NAPS), 6 learning plans, 7 interns to staff, 8 remote interns, 9 stipend and fair pay, 10 interns count for POSH, 11 mistakes.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CN, CA = topics.CTA_INTERNSHIP, topics.CTA_APPRENTICE

# explainer: What is an internship?
duo('ixd003', 'student_interns', 'A', 'classroom', 'ഇന്റേൺ എന്നാൽ\nചായ എടുക്കുന്ന\nആളാണോ?', [
 ('V', 'V', 'നിമ്മീ, ഓഫീസിൽ ഇന്റേൺ വേണം എന്ന് ബോസ് പറഞ്ഞു. ഇന്റേൺഷിപ്പ് എന്നാൽ ശരിക്കും എന്താ?'),
 ('A', 'A', 'ആദർശേ, പഠിക്കാനുള്ള ഒരു ചെറിയ കാലം. സാധാരണ വിദ്യാർത്ഥികൾക്ക്. ലെറ്റർ, ഒരു മെന്റർ, അവസാനം സർട്ടിഫിക്കറ്റ്.'),
 ('V', 'V', 'മെന്റർ എന്നാൽ?'),
 ('A', 'A', 'പഠിപ്പിക്കാനും സംശയം തീർക്കാനും ഉത്തരവാദിത്തമുള്ള ഒരാൾ. ചായയും ഫോട്ടോകോപ്പിയും മാത്രമല്ല പഠനം.'),
 ('V', 'wide', 'അവർ പഠിക്കണം, നമുക്കും ഉപകാരം.'),
 ('A', 'wide', 'രണ്ടും വേണം.')],
 'പഠനമാണ്\nഇന്റേൺഷിപ്പ്', CN, theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പ് എന്നാൽ പഠിക്കാനുള്ള ഒരു ചെറിയ കാലം, സാധാരണ വിദ്യാർത്ഥികൾക്ക്: ലെറ്റർ, പഠിപ്പിക്കാൻ ഒരു മെന്റർ, അവസാനം സർട്ടിഫിക്കറ്റ്. ചായയും ഫോട്ടോകോപ്പിയും മാത്രമല്ല. നിങ്ങളുടെ ഇന്റേൺ എന്ത് പഠിക്കുന്നു?',
 cap_en='An internship is a short learning placement, usually for students: a letter, a mentor who teaches, and a certificate at the end. Not just tea and photocopies. What does your intern learn?',
 cap_mg='Internship ennaal padikkaanulla oru cheriya kaalam, saadhaarana vidyaarthikalkku: letter, padippikkaan oru mentor, avasaanam certificate. Chaayayum photocopy-um maathramalla. Ningalude intern enthu padikkunnu?')

# explainer: What is an apprentice / NAPS?
duo('ixd004', 'apprentice_trade', 'B', 'gym', 'ഇന്റേണും\nഅപ്രന്റിസും\nഒന്നാണോ?', [
 ('A', 'wide', 'ജസ്റ്റിനേ, വർക്ക്ഷോപ്പിൽ ഒരു അപ്രന്റിസിനെ എടുക്കാൻ പറഞ്ഞു. ഇന്റേൺ തന്നെയല്ലേ?'),
 ('V', 'V', 'റിയേ, അല്ല. അപ്രന്റിസ് എന്നാൽ അപ്രന്റിസസ് ആക്ട് പ്രകാരം ഒരു തൊഴിൽ പഠിക്കുന്ന ട്രെയിനി. കരാർ പോർട്ടലിൽ.'),
 ('A', 'A', 'നാപ്സ് എന്ന് കേട്ടു. അതെന്താ?'),
 ('V', 'V', 'സ്റ്റൈപെൻഡിന്റെ ഒരു ഭാഗം സർക്കാർ പങ്കിടുന്ന പദ്ധതി: ഇരുപത്തഞ്ച് ശതമാനം, മാസം 1,500 രൂപ വരെ, നിബന്ധനകളോടെ.'),
 ('A', 'wide', 'പണം നേരെ അപ്രന്റിസിന്റെ അക്കൗണ്ടിലേക്ക്, അല്ലേ?'),
 ('V', 'wide', 'അതെ, നേരിട്ട്.')],
 'അപ്രന്റിസ്:\nനിയമമുള്ള പഠനം', CA, theme='faq',
 cap_ml='അപ്രന്റിസ് എന്നാൽ അപ്രന്റിസസ് ആക്ട് പ്രകാരം തൊഴിൽ പഠിക്കുന്ന ട്രെയിനി; കരാർ അപ്രന്റിസ്ഷിപ്പ് പോർട്ടലിൽ. നാപ്സ് (നാഷണൽ അപ്രന്റിസ്ഷിപ്പ് പ്രൊമോഷൻ സ്കീം) പ്രകാരം സർക്കാർ സ്റ്റൈപെൻഡിന്റെ 25%, മാസം 1,500 രൂപ വരെ, നേരിട്ട് അപ്രന്റിസിന് നൽകും, നിബന്ധനകളോടെ. നിങ്ങൾ അപ്രന്റിസിനെ എടുത്തിട്ടുണ്ടോ?',
 cap_en='An apprentice is a trainee learning a trade under the Apprentices Act, with the contract on the apprenticeship portal. Under NAPS (National Apprenticeship Promotion Scheme) the government shares 25% of the stipend, up to Rs 1,500 a month, paid directly to the apprentice, subject to conditions. Have you taken an apprentice?',
 cap_mg='Apprentice ennaal Apprentices Act prakaaram thozhil padikkunna trainee; karaar apprenticeship portal-il. NAPS (National Apprenticeship Promotion Scheme) prakaaram sarkkaar stipend-inte 25%, maasam 1,500 roopa vare, nerittu apprentice-inu nalkum, nibandhanakalode. Ningal apprentice-ine eduthittundo?')

# 6 learning plans
duo('ixd005', 'student_interns', 'A', 'library', 'രണ്ട് മാസം.\nഇന്റേൺ പഠിച്ചത്\nവൈഫൈ പാസ്‌വേഡ്', [
 ('V', 'V', 'ഗ്രീഷ്മേ, ഇന്റേൺഷിപ്പ് തീരാറായി. അവൻ എന്ത് പഠിച്ചു എന്ന് ചോദിച്ചാൽ എനിക്ക് അറിയില്ല.'),
 ('A', 'A', 'അനൂപേ, തുടക്കത്തിൽ ഒരു ലേണിംഗ് പ്ലാൻ വേണം: ഓരോ ആഴ്ചയും എന്ത് പഠിക്കും, എന്ത് ചെയ്യും.'),
 ('V', 'V', 'ഇനി എന്ത് ചെയ്യാം?'),
 ('A', 'A', 'ആഴ്ചയിൽ പതിനഞ്ച് മിനിറ്റ് മെന്ററുമായി ഒരു ചെക്ക്-ഇൻ. ചെയ്ത പണി എഴുതി വെക്ക്, സർട്ടിഫിക്കറ്റിന് അത് വേണം.'),
 ('V', 'wide', 'പ്ലാൻ ഉണ്ടെങ്കിൽ പഠനം കാണാം.'),
 ('A', 'wide', 'അതാണ് കാര്യം.')],
 'പ്ലാൻ ഉണ്ടെങ്കിൽ\nപഠനം കാണാം', CN, theme='faq',
 cap_ml='ഇന്റേണിന് തുടക്കത്തിൽ ഒരു ലേണിംഗ് പ്ലാൻ കൊടുക്കൂ: ഓരോ ആഴ്ചയും എന്ത് പഠിക്കും, എന്ത് ചെയ്യും. ആഴ്ചയിൽ ഒരു ചെറിയ മെന്റർ ചെക്ക്-ഇൻ. ചെയ്ത പണി എഴുതി വെക്കൂ. നിങ്ങളുടെ ഇന്റേണിന് പ്ലാൻ ഉണ്ടോ?',
 cap_en='Give every intern a learning plan at the start: what they will learn and do each week, plus a short weekly check-in with the mentor. Keep a note of their work. Does your intern have a plan?',
 cap_mg='Intern-inu thudakkathil oru learning plan kodukku: oro aazhchayum enthu padikkum, enthu cheyyum. Aazhchayil oru cheriya mentor check-in. Cheytha pani ezhuthi vekku. Ningalude intern-inu plan undo?')

# 7 converting interns to staff (link hire)
duo('ixd006', 'student_interns', 'B', 'office', 'ഇന്റേൺ നന്നായി.\nനാളെ മുതൽ\nസ്റ്റാഫ്?', [
 ('A', 'wide', 'രാഹുലേ, ഇന്റേൺ ഗംഭീരം. നാളെ മുതൽ സ്റ്റാഫ് എന്ന് പറഞ്ഞാൽ മതിയോ?'),
 ('V', 'V', 'നേഹ, ഇന്റേൺഷിപ്പ് ഔദ്യോഗികമായി അവസാനിപ്പിക്ക്, സർട്ടിഫിക്കറ്റ് കൊടുക്ക്.'),
 ('A', 'A', 'പിന്നെ?'),
 ('V', 'V', 'പുതിയ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ: റോൾ, ശമ്പളം, സമയം, പ്രൊബേഷൻ, നോട്ടീസ്. ഇന്റേൺഷിപ്പ് ലെറ്റർ ജോലിക്ക് മതിയാകില്ല.'),
 ('A', 'wide', 'ഇന്റേൺ ആയി വന്നു, സ്റ്റാഫ് ആയി തുടരുന്നു.'),
 ('V', 'wide', 'രണ്ടും എഴുതി.')],
 'ഇന്റേൺ മുതൽ\nസ്റ്റാഫ് വരെ', CN, theme='faq',
 cap_ml='നല്ല ഇന്റേണിനെ സ്റ്റാഫ് ആക്കുമ്പോൾ: ഇന്റേൺഷിപ്പ് അവസാനിപ്പിച്ച് സർട്ടിഫിക്കറ്റ് കൊടുക്കൂ, പിന്നെ പുതിയ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ: റോൾ, ശമ്പളം, സമയം, പ്രൊബേഷൻ, നോട്ടീസ്. നിങ്ങളുടെ ആരെങ്കിലും ഇന്റേൺ ആയി തുടങ്ങിയവരാണോ?',
 cap_en='Turning a good intern into staff: close the internship with a certificate, then give a fresh appointment letter with role, pay, hours, probation and notice. Did anyone on your team start as an intern?',
 cap_mg='Nalla intern-ine staff aakkumpol: internship avasaanippichu certificate kodukku, pinne puthiya appointment letter: role, shambalam, samayam, probation, notice. Ningalude aarenkilum intern aayi thudangiyavaraano?')

# 8 remote interns
duo('ixd007', 'student_interns', 'A', 'home', 'ഓൺലൈൻ ഇന്റേൺ.\nമൂന്ന് ആഴ്ചയായി\nഒരു വിവരവുമില്ല', [
 ('V', 'V', 'സ്നേഹേ, വീട്ടിലിരുന്ന് ചെയ്യുന്ന ഇന്റേണിൽ നിന്ന് മൂന്നാഴ്ചയായി ഒരു അപ്ഡേറ്റും ഇല്ല.'),
 ('A', 'A', 'അരുണേ, റിമോട്ട് ആണെങ്കിൽ ലെറ്ററിൽ കൂടുതൽ വ്യക്തത വേണം: ജോലി സമയം, മീറ്റിംഗ് സമയം, എവിടെ റിപ്പോർട്ട്.'),
 ('V', 'V', 'ഫയലുകളും ഞാൻ ഷെയർ ചെയ്തിരുന്നു.'),
 ('A', 'A', 'കമ്പനിയുടെ അക്കൗണ്ട് വഴി മാത്രം കൊടുക്ക്. രഹസ്യ വിവരം സൂക്ഷിക്കണം എന്നും ലെറ്ററിൽ വേണം.'),
 ('V', 'wide', 'ദിവസവും ഒരു വരി അപ്ഡേറ്റ് ചോദിക്കാം.'),
 ('A', 'wide', 'ദൂരം കൂടുമ്പോൾ വ്യക്തത കൂടണം.')],
 'ദൂരം കൂടുമ്പോൾ\nവ്യക്തത കൂടണം', CN, theme='faq',
 cap_ml='റിമോട്ട് ഇന്റേണിന്റെ ലെറ്ററിൽ കൂടുതൽ വ്യക്തത വേണം: ജോലി സമയം, മീറ്റിംഗ് സമയം, എവിടെ റിപ്പോർട്ട് ചെയ്യണം, രഹസ്യ വിവരങ്ങൾ. ഫയലുകൾ കമ്പനി അക്കൗണ്ട് വഴി മാത്രം. നിങ്ങളുടെ ഇന്റേൺ ഓൺലൈനാണോ?',
 cap_en="A remote intern's letter needs more detail: hours, meeting times, where to report, and confidentiality. Share files only through company accounts. Is your intern remote?",
 cap_mg='Remote intern-inte letter-il kooduthal vyakthatha venam: joli samayam, meeting samayam, evide report cheyyanam, rahasya vivarangal. Files company account vazhi maathram. Ningalude intern online aano?')

# 9 stipend and fair pay
duo('ixd008', 'free_labour_trap', 'B', 'rooftop', 'ആറ് മാസം\nഫുൾടൈം.\nസ്റ്റൈപെൻഡ് ഇല്ല', [
 ('A', 'wide', 'ശ്യാമേ, ഇന്റേൺ ആറ് മാസമായി ദിവസവും മുഴുവൻ സമയം. പഠിക്കുകയല്ലേ, അതുകൊണ്ട് ഒന്നും കൊടുക്കുന്നില്ല.'),
 ('V', 'V', 'ആര്യേ, അവൾ ചെയ്യുന്നത് ഒരു സ്റ്റാഫിന്റെ ജോലിയാണോ?'),
 ('A', 'A', 'സത്യം പറഞ്ഞാൽ, അതെ.'),
 ('V', 'V', 'അങ്ങനെ ദീർഘകാലം സ്ഥിരം ജോലി ചെയ്താൽ അത് തൊഴിലായി കാണാം. ന്യായമായ സ്റ്റൈപെൻഡ് കൊടുക്ക്, ലെറ്ററിൽ എഴുത്.'),
 ('A', 'wide', 'പണി എടുത്താൽ കൂലിയും വേണം.'),
 ('V', 'wide', 'അതാണ് ന്യായം.')],
 'പണി എടുത്താൽ\nന്യായമായ കൂലി', CN, theme='faq',
 cap_ml='ഇന്റേൺ എന്ന് പേരിട്ട് ദീർഘകാലം ഫുൾടൈം സ്ഥിരം ജോലി ചെയ്യിച്ചാൽ അത് തൊഴിലായി കാണാം. ന്യായമായ സ്റ്റൈപെൻഡ് കൊടുത്ത് ലെറ്ററിൽ എഴുതൂ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങൾ സ്റ്റൈപെൻഡ് കൊടുക്കാറുണ്ടോ?',
 cap_en='Long, full-time, regular work by an "intern" can be treated as employment. Pay a fair stipend and write it in the letter. General information, not legal advice. Do you pay your interns?',
 cap_mg='Intern ennu perittu deerghakaalam full time sthiram joli cheyyichaal athu thozhilaayi kaanaam. Nyaayamaaya stipend koduthu letter-il ezhuthu. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningal stipend kodukkaarundo?')

# 10 interns count for POSH (link team)
duo('ixd009', 'student_interns', 'A', 'metro', 'എട്ട് സ്റ്റാഫ്,\nരണ്ട് ഇന്റേൺ.\nപോഷ് വേണ്ടല്ലോ?', [
 ('V', 'V', 'അഞ്ജലീ, നമുക്ക് എട്ട് സ്റ്റാഫ് മാത്രം. ഇന്റേണുകളെ എണ്ണണ്ടല്ലോ, അല്ലേ?'),
 ('A', 'A', 'കിരണേ, എണ്ണണം. പോഷ് നിയമത്തിൽ ഇന്റേണുകളും പാർട്ട് ടൈമും എണ്ണത്തിൽ വരും.'),
 ('V', 'V', 'പോഷ് എന്നാൽ?'),
 ('A', 'A', 'ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം. പത്തോ കൂടുതലോ ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം.'),
 ('V', 'wide', 'അപ്പോൾ നമ്മൾ പത്ത്.'),
 ('A', 'wide', 'ഇന്റേണും ടീമാണ്.')],
 'ഇന്റേണും\nടീമാണ്', CN, theme='faq',
 cap_ml='പോഷ് (ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം) പ്രകാരം ഇന്റേണുകളും പാർട്ട് ടൈം സ്റ്റാഫും എണ്ണത്തിൽ വരും. ആകെ പത്തോ കൂടുതലോ ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം. നിങ്ങളുടെ എണ്ണം എത്ര?',
 cap_en='Under POSH (the law against sexual harassment at work), interns and part-time staff are counted. At 10 or more, an Internal Committee is mandatory. What is your count?',
 cap_mg='POSH (joli sthalathe laingika peedanam thadayaanulla niyamam) prakaaram intern-ukalum part time staff-um ennathil varum. Aake patho kooduthalo aayaal Internal Committee nirbandham. Ningalude ennam ethra?')

# 11 mistakes
duo('ixd010', 'free_labour_trap', 'B', 'beach', 'പത്ത് ഇന്റേൺ.\nഒരു മെന്ററും\nഇല്ല', [
 ('A', 'wide', 'നിഖിലേ, ഈ മാസം പത്ത് ഇന്റേണുകളെ എടുത്തു. ആരും ഒന്നും പഠിക്കുന്നില്ല എന്ന് പരാതി.'),
 ('V', 'V', 'ദിവ്യേ, ആര് പഠിപ്പിക്കും? ലെറ്റർ കൊടുത്തോ? അവർ ചെയ്യുന്നതിന്റെ അവകാശം ആർക്ക് എന്ന് എഴുതിയോ?'),
 ('A', 'A', 'ഒന്നും ഇല്ല.'),
 ('V', 'V', 'മെന്റർ കൈകാര്യം ചെയ്യാവുന്നത്ര പേരെ മാത്രം എടുക്ക്. ലെറ്റർ, പ്ലാൻ, രഹസ്യം, അവസാനം സർട്ടിഫിക്കറ്റ്.'),
 ('A', 'wide', 'കുറച്ച് പേർ, നന്നായി.'),
 ('V', 'wide', 'എണ്ണമല്ല, പഠനമാണ് കാര്യം.')],
 'എണ്ണമല്ല,\nപഠനമാണ് കാര്യം', CN, theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പിലെ സാധാരണ തെറ്റുകൾ: മെന്റർ ഇല്ലാതെ കൂട്ടമായി എടുക്കുക, ലെറ്റർ ഇല്ല, ജോലിയുടെ അവകാശം എഴുതിയില്ല, സർട്ടിഫിക്കറ്റ് ഇല്ല. മെന്റർക്ക് നോക്കാവുന്നത്ര പേരെ മാത്രം എടുക്കൂ. ഇതിൽ ഏത് തെറ്റ് കണ്ടിട്ടുണ്ട്?',
 cap_en="Common internship mistakes: taking a crowd with no mentor, no letter, nothing on who owns the work, no certificate. Take only as many as a mentor can guide. Which mistake have you seen?",
 cap_mg='Internship-ile saadhaarana thettukal: mentor illaathe koottamaayi edukkuka, letter illa, joliyude avakaasham ezhuthiyilla, certificate illa. Mentor-kku nokkaavunnathra pere maathram edukku. Ithil ethu thettu kandittundu?')
