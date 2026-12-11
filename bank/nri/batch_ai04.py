# nri: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd114', 'gulf_returnee', 'A', 'beach', 'രണ്ട് വർഷം ഗൾഫിൽ നിന്നിട്ട്\nതിരിച്ചു വന്നതാണോ?', [('A', 'wide', 'നിഖിലേ, രണ്ട് വർഷം ദുബായിൽ കഷ്ടപ്പെട്ട് തിരിച്ചെത്തി, ഇനി ഇവിടെ ഒരു സൂപ്പർമാർക്കറ്റ് തുടങ്ങണം.'), ('V', 'V', 'ദിവ്യേ, എങ്കിൽ NORKA NDPREM സ്കീം വഴി ബാങ്ക് ലോണിന് ഒന്ന് ശ്രമിച്ചു നോക്കിക്കൂടെ?'), ('A', 'A', 'പത്ത് ലക്ഷം മുതൽ മുപ്പത് ലക്ഷം വരെ ലോൺ കിട്ടാൻ ഈ സ്കീം സഹായിക്കും.'), ('V', 'wide', 'ബാങ്ക് വഴിയുള്ള സ്കീം ആയതുകൊണ്ട് കൃത്യമായ ബിസിനസ് പ്ലാൻ കൂടെ കരുതണം.')],
 'മടങ്ങിവന്ന പ്രവാസികൾക്കായി\nഈ സ്കീം', topics.CTAS['nri'][1], theme='crm',
 cap_ml='രണ്ട് വർഷം എങ്കിലും പ്രവാസിയായിരുന്നവർ നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ NORKA സ്കീം പ്രയോജനപ്പെടുത്താം. ബാങ്കുകൾ വഴിയാണ് ഇതിന്റെ ലോൺ നടപടികൾ നടക്കുന്നത്. കൂടുതൽ വിവരങ്ങൾക്ക് NORKA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keralites returning after 2 years abroad can use the NORKA NDPREM scheme for business loans. Banks handle the sanctioning process. Comment NORKA for more info.',
 cap_mg='Randu varsham enkilum pravasi ayirunnavarkku nattil business thudangan NORKA scheme upayogikkam. Bankukal vazhiyaanu loan kittuka. Kooduthal ariyan NORKA ennu comment cheyyoo.')

duo('pvd115', 'nri_investing', 'B', 'library', 'ഗൾഫിലെ സുഹൃത്ത്\nനിങ്ങളുടെ ബിസിനസിൽ പൈസ ഇട്ടോ?', [('A', 'wide', 'അനൂപേ, നാട്ടിലെ എന്റെ കമ്പനിയിലേക്ക് ഖത്തറിലുള്ള ഫ്രണ്ട് ഇൻവെസ്റ്റ് ചെയ്തു, ഷെയറും കൊടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഷെയർ കൊടുത്ത് മുപ്പത് ദിവസത്തിനുള്ളിൽ FC-GPR ഫോം ഫയൽ ചെയ്തോ?'), ('A', 'A', 'അതെന്താ സാധനം? പൈസ ബാങ്കിൽ വന്നല്ലോ, അത് പോരേ?'), ('V', 'wide', 'പോരാ, വിദേശ നിക്ഷേപം വന്നാൽ RBI നിയമപ്രകാരം FEMA ഫയലിംഗുകൾ കൃത്യമായി ചെയ്യണം.')],
 'വിദേശ നിക്ഷേപം വന്നാൽ\nഫയലിംഗ് മറക്കരുത്', topics.CTAS['nri'][0], theme='faq',
 cap_ml='വിദേശത്തുള്ളവർ നാട്ടിലെ കമ്പനിയിൽ നിക്ഷേപിക്കുമ്പോൾ FEMA നിയമങ്ങൾ പാലിക്കണം. FC-GPR പോലുള്ള ഫോമുകൾ നിശ്ചിത സമയത്തിനുള്ളിൽ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. കൂടുതൽ അറിയാൻ PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When non-residents invest in your company, you must follow FEMA regulations. Forms like FC-GPR must be filed within 30 days of issuing shares. Comment PRAVASI for help.',
 cap_mg='Videshathullavar nattile companyil invest cheyyumbol FEMA rules palikkanam. FC-GPR poleyulla formukal samayathinu file cheyyanam. Kooduthal ariyan PRAVASI ennu comment cheyyoo.')

duo('pvd116', 'family_business_nri', 'B', 'home', 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക് വേണ്ടി\nനാട്ടിൽ ബിസിനസ് തുടങ്ങാമോ?', [('A', 'wide', 'അരുണേ, ഇക്ക ഇപ്പോഴും ദുബായിലാണ്, പുള്ളിയുടെ പേരിൽ ഇവിടെ PMEGP ലോൺ എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, പറ്റില്ല, ലോൺ എടുക്കുന്ന ആൾക്ക് പതിനെട്ട് വയസ്സ് തികയണം, നാട്ടിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'അപ്പോൾ പുള്ളി വന്നാലോ? എട്ടാം ക്ലാസ് പാസായ സർട്ടിഫിക്കറ്റും കയ്യിലുണ്ട്.'), ('V', 'wide', 'പുതിയ യൂണിറ്റ് തുടങ്ങാൻ പത്ത് ലക്ഷത്തിന് മുകളിൽ ലോൺ വേണമെങ്കിൽ എട്ടാം ക്ലാസ് നിർബന്ധമാണ്.')],
 'നാട്ടിൽ നിൽക്കുന്നവർക്ക്\nമാത്രമേ ഈ ലോൺ', topics.CTAS['nri'][0], theme='crm',
 cap_ml='PMEGP ലോൺ എടുക്കാൻ അപേക്ഷകൻ നാട്ടിൽ ഉണ്ടായിരിക്കണം. വിദ്യാഭ്യാസ യോഗ്യതയും പ്രായവും ഇതിൽ പ്രധാനമാണ്. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ അനുസരിച്ച് ബാങ്കാണ് ലോൺ തീരുമാനിക്കുന്നത്. ഈ വീഡിയോ പ്രവാസിയായ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='The applicant must be present in India to apply for a PMEGP loan. Education and age criteria apply based on the project cost. Send this video to a friend in the Gulf.',
 cap_mg='PMEGP loan edukkan apekshakan nattil undayirikkanam. Vidyabhyasa yogyathayum prayavum ellam bank nokkum. Ee video pravasiyaya aa suhruthinu ayachu kodukkoo.')

duo('pvd117', 'mudra_repeat', 'B', 'metro', 'മുദ്ര ലോൺ അടച്ചുതീർത്തു\nഇനി 20 ലക്ഷം കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, ഞാൻ അഞ്ച് ലക്ഷത്തിന്റെ മുദ്ര ലോൺ അടച്ചുതീർത്തു, ഇനി പത്ത് ലക്ഷത്തിന് മുകളിൽ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, തരുൺ ലോൺ കൃത്യമായി അടച്ചുതീർത്തവർക്ക് തരുൺ പ്ലസ് വഴി ഇരുപത് ലക്ഷം വരെ കിട്ടാം.'), ('A', 'A', 'സബ്സിഡി ഉണ്ടാവുമോ? അതോ വെറും ലോൺ മാത്രമാണോ?'), ('V', 'wide', 'ഇത് ബാങ്ക് നൽകുന്ന ലോൺ ആണ്, സബ്സിഡി ഉണ്ടാവില്ല, ബാങ്കിന്റെ നിബന്ധനകൾ പാലിക്കണം.')],
 'പഴയ ലോൺ അടച്ചാൽ\nഅടുത്ത ഘട്ടം', topics.CTAS['nri'][0], theme='faq',
 cap_ml='മുദ്ര തരുൺ ലോൺ കൃത്യമായി അടച്ചുതീർത്തവർക്ക് തരുൺ പ്ലസ് വഴി കൂടുതൽ തുക ലോൺ ലഭിക്കാൻ സാധ്യതയുണ്ട്. ബാങ്കിന്റെ ക്രെഡിറ്റ് പോളിസി അനുസരിച്ചായിരിക്കും തീരുമാനം. സംശയങ്ങൾക്ക് PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Those who have successfully repaid a Mudra Tarun loan may be eligible for Tarun Plus up to 20 lakhs. Final approval depends on the bank's policy. Comment PRAVASI for info.",
 cap_mg='Mudra Tarun loan krithyamayi adachu theerthavarkku Tarun Plus vazhi kooduthal thuka kittan sadhyathaundu. Bank niyamangal anusarichayirikkum ithu. PRAVASI ennu comment cheyyoo.')

duo('pvd118', 'nri_investing', 'A', 'rooftop', 'ഷെയറുകൾ കൈമാറിയോ?\n60 ദിവസം കഴിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, നാട്ടിലെ കമ്പനിയിലെ എന്റെ ഷെയറുകൾ സിംഗപ്പൂരിലുള്ള ഒരാൾക്ക് വിറ്റു.'), ('V', 'V', 'ആര്യേ, എങ്കിൽ അറുപത് ദിവസത്തിനുള്ളിൽ FC-TRS ഫോം ഫയൽ ചെയ്തിരിക്കണം.'), ('A', 'A', 'ഇതൊക്കെ ചെയ്യാൻ വൈകിയാൽ RBI പിഴ അടയ്ക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'അതെ, വിദേശ നിക്ഷേപം വരുമ്പോഴും ഷെയർ മാറ്റുമ്പോഴും കൃത്യസമയത്ത് റിപ്പോർട്ട് ചെയ്യണം.')],
 'ഷെയർ കൈമാറ്റത്തിന്\nറിപ്പോർട്ടിംഗ് നിർബന്ധം', topics.CTAS['nri'][0], theme='new',
 cap_ml='കമ്പനി ഷെയറുകൾ പ്രവാസികൾക്കോ വിദേശികൾക്കോ കൈമാറുമ്പോൾ FC-TRS ഫയൽ ചെയ്യേണ്ടത് നിർബന്ധമാണ്. ഇത് വൈകിയാൽ സാങ്കേതിക പ്രശ്നങ്ങളും പിഴയും ഉണ്ടായേക്കാം. കൂടുതൽ അറിയാൻ PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Filing FC-TRS is mandatory when transferring shares to or from a non-resident. Delays can lead to penalties under FEMA. Comment PRAVASI for guidance.',
 cap_mg='Company share pravasikalkko videshikalkko kaimarumpol FC-TRS file cheyyanam. Ithu vaikiyal RBI rules anusarichu prashnamakum. Ariyan PRAVASI ennu comment cheyyoo.')

duo('pvt119', 'returnee_loan', 'B', 'classroom', 'PMEGP ലോൺ എടുക്കാൻ\nശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ', [('A', 'wide', 'ആദർശേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ PMEGP ലോൺ നോക്കുന്നുണ്ട്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, പുതിയ യൂണിറ്റുകൾക്ക് മാത്രമേ ലോൺ കിട്ടൂ, നിലവിലുള്ള ബിസിനസിന് പറ്റില്ല.'), ('A', 'A', 'രണ്ട്, കുടുംബത്തിൽ ഒരാൾക്ക് മാത്രമേ ഈ ആനുകൂല്യം ലഭിക്കുകയുള്ളൂ.'), ('V', 'wide', 'മൂന്ന്, പത്ത് ലക്ഷത്തിന് മുകളിലുള്ള മാനുഫാക്ചറിംഗ് യൂണിറ്റിന് എട്ടാം ക്ലാസ് പാസായിരിക്കണം.')],
 'പുതിയ ബിസിനസിന്\nഈ സ്കീം നോക്കാം', topics.CTAS['nri'][0], theme='tip',
 cap_ml='PMEGP ലോൺ എടുക്കുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട നിബന്ധനകൾ ഇവയാണ്. പുതിയ സംരംഭങ്ങൾ തുടങ്ങുന്നവർക്ക് ഇത് വലിയ സഹായമാകും. സംശയങ്ങൾക്ക് PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these PMEGP rules in mind before applying for a loan. It is meant for new units and has specific education criteria. Comment PRAVASI for the full checklist.',
 cap_mg='PMEGP loan edukkan ee 3 karyangal sradhikkanam. Puthiya business thudangunnavarkku ithu upakarapedum. Samshyangalkku PRAVASI ennu comment cheyyoo.')
