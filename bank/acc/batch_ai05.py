# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('acd035', 'small_trader_acc', 'A', 'office', 'GSTR-1 മാറ്റി എഴുതാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ജി.എസ്.ടി വൺ ഫയൽ ചെയ്തപ്പോൾ വിൽപ്പന കണക്ക് തെറ്റിപ്പോയി.'), ('V', 'V', 'നേഹ, എന്നാൽ പോർട്ടലിൽ ത്രീ ബി ഫയൽ ചെയ്യുമ്പോൾ അത് തിരുത്താൻ പറ്റില്ലേ?'), ('A', 'A', 'ജി.എസ്.ടി ത്രീ ബി പോർട്ടൽ ലോക്ക് ചെയ്യും. ത്രീ ബിക്ക് മുൻപ് വൺ എ വഴി മാറ്റാം.'), ('V', 'wide', 'വൺ എ വഴി തിരുത്തിയാൽ ത്രീ ബി കൃത്യമായി കൊടുക്കാം.')],
 'വൺ എ ഉപയോഗിക്കൂ \n ത്രീ ബി ലോക്ക് ഒഴിവാക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി വണ്ണിലെ തെറ്റുകൾ ത്രീ ബി ഫയൽ ചെയ്യുന്നതിന് മുൻപ് വൺ എ വഴി തിരുത്താം. ഇത് ത്രീ ബി ലോക്കാകുന്നത് ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് ഇത്തരം സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Sales figures in GSTR-1 can be corrected using GSTR-1A before filing 3B. This keeps your 3B process smooth. Need help with GST returns?',
 cap_mg='GSTR-1-le thettukal 3B file cheyyunnathinu munpu 1A vazhi thiruthaam. Ithu 3B lock aakunnathu ozhivaakan sahaayikkum. Njangalodu chodhikkamo?')
