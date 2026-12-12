# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd097', 'new_company_roc', 'B', 'office', 'കമ്പനി തുടങ്ങി, ആദ്യ 6 മാസം കഴിഞ്ഞു', [('A', 'wide', 'രാഹുലേ, ഇൻകോർപ്പറേഷൻ കഴിഞ്ഞ് 180 ദിവസമായി.'), ('V', 'V', 'നേഹ, അത് കഴിഞ്ഞിട്ട് എന്താ കുഴപ്പം?'), ('A', 'A', 'ഐഎൻസി 20എ ഫോം കൊടുക്കണം.'), ('V', 'wide', 'വൈകിയാൽ പിഴ വരും.')],
 'സമയത്തിന് ചെയ്യുക\nപിഴ ഒഴിവാക്കാം', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞു ആദ്യ ആറു മാസത്തിനുള്ളിൽ ചെയ്യേണ്ട ഒരു പ്രധാന കാര്യം. ഇത് എന്താണെന്ന് നോക്കൂ.',
 cap_en='An important compliance requirement within the first six months of company incorporation.',
 cap_mg='Company registration kazhinju aaru masathinu akathu cheyyenda karyam.')

duo('rcd098', 'late_filer', 'B', 'home', 'രണ്ട് ഫോം വൈകിയാൽ പിഴ എന്ത്?', [('A', 'wide', 'അരുണേ, രണ്ട് ഫോമുകൾ വൈകിയാണ് കൊടുത്തത്.'), ('V', 'V', 'സ്നേഹേ, ഒരു പിഴ അടച്ചാൽ മതിയോ?'), ('A', 'A', 'ഓരോ ഫോമിനും വെവ്വേറെ പിഴയുണ്ട്.'), ('V', 'wide', 'ദിവസം തോറും അത് കൂടും.')],
 'വൈകിയ ഓരോ ദിവസവും\nപിഴ കൂടിക്കൊണ്ടിരിക്കും', topics.CTAS['roc'][1], theme='new',
 cap_ml='വൈകി ഫയൽ ചെയ്യുമ്പോൾ ഓരോ ഫോമിനും വരുന്ന പിഴയെക്കുറിച്ച് അറിയുക.',
 cap_en='Understand how late fees apply separately for each delayed form.',
 cap_mg='Vazhki file cheyyumbolulla late fees kurichu ariyu.')

duo('rcd100', 'nri_director', 'B', 'metro', 'ദുബായിൽ ഇരുന്ന് കമ്പനി നോക്കുന്നു', [('A', 'wide', 'കിരണേ, ഞാൻ ഗൾഫിലാണ്, കമ്പനി നാട്ടിലാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഡയറക്ടർ കെവൈസി ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഓരോ ഡയറക്ടറും കെവൈസി ചെയ്യണം.'), ('V', 'wide', 'അത് എല്ലാ വർഷവും വേണം.')],
 'വിദേശത്തിരുന്നാലും\nകെവൈസി നിർബന്ധമാണ്', topics.CTAS['roc'][0], theme='crm',
 cap_ml='വിദേശത്ത് താമസിക്കുന്ന ഡയറക്ടർമാർ അറിഞ്ഞിരിക്കേണ്ട വാർഷിക കെവൈസി വിവരങ്ങൾ.',
 cap_en='Important KYC requirements for directors living abroad.',
 cap_mg='Videshathirikkunna directors arinjirikkenda KYC vivarangal.')
