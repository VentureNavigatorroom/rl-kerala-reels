# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd152', 'nri_investing', 'A', 'office', 'പ്രവാസി സുഹൃത്ത് നാട്ടിലെ കമ്പനിയിൽ\nഷെയർ എടുത്തോ?', [('A', 'wide', 'രാഹുലേ, വിദേശത്തുള്ള ഒരാൾക്ക് നാട്ടിലെ കമ്പനിയിൽ ഓഹരി നൽകിയോ?'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റ്മെന്റ് വന്നതിന് ശേഷം ഫെമ ചട്ടങ്ങൾ പാലിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'ഷെയറുകൾ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ്സി ജിപിആർ നൽകണം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചില്ലെങ്കിൽ നടപടികൾ നേരിടേണ്ടി വരും.')],
 'വിദേശ നിക്ഷേപം\nസ്വീകരിക്കുമ്പോൾ നിയമങ്ങൾ\nഅറിയുക', topics.CTAS['nri'][0], theme='new',
 cap_ml='വിദേശത്തിരിക്കുന്നവർ നാട്ടിലെ കമ്പനിയിൽ പണം മുടക്കുമ്പോൾ ഫെമ നിയമങ്ങൾ കർശനമായി പാലിക്കണം. ഓഹരി നൽകി മുപ്പത് ദിവസത്തിനുള്ളിൽ ഫോറം സമർപ്പിക്കേണ്ടതുണ്ട്. PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='FEMA regulations must be followed strictly when foreign residents invest in local companies. Form FC-GPR must be filed within thirty days. Comment PRAVASI.',
 cap_mg='Videshathirikkunnavar nattile companynil panam mudakkumbol FEMA niyamangal strict aayi palikkanam. Comment PRAVASI.')

duo('pvt155', 'mudra_repeat', 'A', 'metro', '3 കാര്യം: മുദ്ര ലോൺ എടുത്തവർ അറിയാൻ', [('A', 'wide', 'കിരണേ, ചെറുകിട ബിസിനസ് നടത്തുന്നവർക്കായി മുദ്ര ലോൺ ഉണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, തരുൺ ലോൺ എടുത്തവർ തിരിച്ചടവ് പൂർത്തിയാക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'തരുൺ ലോൺ പൂർണ്ണമായി അടച്ചാൽ മാത്രമേ അടുത്ത ഘട്ടം കിട്ടൂ.'), ('V', 'wide', 'തരുൺ പ്ലസ് വഴി കൂടുതൽ തുക വായ്പയായി ലഭിക്കാൻ സാധ്യതയുണ്ട്.')],
 'മുദ്ര ലോൺ തിരിച്ചടവ്\nകൃത്യമായി പാലിക്കുക', topics.CTAS['nri'][1], theme='tip',
 cap_ml='മുദ്ര തരുൺ ലോൺ പൂർണ്ണമായി അടച്ചുതീർത്തവർക്ക് മാത്രമേ തരുൺ പ്ലസ് വായ്പയ്ക്ക് പരിഗണിക്കൂ. ബാങ്ക് നിയമങ്ങൾ അറിഞ്ഞ് മുന്നോട്ട് പോവുക. NORKA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Mudra Tarun Plus loans are considered only after fully repaying the existing Tarun loan. Comment NORKA for guidance.',
 cap_mg='Mudra Tarun loan poornamayi adachutheernnavarkke Tarun Plus loan-nu pariganikku. Comment NORKA.')

duo('pvd156', 'gulf_returnee', 'B', 'metro', 'ഗൾഫ് ജോലി നിർത്തി നാട്ടിലെത്തിയ\nസുഹൃത്തിന്', [('A', 'wide', 'കിരണേ, വിദേശത്ത് വർഷങ്ങളോളം ജോലി ചെയ്ത് നാട്ടിൽ തിരിച്ചെത്തിയോ?'), ('V', 'V', 'അഞ്ജലീ, സ്വന്തമായി ഒരു ബിസിനസ് തുടങ്ങാൻ ആലോചിക്കുന്നുണ്ടോ?'), ('A', 'A', 'പ്രവാസികൾക്കായി ബാങ്ക് വായ്പ നൽകുന്ന പദ്ധതിയുണ്ട്.'), ('V', 'wide', 'ഈ വിവരം നാട്ടിൽ തിരിച്ചെത്തിയ ആ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.')],
 'നാട്ടിൽ സംരംഭം തുടങ്ങാൻ\nഈ വിവരം പങ്കുവെക്കൂ', topics.CTAS['nri'][1], theme='crm',
 cap_ml='ഗൾഫ് ജോലി അവസാനിപ്പിച്ച് നാട്ടിൽ തിരിച്ചെത്തിയ പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കുവെക്കൂ. NORKA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share this with your friend who returned from the Gulf and wants to start a business. Comment NORKA.',
 cap_mg='Gulf joli avasanippichu nattil thirichethiya pravasi suhruthukalkku ee vivaram പങ്കുവെക്കൂ. Comment NORKA.')

duo('pvd157', 'nri_investing', 'B', 'office', 'വിദേശ നിക്ഷേപത്തിന്റെ വാർഷിക കണക്ക്', [('A', 'wide', 'രാഹുലേ, കമ്പനിയിൽ വിദേശ നിക്ഷേപം ഉണ്ടെങ്കിൽ വാർഷിക റിട്ടേൺ വേണം.'), ('V', 'V', 'നേഹ, എഫ്എൽഎ റിട്ടേൺ കൃത്യസമയത്ത് സമർപ്പിക്കേണ്ടത് പ്രധാനമാണ്.'), ('A', 'A', 'എല്ലാ വർഷവും ജൂലൈ പതിനഞ്ചിനകം ഇത് നൽകിയിരിക്കണം.'), ('V', 'wide', 'സമയപരിധി പാലിച്ചില്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.')],
 'വാർഷിക റിട്ടേൺ സമർപ്പിക്കാൻ\nതീയതി ഓർത്തുവെക്കൂ', topics.CTAS['nri'][0], theme='new',
 cap_ml='വിദേശ നിക്ഷേപമുള്ള കമ്പനികൾ എല്ലാ വർഷവും ജൂലൈ പതിനഞ്ചിനകം FLA റിട്ടേൺ സമർപ്പിക്കണം. PRAVASI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Companies with foreign investment must submit the FLA return by July 15 every year. Comment PRAVASI.',
 cap_mg='Videshakshepamulla companykal ella varshavum July pathinanjinakam FLA return samarpikkanam. Comment PRAVASI.')
