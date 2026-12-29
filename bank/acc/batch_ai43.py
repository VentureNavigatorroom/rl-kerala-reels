# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd198', 'small_trader_acc', 'A', 'library', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ GST റിട്ടേൺ?', [('A', 'wide', 'അനൂപേ, പഴയ റിട്ടേണുകൾ ഒന്നും ഫയൽ ചെയ്തിട്ടില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'അതിന് ശേഷം പിന്നെ ഫയൽ ചെയ്യാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഇല്ല, പോർട്ടൽ വഴി പിന്നീട് അത് നൽകാൻ കഴിയില്ല.')],
 'കൃത്യമായി ചെയ്യൂ,\nപോർട്ടൽ ബ്ലോക്ക് ഒഴിവാക്കൂ.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ വഴി റിട്ടേൺ നൽകാൻ പറ്റില്ല. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='GST portal blocks returns after three years. Send this to a friend who needs to see it.',
 cap_mg='Moonu varsham kazhinjal GST portal block akum. Send this to your business friends.')

duo('acd199', 'new_company_acc', 'B', 'rooftop', 'GSTR-1-ൽ ബിൽ തെറ്റിയാൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'ശ്യാമേ, ജി.എസ്.ടി റിട്ടേൺ നൽകിയപ്പോൾ സെയിൽസ് കണക്കിൽ ചെറിയ മാറ്റം വന്നു.'), ('V', 'V', 'ആര്യേ, അത് GSTR-3B-യിൽ നേരിട്ട് മാറ്റാൻ പറ്റില്ല.'), ('A', 'A', 'പിന്നെ എവിടെയാണ് അത് ശരിയാക്കേണ്ടത്?'), ('V', 'wide', 'GSTR-1A വഴി വേണം അത് തിരുത്താൻ.')],
 'ശരിയായ വഴി,\nപിഴകൾ ഒഴിവാക്കും.', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ തെറ്റുകൾ GSTR-1A വഴി തിരുത്താം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Fix your GST return errors using GSTR-1A. Comment below for details.',
 cap_mg='GST return തെറ്റുകൾ GSTR-1A വഴി ശരിയാക്കാം. Comment ACCOUNTS.')

duo('acd201', 'small_trader_acc', 'B', 'hospital', 'പുതിയ ടാക്സ് വർഷം തുടങ്ങിയത്\nഅറിഞ്ഞോ?', [('A', 'wide', 'ജോസഫേ, പഴയ നിയമമല്ലേ ഇൻകം ടാക്സിന് ഉള്ളത്?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, പുതിയ ഇൻകം ടാക്സ് നിയമം വന്നു.'), ('A', 'A', 'സെക്ഷൻ നമ്പറുകളിൽ മാറ്റം വന്നിട്ടുണ്ടോ?'), ('V', 'wide', 'അതെ, പുതിയ നിയമപ്രകാരമുള്ള സെക്ഷനുകൾ നോക്കണം.')],
 'നിയമങ്ങൾ അറിയുക,\nതെറ്റുകൾ ഒഴിവാക്കുക.', topics.CTAS['acc'][0], theme='faq',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമത്തെക്കുറിച്ച് അറിയുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Know the new income tax rules and sections. Comment ITR for details.',
 cap_mg='Puthiya income tax niyamam ariyuka. Comment ITR.')

duo('acd202', 'new_company_acc', 'B', 'gym', 'പ്രൊഫഷണലുകൾക്ക് പ്രെസംപ്റ്റീവ്\nടാക്സ്.', [('A', 'wide', 'ജസ്റ്റിനേ, എല്ലാ ജോലിക്കാർക്കും ഇത് ബാധകമാണോ?'), ('V', 'V', 'റിയാ, ചില വ്യവസ്ഥകൾക്ക് വിധേയമായി ഇത് ചെയ്യാം.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'നിശ്ചിത വരുമാനത്തിന്റെ അടിസ്ഥാനത്തിലാണ് ഇത്.')],
 'വ്യവസ്ഥകൾ അറിയുക,\nനികുതി നൽകുക.', topics.CTAS['acc'][1], theme='new',
 cap_ml='പ്രൊഫഷണലുകൾക്കുള്ള പ്രെസംപ്റ്റീവ് ടാക്സ് രീതി അറിയുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand presumptive taxation for professionals. Comment ACCOUNTS.',
 cap_mg='Presumptive taxation kurichu ariyan comment ACCOUNTS.')
