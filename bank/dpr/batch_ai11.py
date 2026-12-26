# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd253', 'pmegp_dpr', 'A', 'library', 'PMEGP സ്കീമിൽ പുതിയ അപേക്ഷ നൽകാൻ\nപറ്റുമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ യൂണിറ്റ് തുടങ്ങാൻ PMEGP വഴി അപേക്ഷിക്കാൻ നോക്കുകയാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ പുതിയ അപേക്ഷകൾ നൽകുന്നത് താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നതുവരെ പോർട്ടലിൽ അപേക്ഷ ലഭ്യമാകില്ല.'), ('V', 'wide', 'എന്നാൽ ഇതിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കാവുന്നതാണ്.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nബാങ്കുമായി സംസാരിക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='PMEGP സ്കീമിന്റെ ഇപ്പോഴത്തെ അവസ്ഥ എന്താണ്? ഈ വിവരം സുഹൃത്തുക്കളിലേക്ക് എത്തിക്കൂ.',
 cap_en='What is the current status of the PMEGP scheme? Share this update with friends.',
 cap_mg='PMEGP scheminde ippozhathe avastha enthanu? ee vivaram friendsilekk ethikku.')

duo('dpd254', 'mudra_dpr', 'A', 'rooftop', 'മുദ്ര ലോണിനായി ഡി.പി.ആർ ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ചെറുകിട ബിസിനസിനായി മുദ്ര ലോൺ ചോദിച്ചപ്പോൾ ഡി.പി.ആർ ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, എല്ലാ ലോണുകൾക്കും ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'ബാങ്കുകൾ പ്രൊജക്ട് കോസ്റ്റും തിരിച്ചടവ് ശേഷിയും പരിശോധിക്കാൻ ഇത് ചോദിക്കാറുണ്ട്.'), ('V', 'wide', 'ഓരോ ബാങ്കിന്റെയും നിബന്ധനകൾക്കനുസരിച്ചായിരിക്കും ഇത് നൽകേണ്ടത്.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്കിന് നൽകുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='മുദ്ര ലോണിന് ഡി.പി.ആർ എന്തിനാണ് എന്ന് മനസ്സിലാക്കൂ. ഈ വീഡിയോ മറ്റുള്ളവരിലേക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Understand why DPR is needed for Mudra loans. Share this video with others.',
 cap_mg='Mudra loan-nu DPR enthinanenn manassilakku. ee video matullavarilekk share cheyyu.')
