# intern batch 03 (3 Dec): 6 3D reels. Facts only from topics.FACTS_INTERN. Curriculum: glossary explainers (mentor; NAPS: who gets
# the government share), then second reels from new situations: 4 confidentiality, 1 duration in the letter, 4 IP ownership, 11 mistakes.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CI, CA = topics.CTA_INTERNSHIP, topics.CTA_APPRENTICE

# explainer: What is a mentor?
duo('ixd011', 'college_letter', 'A', 'hospital', 'ഫോമിൽ ഒരു കോളം:\n"മെന്റർ".\nഅതാരാ?', [
 ('V', 'V', 'നസ്രിനേ, ലാബിലെ ഇന്റേണിന്റെ കോളേജ് ഫോമിൽ "മെന്റർ" എന്ന് ഒരു കോളം. അതെന്താ?'),
 ('A', 'A', 'ഫെബിനേ, ഇന്റേണിനെ പഠിപ്പിക്കാനും സംശയം തീർക്കാനും ചുമതലയുള്ള ആൾ. ആ പേര് ഇന്റേൺഷിപ്പ് ലെറ്ററിലും വേണം.'),
 ('V', 'V', 'എല്ലാവരും കൂടി നോക്കിയാൽ പോരേ?'),
 ('A', 'A', 'എല്ലാവരുടെയും ചുമതല ആരുടെയും ചുമതലയല്ല. ഒരാളുടെ പേര്, ഇടയ്ക്കിടെ ഇരുന്നുള്ള ഒരു സംസാരം.'),
 ('V', 'wide', 'എങ്കിൽ ഞാൻ തന്നെ മെന്റർ.'),
 ('A', 'wide', 'ഫെബിനേ, പേരിനല്ല, പഠിപ്പിക്കാൻ.')],
 'പേരിനല്ല,\nപഠിപ്പിക്കാൻ', CI, names=('നസ്രിൻ', 'ഫെബിൻ'), theme='faq',
 cap_ml='മെന്റർ എന്നാൽ ഇന്റേണിനെ പഠിപ്പിക്കാനും സംശയങ്ങൾ തീർക്കാനും ചുമതലയുള്ള ഒരാൾ. ആ പേര് ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ എഴുതൂ; "എല്ലാവരും നോക്കും" എന്നാൽ ആരും നോക്കില്ല. നിങ്ങളുടെ ഇന്റേണിന് ഒരു മെന്റർ ഉണ്ടോ?',
 cap_en='A mentor is the one person responsible for teaching an intern and answering doubts. Put that name in the internship letter; "everyone will help" means nobody does. Does your intern have a mentor?',
 cap_mg='Mentor ennaal intern-ine padippikkaanum samshayangal theerkkaanum chumathalayulla oraal. Aa peru internship letter-il ezhuthu; "ellaavarum nokkum" ennaal aarum nokkilla. Ningalude intern-inu oru mentor undo?')

# explainer: NAPS, and who gets the government share
duo('ixd012', 'apprentice_trade', 'B', 'metro', '"സർക്കാർ പൈസ\nഎന്റെ അക്കൗണ്ടിൽ\nവരുമല്ലോ"', [
 ('V', 'V', 'സൽമേ, നാപ്സിൽ അപ്രന്റിസിനെ എടുത്താൽ സ്റ്റൈപെൻഡിന്റെ ഒരു ഭാഗം സർക്കാർ എനിക്ക് തിരിച്ചു തരുമല്ലോ.'),
 ('A', 'A', 'ഇർഫാനേ, നാപ്സ് എന്നാൽ അപ്രന്റിസിന്റെ സ്റ്റൈപെൻഡിൽ ഒരു ഭാഗം സർക്കാർ പങ്കിടുന്ന പദ്ധതി. പക്ഷേ ആ പങ്ക് നേരിട്ട് അപ്രന്റിസിനാണ്.'),
 ('V', 'V', 'എത്ര? ഞാൻ എന്ത് കൊടുക്കണം?'),
 ('A', 'A', 'സ്റ്റൈപെൻഡിന്റെ 25%, മാസം 1,500 രൂപ വരെ, നിബന്ധനകൾക്ക് വിധേയം. നിശ്ചയിച്ച സ്റ്റൈപെൻഡ് എങ്കിലും നിങ്ങൾ കൊടുക്കണം.'),
 ('V', 'wide', 'സഹായം അവന്, ഉത്തരവാദിത്തം എനിക്ക്.'),
 ('A', 'wide', 'ഇർഫാനേ, കൃത്യം.')],
 'സഹായം അപ്രന്റിസിന്,\nചുമതല നിങ്ങൾക്ക്', CA, names=('സൽമ', 'ഇർഫാൻ'), theme='faq',
 cap_ml='നാപ്സ് (നാഷണൽ അപ്രന്റിസ്ഷിപ്പ് പ്രൊമോഷൻ സ്കീം) പ്രകാരം സർക്കാർ സ്റ്റൈപെൻഡിന്റെ 25%, മാസം 1,500 രൂപ വരെ, പങ്കിടും; അത് നേരിട്ട് അപ്രന്റിസിന്റെ അക്കൗണ്ടിലേക്കാണ്, നിബന്ധനകൾക്ക് വിധേയം. നിശ്ചയിച്ച സ്റ്റൈപെൻഡ് എങ്കിലും തൊഴിലുടമ കൊടുക്കണം. നിങ്ങൾ അപ്രന്റിസിനെ എടുത്തിട്ടുണ്ടോ?',
 cap_en="Under NAPS (National Apprenticeship Promotion Scheme) the government shares 25% of the stipend, up to Rs 1,500 a month, paid directly to the apprentice, subject to scheme conditions. The employer still pays at least the prescribed stipend. Have you taken an apprentice?",
 cap_mg='NAPS (National Apprenticeship Promotion Scheme) prakaaram sarkkaar stipend-inte 25%, maasam 1,500 roopa vare, pankidum; athu nerittu apprentice-inte account-ilekkaanu, nibandhanakalkku vidheyam. Nishchayicha stipend enkilum thozhiludama kodukkanam. Ningal apprentice-ine eduthittundo?')

# 4 confidentiality: client data on social media
duo('ixd013', 'intern_ip', 'A', 'office', 'ഇന്റേൺ\nക്ലയന്റ് ഡാറ്റ\nസ്റ്റോറിയിൽ ഇട്ടു', [
 ('V', 'V', 'ഡെയ്സീ, ക്ലയന്റിന്റെ ഡാഷ്ബോർഡ് സ്ക്രീൻഷോട്ട് "എന്റെ ആദ്യ പ്രോജക്റ്റ്" എന്ന് ഇന്റേൺ ഇൻസ്റ്റയിൽ ഇട്ടു.'),
 ('A', 'A', 'നിതിനേ, ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ രഹസ്യം സൂക്ഷിക്കാനുള്ള ക്ലോസ് ഉണ്ടായിരുന്നോ?'),
 ('V', 'V', 'ഇല്ല. കുട്ടിയല്ലേ, അറിയാമായിരിക്കും എന്ന് കരുതി.'),
 ('A', 'A', 'ആദ്യ ദിവസം എഴുതി കൊടുക്കണം: ക്ലയന്റ് വിവരം രഹസ്യം; പോർട്ട്ഫോളിയോയിൽ എന്ത് കാണിക്കാം, എന്ത് പാടില്ല.'),
 ('V', 'wide', 'ഞാൻ പറഞ്ഞിട്ടില്ലല്ലോ, പിന്നെ അവനെ എങ്ങനെ കുറ്റം പറയും.'),
 ('A', 'wide', 'നിതിനേ, പറയാത്തത് ആരും അറിയില്ല.')],
 'പറയാത്തത്\nആരും അറിയില്ല', CI, names=('ഡെയ്സി', 'നിതിൻ'), theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ രഹസ്യം സൂക്ഷിക്കാനുള്ള ക്ലോസ് (കോൺഫിഡൻഷ്യാലിറ്റി) ചേർക്കൂ. ക്ലയന്റ് വിവരങ്ങൾ രഹസ്യം; പോർട്ട്ഫോളിയോയിൽ എന്ത് കാണിക്കാം എന്ന് ആദ്യ ദിവസം എഴുതി പറയൂ. നിങ്ങളുടെ ലെറ്ററിൽ ഈ ക്ലോസ് ഉണ്ടോ?',
 cap_en="Add a confidentiality clause to the internship letter. Client information stays private; on day one, write down what the intern may and may not show in a portfolio. Does your letter have this clause?",
 cap_mg='Internship letter-il rahasyam sookshikkaanulla clause (confidentiality) cherkku. Client vivarangal rahasyam; portfolio-il enthu kaanikkaam ennu aadya divasam ezhuthi parayu. Ningalude letter-il ee clause undo?')

# 1 internship letter: dates and hours
duo('ixd014', 'student_interns', 'B', 'library', 'മൂന്ന് മാസം\nഎന്ന് പറഞ്ഞു.\nഏഴാം മാസവും ഇന്റേൺ', [
 ('V', 'V', 'അഞ്ജനേ, ഇന്റേണിനോട് "കുറച്ച് മാസം" എന്നേ പറഞ്ഞുള്ളൂ. ഇപ്പോൾ ഏഴാം മാസം. എന്ന് തീരും എന്ന് അവൻ ചോദിക്കുന്നു.'),
 ('A', 'A', 'റിഷാദേ, ലെറ്ററിൽ തുടങ്ങുന്ന തീയതി, തീരുന്ന തീയതി, ദിവസം എത്ര മണിക്കൂർ എന്നിവ വേണമായിരുന്നു.'),
 ('V', 'V', 'നീട്ടിയാൽ എന്താ കുഴപ്പം?'),
 ('A', 'A', 'നീണ്ട കാലം ഫുൾടൈം സ്ഥിരം പണി ചെയ്താൽ അത് ജോലിയായി കാണാം. തുടരണമെങ്കിൽ സ്റ്റാഫ് ആക്കി ശരിയായ ശമ്പളം കൊടുക്ക്.'),
 ('V', 'wide', 'തീയതി ഇല്ലാത്ത ഇന്റേൺഷിപ്പ്, തീരാത്ത സീരിയൽ പോലെ.'),
 ('A', 'wide', 'റിഷാദേ, തീയതി എഴുതൂ, വാക്ക് പാലിക്കൂ.')],
 'തീയതി എഴുതൂ,\nവാക്ക് പാലിക്കൂ', CI, names=('അഞ്ജന', 'റിഷാദ്'), theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ തുടങ്ങുന്നതും തീരുന്നതുമായ തീയതിയും ദിവസേനയുള്ള മണിക്കൂറും എഴുതൂ. നീണ്ട കാലം ഫുൾടൈം സ്ഥിരം പണി ചെയ്യുന്ന "ഇന്റേൺ" ജോലിക്കാരനായി കാണാം; തുടരണമെങ്കിൽ സ്റ്റാഫ് ആക്കൂ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ഇന്റേൺഷിപ്പ് എത്ര നാൾ?',
 cap_en='Write the start date, end date and daily hours in the internship letter. An "intern" doing long full-time regular work can be treated as an employee; if they stay, make them staff. General information, not legal advice. How long are your internships?',
 cap_mg='Internship letter-il thudangunnathum theerunnathumaaya theeyathiyum divasenayulla manikkoorum ezhuthu. Neenda kaalam fulltime sthiram pani cheyyunna "intern" jolikkaaranaayi kaanaam; thudaranamenkil staff aakku. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude internship ethra naal?')

# 4 IP: who owns the intern's code
duo('ixd015', 'intern_ip', 'A', 'classroom', '"സ്റ്റൈപെൻഡ്\nകൊടുത്തു. കോഡ്\nഎന്റേതല്ലേ?"', [
 ('V', 'V', 'ഫർഹാനേ, ഇന്റേൺ ഇവിടെ എഴുതിയ ആപ്പ് കോഡ് ഇപ്പോൾ അവന്റെ സ്വന്തം സ്റ്റാർട്ടപ്പിൽ. സ്റ്റൈപെൻഡ് കൊടുത്തതല്ലേ?'),
 ('A', 'A', 'ആഷിക്കേ, ആ വർക്ക് ആരുടേത് എന്ന് ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ എഴുതിയിരുന്നോ?'),
 ('V', 'V', 'ഇല്ല. അത് പറയാതെ തന്നെ അറിയില്ലേ?'),
 ('A', 'A', 'ഊഹിക്കരുത്. ഐപി, അതായത് ബൗദ്ധിക സ്വത്ത്: കോഡ്, ഡിസൈൻ, എഴുത്ത് ആരുടേത് എന്ന് ലെറ്ററിൽ വ്യക്തമായി എഴുതണം.'),
 ('V', 'wide', 'അടുത്ത ബാച്ചിന് ആദ്യ ദിവസം തന്നെ ഒപ്പിടീക്കാം.'),
 ('A', 'wide', 'ആഷിക്കേ, എഴുതാത്ത ഉടമസ്ഥത തർക്കമാകും.')],
 'എഴുതാത്ത ഉടമസ്ഥത\nതർക്കമാകും', CI, names=('ഫർഹാന', 'ആഷിക്'), theme='faq',
 cap_ml='ഇന്റേൺ ഉണ്ടാക്കുന്ന കോഡ്, ഡിസൈൻ, എഴുത്ത് ആരുടേത് എന്ന് (ഐപി, ബൗദ്ധിക സ്വത്ത്) ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ആദ്യമേ എഴുതൂ. ഊഹിച്ചാൽ പിന്നെ തർക്കം. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ ലെറ്ററിൽ ഐപി ക്ലോസ് ഉണ്ടോ?',
 cap_en="Write down in the internship letter who owns the code, designs and writing an intern creates (IP, intellectual property). Assume, and you get a dispute later. General information, not legal advice. Does your letter have an IP clause?",
 cap_mg='Intern undaakkunna code, design, ezhuthu aarudethu ennu (IP, bauddhika swathu) internship letter-il aadyame ezhuthu. Oohichaal pinne tharkkam. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude letter-il IP clause undo?')

# 11 mistakes: the intern who left unhappy
duo('ixd016', 'student_interns', 'B', 'rooftop', 'ഇന്റേൺഷിപ്പ് തീർന്നു.\nഇന്റേൺ പോയത്\nപരാതിയുമായി', [
 ('V', 'V', 'ദീപ്തീ, രണ്ട് മാസം കഴിഞ്ഞ് ഇന്റേൺ "ഒന്നും പഠിച്ചില്ല, സർട്ടിഫിക്കറ്റും ഇല്ല" എന്ന് റിവ്യൂ ഇട്ടിട്ടാ പോയത്.'),
 ('A', 'A', 'വരുണേ, ലെറ്റർ ഉണ്ടായിരുന്നോ? മെന്റർ? ലേണിംഗ് പ്ലാൻ?'),
 ('V', 'V', 'ഒന്നുമില്ല. "വന്നോളൂ" എന്ന് പറഞ്ഞു, അത്ര തന്നെ.'),
 ('A', 'A', 'ആദ്യ ദിവസം ലെറ്റർ, മെന്റർ, പ്ലാൻ. അവസാന ദിവസം ചെയ്ത പണി എഴുതിയ സർട്ടിഫിക്കറ്റ്. അത്രയേ വേണ്ടൂ.'),
 ('V', 'wide', 'അടുത്ത ബാച്ചിന് ഇത് എന്റെ ചെക്ക്ലിസ്റ്റ്.'),
 ('A', 'wide', 'വരുണേ, ഇന്റേൺ പഠിച്ചാലേ നിങ്ങളുടെ പേരും വളരൂ.')],
 'ഇന്റേൺ പഠിച്ചാലേ\nപേര് വളരൂ', CI, names=('ദീപ്തി', 'വരുൺ'), theme='faq',
 cap_ml='ഇന്റേൺഷിപ്പിലെ സാധാരണ തെറ്റുകൾ: ലെറ്റർ ഇല്ല, മെന്റർ ഇല്ല, ലേണിംഗ് പ്ലാൻ ഇല്ല, അവസാനം സർട്ടിഫിക്കറ്റും ഇല്ല. ആദ്യ ദിവസം മൂന്നും, അവസാന ദിവസം ചെയ്ത പണി എഴുതിയ സർട്ടിഫിക്കറ്റും. ഇതിൽ ഏത് നിങ്ങൾ വിട്ടുപോയിട്ടുണ്ട്?',
 cap_en='Common internship mistakes: no letter, no mentor, no learning plan and no certificate at the end. Give the first three on day one and a certificate listing the work on the last day. Which one have you missed?',
 cap_mg='Internship-ile saadhaarana thettukal: letter illa, mentor illa, learning plan illa, avasaanam certificate-um illa. Aadya divasam moonnum, avasaana divasam cheytha pani ezhuthiya certificate-um. Ithil ethu ningal vittupoyittundu?')
