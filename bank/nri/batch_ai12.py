# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd158', 'nri_investing', 'A', 'home', 'വിദേശ നിക്ഷേപത്തിന്റെ വാർഷിക കണക്ക്\nഎപ്പോഴാണ് നൽകേണ്ടത്?', [('A', 'wide', 'അരുണേ, നാട്ടിലെ കമ്പനിയിൽ വിദേശത്തുനിന്നും പണം നിക്ഷേപിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഈ നിക്ഷേപത്തിന്റെ വാർഷിക കണക്കുകൾ നൽകേണ്ടത് എപ്പോഴാണ്?'), ('A', 'A', 'എഫ്.എൽ.എ റിട്ടേൺ എല്ലാ വർഷവും ജൂലൈ പതിനഞ്ചിനകം സമർപ്പിക്കണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഈ കണക്കുകൾ നൽകാൻ ശ്രദ്ധിക്കുക.')],
 'ഫ്ലാ റിട്ടേൺ കൃത്യം\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['nri'][0], theme='new',
 cap_ml='വിദേശ നിക്ഷേപമുള്ള കമ്പനികൾ കൃത്യസമയത്ത് വാർഷിക കണക്കുകൾ നൽകേണ്ടതുണ്ട്. PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Companies with foreign investments need to file annual returns on time. Comment PRAVASI.',
 cap_mg='Videsha nikshepamulla kampanikal varshika kanakkukal nalkendathu eppozhanennariyo? Comment PRAVASI.')

duo('pvd159', 'family_business_nri', 'A', 'rooftop', 'കമ്പനി ഷെയർ കൈമാറുമ്പോൾ\nഅറുപത് ദിവസത്തിന്റെ കണക്ക്', [('A', 'wide', 'ശ്യാമേ, വിദേശത്തുള്ള ഒരാൾക്ക് കമ്പനിയുടെ ഷെയർ നൽകിയതാണ്.'), ('V', 'V', 'ആര്യേ, ഈ ഷെയർ കൈമാറ്റം രജിസ്റ്റർ ചെയ്യാൻ സമയപരിധി ഉണ്ടോ?'), ('A', 'A', 'ഓഹരികൾ കൈമാറി അറുപത് ദിവസത്തിനകം എഫ്.സി.ടി.ആർ.എസ് ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഈ സമയപരിധി പാലിക്കാൻ പ്രത്യേകം ശ്രദ്ധിക്കുക.')],
 'കൃത്യസമയത്ത് ഫയൽ ചെയ്യാം\nനടപടികൾ പാലിക്കുക', topics.CTAS['nri'][0], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know what to do during share transfers? Comment PRAVASI.',
 cap_mg='Share kaimattam cheyyumbol cheyyenda karyangal enthanennariyo? Comment PRAVASI.')

duo('pvd160', 'returnee_loan', 'A', 'library', 'മുദ്ര ലോൺ പൂർത്തിയാക്കിയോ?\nഅടുത്ത പടി എന്താണ്?', [('A', 'wide', 'അനൂപേ, മുദ്ര ലോൺ തുക പൂർണ്ണമായി അടച്ചു തീർത്തിട്ടുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി പുതിയൊരു ഉയർന്ന വായ്പയ്ക്ക് അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'മുദ്ര തരുൺ ലോൺ പൂർണ്ണമായി തിരിച്ചടച്ചാൽ മാത്രമേ തരുൺ പ്ലസ് ലഭിക്കൂ.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞുമാത്രം ലോണിന് ശ്രമിക്കുക.')],
 'ലോൺ തിരിച്ചടവ് പ്രധാനം\nനിയമങ്ങൾ മനസ്സിലാക്കുക', topics.CTAS['nri'][0], theme='faq',
 cap_ml='മുദ്ര ലോണിന് ശേഷം അടുത്ത വായ്പ ലഭിക്കുന്നതിനുള്ള നിബന്ധനകൾ എന്തൊക്കെയാണ്? PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the rules for getting the next loan after Mudra? Comment PRAVASI.',
 cap_mg='Mudra loan sesham adutha vaypa labikkunna nibandhanakal enthanennariyo? Comment PRAVASI.')

duo('pvd161', 'nri_investing', 'A', 'metro', 'കമ്പനി ഷെയർ നൽകിയോ?\nമുപ്പത് ദിവസത്തിനുള്ളിൽ ചെയ്യേണ്ടത്', [('A', 'wide', 'കിരണേ, വിദേശ നിക്ഷേപകന് കമ്പനി ഓഹരികൾ നൽകിയിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനുള്ള വിവരങ്ങൾ എപ്പോഴാണ് സമർപ്പിക്കേണ്ടത്?'), ('A', 'A', 'ഓഹരികൾ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ്.സി.ജി.പി.ആർ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഈ നിയമം എല്ലാ കമ്പനികളും പാലിക്കേണ്ടതാണ്.')],
 'രേഖകൾ കൃത്യമാക്കുക\nനിയമം പാലിക്കുക', topics.CTAS['nri'][0], theme='new',
 cap_ml='വിദേശ നിക്ഷേപകർക്ക് ഓഹരികൾ നൽകുമ്പോൾ പാലിക്കേണ്ട നിയമങ്ങൾ എന്തൊക്കെയാണ്? PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the rules when issuing shares to foreign investors? Comment PRAVASI.',
 cap_mg='Videsha nikshepakkarkku oharikal nalkumbol palikkenda niyamangal enthanennariyo? Comment PRAVASI.')
