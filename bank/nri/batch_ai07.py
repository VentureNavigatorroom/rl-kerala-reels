# nri: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd131', 'gulf_returnee', 'B', 'office', 'രണ്ട് വർഷം ഗൾഫിൽ\nജോലി കഴിഞ്ഞു വന്നതാണോ?\nNDPREM ലോൺ അറിയൂ', [('A', 'wide', 'രാഹുലേ, ഗൾഫിൽ നിന്ന് തിരിച്ചുവന്നവർക്ക് NORKA വഴി ലോൺ കിട്ടുമോ?'), ('V', 'V', 'നേഹ, അതിന് കുറഞ്ഞത് എത്ര കാലം വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം?'), ('A', 'A', 'രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്ത് തിരിച്ചുവന്നവർക്ക് അപേക്ഷിക്കാം.'), ('V', 'wide', 'NDPREM വഴി ബാങ്ക് ലോണുകൾക്ക് സബ്സിഡി സഹായം ലഭിക്കാറുണ്ട്.')],
 'വിദേശത്തെ പ്രവാസം\nനാട്ടിൽ ബിസിനസ് ആകട്ടെ', topics.CTAS['nri'][1], theme='faq',
 cap_ml='രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്ത് മടങ്ങിയെത്തിയ പ്രവാസികൾക്ക് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ NORKA NDPREM പദ്ധതിയുണ്ട്. ബാങ്കുകൾ വഴിയാണ് ഈ ലോൺ ലഭ്യമാകുന്നത്. കൂടുതൽ വിവരങ്ങൾ അറിയണോ?',
 cap_en='Keralites returning after at least 2 years abroad can apply for the NORKA NDPREM scheme for business loans. Partner banks provide the funding with subsidy support. Want to know more?',
 cap_mg='Randu varshamengilum videshath joli cheythu madangiyethiya pravasikalku nattil business thudangan NORKA NDPREM paddhathiundu. Bankukal vazhiyaanu ee loan labhyamakkunnath. Kooduthal vivarangal ariyanamo?')

duo('pvd132', 'returnee_loan', 'A', 'beach', 'PMEGP ലോണും NORKA\nസബ്സിഡിയും ഒരേസമയം\nവാങ്ങാൻ പറ്റുമോ?', [('A', 'wide', 'നിഖിലേ, PMEGP ലോൺ എടുക്കുന്ന യൂണിറ്റിന് NORKA സബ്സിഡി കൂടി കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, അങ്ങനെ രണ്ട് സ്കീമും കൂടി ഒന്നിച്ച് ഉപയോഗിക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇല്ല, ഒരു പുതിയ യൂണിറ്റിന് ഒരു സർക്കാർ സബ്സിഡി മാത്രമേ ലഭിക്കൂ.'), ('V', 'wide', 'ഏത് സ്കീമാണ് നിങ്ങൾക്ക് ലാഭകരമെന്ന് നോക്കി മാത്രം അപേക്ഷിക്കുക.')],
 'ഒരു യൂണിറ്റിന്\nഒരു സബ്സിഡി മാത്രം', topics.CTAS['nri'][0], theme='crm',
 cap_ml='പുതിയതായി തുടങ്ങുന്ന ഒരു ബിസിനസ് യൂണിറ്റിന് ഒരു സർക്കാർ സബ്സിഡി മാത്രമേ ലഭിക്കുകയുള്ളൂ. PMEGP അല്ലെങ്കിൽ NORKA സ്കീമുകളിൽ ഒന്ന് മാത്രം തിരഞ്ഞെടുക്കുക. നിങ്ങൾക്ക് ഏതാണ് അനുയോജ്യം?',
 cap_en='A new business unit can only claim one government subsidy. You cannot combine PMEGP and NORKA subsidies for the same project. Which one fits your plan?',
 cap_mg='Puthiyathayi thudanguna oru business unitinu oru sarkar subsidy mathrame labhikkayullu. PMEGP allenkil NORKA schemukalil onnu mathram thiranjedukkuka. Ningalk ethannu anuyojyam?')

duo('pvd133', 'nri_investing', 'B', 'library', 'വിദേശത്തുള്ള കസിൻ\nപണം അയച്ചു; കമ്പനിയിൽ\nഷെയർ കൊടുത്തോ?', [('A', 'wide', 'അനൂപേ, വിദേശത്തുള്ള കസിൻ പണം അയച്ചപ്പോൾ കമ്പനി ഷെയർ നൽകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് RBI അറിയിക്കേണ്ട ഫോമുകൾ വല്ലതും ഫയൽ ചെയ്തോ?'), ('A', 'A', 'ഷെയർ നൽകി 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'FEMA നിയമങ്ങൾ പാലിച്ചില്ലെങ്കിൽ വലിയ തുക പിഴ വരാം.')],
 'വിദേശ നിക്ഷേപം\nFEMA നിയമം പാലിക്കൂ', topics.CTAS['nri'][0], theme='new',
 cap_ml='നാട്ടിലെ കമ്പനിയിൽ വിദേശ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ RBI നിയമങ്ങൾ പാലിക്കണം. ഷെയർ നൽകിയാൽ 30 ദിവസത്തിനകം FC-GPR ഫോം നൽകാൻ മറക്കരുത്. നിങ്ങളുടെ ബിസിനസ്സിൽ വിദേശ നിക്ഷേപമുണ്ടോ?',
 cap_en='Foreign investment in an Indian company requires RBI compliance. Ensure you file FC-GPR within 30 days of issuing shares. Do you have foreign investors in your company?',
 cap_mg='Nattile companyil videsha nikshepam swikarikkumpol RBI niyamangal palikkanam. Share nalkiyal 30 divasathinakam FC-GPR form nalkunnu ennu urappakkuka. Ningalude businessil videsha nikshepamundo?')

duo('pvd134', 'family_business_nri', 'B', 'home', 'ഭർത്താവിന് ഒരു യൂണിറ്റ്\nഉണ്ട്; ഭാര്യയ്ക്ക് വേറെ\nPMEGP ലോൺ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, ഭർത്താവിന്റെ പേരിൽ PMEGP യൂണിറ്റുണ്ട്, എനിക്കും ഒരെണ്ണം തുടങ്ങണം.'), ('V', 'V', 'സ്നേഹേ, ഒരേ കുടുംബത്തിൽ രണ്ട് പേർക്ക് ഈ ലോൺ കിട്ടാൻ പ്രയാസമാണ്.'), ('A', 'A', 'PMEGP നിയമപ്രകാരം ഒരു കുടുംബത്തിൽ ഒരാൾക്ക് മാത്രമേ ലോൺ കിട്ടൂ.'), ('V', 'wide', 'ഭർത്താവും ഭാര്യയും ഒരു കുടുംബമായിട്ടാണ് ഈ സ്കീമിൽ വരുന്നത്.')],
 'ഒരു കുടുംബം\nഒരു PMEGP ലോൺ', topics.CTAS['nri'][0], theme='faq',
 cap_ml='PMEGP ലോൺ സ്കീം പ്രകാരം ഒരു കുടുംബത്തിൽ ഒരാൾക്ക് മാത്രമേ ആനുകൂല്യം ലഭിക്കുകയുള്ളൂ. ഭർത്താവിനും ഭാര്യയ്ക്കും പ്രത്യേകമായി അപേക്ഷിക്കാൻ സാധിക്കില്ല. നിങ്ങൾ ലോണിന് അപേക്ഷിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Under PMEGP guidelines, only one person per family (husband and wife) is eligible for the subsidy. Multiple members from the same household cannot apply separately. Are you planning to apply?',
 cap_mg='PMEGP loan scheme prakaram oru kudumbathil oraluku mathrame anukulyam labhikkayullu. Bharthavinum bharyaykum prathyekamayi apekshikkan sadhikilla. Ningal loanu apekshikkan plan cheyyunnundo?')

duo('pvd135', 'gulf_returnee', 'B', 'metro', 'ഗൾഫിൽ നിന്ന് തിരിച്ചെത്തി;\nബാങ്കിൽ NORKA ലോണിന്\nപോയപ്പോൾ നടന്നത്', [('A', 'wide', 'കിരണേ, NORKA ലോണിന് അപേക്ഷിക്കാൻ ഗ്രാമത്തിലെ സഹകരണ ബാങ്കിൽ പോയി.'), ('V', 'V', 'അഞ്ജലീ, അവിടെ അവർ ഈ സ്കീം ചെയ്യുന്നില്ല എന്ന് പറഞ്ഞോ?'), ('A', 'A', 'അതെ, തിരഞ്ഞെടുക്കപ്പെട്ട ബാങ്കുകൾ വഴി മാത്രമേ ഈ ലോൺ കിട്ടൂ.'), ('V', 'wide', 'പങ്കാളികളായ ബാങ്കുകൾ ഏതൊക്കെയാണെന്ന് നോക്കി മാത്രം പോകുക.')],
 'പങ്കാളി ബാങ്കുകൾ\nമാത്രം നോക്കുക', topics.CTAS['nri'][1], theme='crm',
 cap_ml='NORKA NDPREM ലോണുകൾ എല്ലാ ബാങ്കുകൾ വഴിയും ലഭിക്കില്ല. ഈ പദ്ധതിയിൽ പങ്കാളികളായ ബാങ്കുകളിൽ മാത്രമേ അപേക്ഷിക്കാൻ സാധിക്കൂ. പ്രവാസികൾക്ക് ഈ വിവരം ഉപകാരപ്പെടുമോ?',
 cap_en='NORKA NDPREM loans are only available through specific partner banks. Checking the list of participating banks before applying is essential. Will this info help returnees?',
 cap_mg='NORKA NDPREM loanukal ella bankukal vazhiyum labhikilla. Ee paddhathiyil pankalikalaya bankukalil mathrame apekshikkan sadhikku. Pravasikalku ee vivaram upakarappadumo?')
