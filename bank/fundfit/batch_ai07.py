# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd059', 'profitable_shop', 'A', 'office', 'സ്റ്റോക്ക് വാങ്ങാൻ ലോണോ അതോ ഷെയർ\nകൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, ലാഭമുള്ള കടയ്ക്ക് സ്റ്റോക്ക് വേണം.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്ററെ കൂട്ടിയാലോ?'), ('A', 'A', 'ഇൻവെസ്റ്റർക്ക് എന്നും ലാഭത്തിൽ പങ്ക് കൊടുക്കണം.'), ('V', 'wide', 'ലോൺ അടച്ചു തീർത്താൽ തീർന്നു.')],
 'ലോൺ ആണ് ചിലപ്പോൾ നല്ലത്\nപങ്ക് നൽകേണ്ടി വരില്ല', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='ലാഭമുള്ള ബിസിനസിന് ഫണ്ട് കണ്ടെത്താൻ ലോണാണോ ഇൻവെസ്റ്ററാണോ നല്ലതെന്ന് നോക്കാം. ഓരോന്നിന്റെയും ഗുണങ്ങൾ അറിയൂ.',
 cap_en='Choosing between a loan and giving equity for business expansion. Understand how profit sharing works.',
 cap_mg='Business-ൽ ഫണ്ട് കണ്ടെത്താൻ loan ആണോ investor ആണോ നല്ലത് എന്ന് നോക്കാം.')

duo('ffd062', 'returnee_expand', 'B', 'home', 'പ്രവാസി തിരിച്ചെത്തി ബിസിനസ്\nവികസിപ്പിക്കുന്നുവോ?', [('A', 'wide', 'അരുണേ, നോർക്ക പോലുള്ളവയ്ക്ക് പ്രത്യേക നിയമങ്ങളുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, PMEGP പുതിയ യൂണിറ്റുകൾക്കാണ്.'), ('A', 'A', 'വിപുലീകരണത്തിന് ഇത് ബാധകമല്ല.'), ('V', 'wide', 'ചട്ടങ്ങൾ കൃത്യമായി നോക്കുക.')],
 'പദ്ധതികളുടെ നിയമങ്ങൾ അറിഞ്ഞ്\nമാത്രം മുന്നോട്ട് പോവുക', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='പ്രവാസികൾക്കായി നടപ്പിലാക്കുന്ന വിവിധ പദ്ധതികളും ലോണുകളും എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Understanding scheme rules for returnees expanding their businesses.',
 cap_mg='Returnee schemes-ഉം PMEGP-യും സംബന്ധിച്ച പ്രധാന കാര്യങ്ങൾ.')

duo('ffd063', 'direct_import', 'A', 'metro', 'വിദേശത്തുനിന്ന് നേരിട്ട് സ്റ്റോക്ക്\nഇറക്കാമോ?', [('A', 'wide', 'കിരണേ, ഇതിന് ഐഇസി കോഡ് വേണം.'), ('V', 'V', 'അഞ്ജലീ, കസ്റ്റംസ് ഡ്യൂട്ടിയും നൽകേണ്ടി വരും.'), ('A', 'A', 'ഉൽപ്പന്നങ്ങളുടെ ചട്ടങ്ങൾ പാലിക്കണം.'), ('V', 'wide', 'എല്ലാ രേഖകളും മുൻകൂട്ടി ശരിയാക്കുക.')],
 'നേരിട്ട് ഇറക്കുമതി ചെയ്യുമ്പോൾ\nഐഇസി നിർബന്ധമാണ്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='വിദേശ രാജ്യങ്ങളിൽ നിന്ന് നേരിട്ട് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യാൻ ആവശ്യമായ രേഖകളും ചട്ടങ്ങളും.',
 cap_en='Direct import requirements including IEC, customs duty, and product rules.',
 cap_mg='Direct import ചെയ്യുമ്പോൾ IEC ഉം customs duty-യും അറിഞ്ഞിരിക്കുക.')

duo('ffd064', 'profitable_shop', 'A', 'classroom', 'ബാങ്കുകൾക്ക് ഒരു പ്രൊജക്റ്റ്\nറിപ്പോർട്ട് മതിയോ?', [('A', 'wide', 'ആദർശേ, ഡിപിആർ പല ആവശ്യങ്ങൾക്ക് ഉപയോഗിക്കാം.'), ('V', 'V', 'നിമ്മീ, ബാങ്ക് ലോണിനും ഇത് വേണം.'), ('A', 'A', 'പദ്ധതികൾക്കും ഇൻവെസ്റ്റർമാർക്കും ഇത് നൽകാം.'), ('V', 'wide', 'കൃത്യമായി തയാറാക്കുക.')],
 'ഒന്നിച്ചുള്ള പ്രൊജക്റ്റ്\nറിപ്പോർട്ട് പലയിടത്തും\nഉപയോഗിക്കാം', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും മറ്റ് പദ്ധതികൾക്കും ഒരു പ്രൊജക്റ്റ് റിപ്പോർട്ട് എങ്ങനെ ഉപയോഗിക്കാമെന്ന് നോക്കാം.',
 cap_en='Reusing a well-prepared detailed project report for banks, schemes, and investors.',
 cap_mg='DPR എങ്ങനെ bank loan-നും மற்ற schemes-നും ഉപയോഗിക്കാം.')

