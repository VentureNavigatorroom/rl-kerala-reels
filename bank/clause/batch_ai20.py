# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld118', 'late_payment', 'B', 'library', 'നാല് മാസമായി പണം കിട്ടിയില്ലേ?\nകരാറിലെ പ്രശ്നം', [('A', 'wide', 'അനൂപേ, ജോലി തീർന്നിട്ട് മാസങ്ങളായി, പണം കിട്ടിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ പണം നൽകേണ്ട തീയതി എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'അത് ശ്രദ്ധിച്ചില്ല, ഉടൻ തരും എന്നാണ് പറഞ്ഞത്.'), ('V', 'wide', 'കൃത്യമായ തീയതിയും വ്യവസ്ഥകളും വേണം.')],
 'തീയതി ഇല്ലാത്ത കരാർ\nപണി തരും', topics.CTAS['clause'][1], theme='faq',
 cap_ml='പണം നൽകേണ്ട തീയതി കരാറിൽ ഇല്ലെങ്കിൽ വലിയ ബുദ്ധിമുട്ടാകും. ഇതുപോലെ ആർക്കെങ്കിലും സംഭവിച്ചിട്ടുണ്ടോ?',
 cap_en='Payment dates in contracts prevent long delays. Check your terms today.',
 cap_mg='Payment date ഇല്ലെങ്കിൽ പണം കിട്ടാൻ വൈകും. ഈ കാര്യം ശ്രദ്ധിക്കൂ.')

duo('cld119', 'about_to_sign', 'B', 'hospital', 'ചെറിയ ജോലിക്ക് ബാധ്യത പരിധിയില്ലാതെ\nനൽകരുത്', [('A', 'wide', 'ജോസഫേ, ലഭിക്കുന്ന ചെറിയ തുകയേക്കാൾ വലിയ ബാധ്യതയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇൻഡെംനിറ്റി ക്ലോസ് ശ്രദ്ധിച്ചോ?'), ('A', 'A', 'അതെന്താണെന്ന് നോക്കാൻ മറന്നു.'), ('V', 'wide', 'നഷ്ടപരിധി ബാധ്യത പരിമിതപ്പെടുത്തണം.')],
 'ബാധ്യതയ്ക്ക് പരിധി വെക്കുക\nസുരക്ഷിതമായിരിക്കുക', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറിലെ നഷ്ടപരിധി ബാധ്യതകൾ വലിയ തുകയായി മാറാം. ഒപ്പിടും മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Indemnity clauses can create huge liabilities. Always cap your risks.',
 cap_mg='Indemnity clause ശ്രദ്ധയോടെ വായിക്കുക. ഈ വീഡിയോ കാണൂ.')
