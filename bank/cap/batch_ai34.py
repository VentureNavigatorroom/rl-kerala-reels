# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd272', 'messy_shares', 'A', 'rooftop', 'എക്സൽ ഷീറ്റ് മാത്രമാണോ നിങ്ങളുടെ\nഷെയർ കണക്ക്?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾ എക്സൽ ഷീറ്റിലാണ് എല്ലാ ഷെയറും നോക്കുന്നത്.'), ('V', 'V', 'ആര്യേ, അത് മാത്രം പോരാ, കമ്പനിയുടെ സ്വന്തം രേഖകൾ വേണം.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ഷെയർ സർട്ടിഫിക്കറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും വേണം.')],
 'രേഖകൾ ഒന്നാക്കുക\nകണക്കുകൾ സൂക്ഷിക്കുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='എക്സൽ ഷീറ്റ് മാത്രം പോരാ, കമ്പനിയുടെ സ്വന്തം രജിസ്റ്ററും സർട്ടിഫിക്കറ്റുകളും വേണം.',
 cap_en="Excel sheets are not enough, you need the company's own register and certificates.",
 cap_mg='Excel sheet mathram pora, company-ude register-um certificates-um venam. CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ctd274', 'founder_split', 'B', 'home', 'വാക്കുകൊടുത്ത ഷെയർ രേഖകളിൽ ഇല്ലേ?', [('A', 'wide', 'അരുണേ, തുടക്കത്തിൽ സഹായിച്ചയാൾക്ക് ഷെയർ തരാമെന്ന് പറഞ്ഞു.'), ('V', 'V', 'സ്നേഹേ, അത് വെറും വാക്കായാൽ രേഖകളിൽ കാണില്ല.'), ('A', 'A', 'പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കി കൃത്യമായി അപ്പ്രൂവ് ചെയ്യണം.')],
 'വാക്കുകൾ രേഖയാക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='തുടക്കത്തിൽ സഹായിച്ചവർക്ക് നൽകിയ വാഗ്ദാനങ്ങൾ രേഖകളിൽ കൃത്യമായി ഉണ്ടാകണം.',
 cap_en='Promises made to early helpers must be properly recorded in documents.',
 cap_mg='Thudakkathil sahahaychavarkku nalkiya vagdanamgal രേഖകളിൽ undakanam. SHARES എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ctd275', 'pre_round', 'A', 'metro', 'പുതിയ റൗണ്ട് ഫണ്ടിങ് വരുമ്പോൾ ഷെയർ\nകുറയുമോ?', [('A', 'wide', 'കിരണേ, പുതിയ നിക്ഷേപകൻ വരുമ്പോൾ എന്റെ ശതമാനം കുറഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, അതിനെയാണ് ഡൈല്യൂഷൻ എന്ന് പറയുന്നത്.'), ('A', 'A', 'എല്ലാ ഫണ്ടിങ്ങിലും ഇത് സംഭവിക്കുമോ?'), ('V', 'wide', 'പുതിയ ഷെയറുകൾ ഇറക്കുമ്പോൾ പഴയവരുടെ ശതമാനം കുറയും.')],
 'കണക്കുകൾ അറിയുക\nമുന്നോട്ട് പോവുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ ഓഹരികൾ ഇറക്കുമ്പോൾ നിലവിലുള്ളവരുടെ ശതമാനം കുറയുന്നതിനെ ഡൈല്യൂഷൻ എന്ന് പറയുന്നു.',
 cap_en='Issuing new shares reduces the percentage of existing holders, known as dilution.',
 cap_mg='Puthiya shares irakkumbol nilavullavarude shathamanam kurayunnu. CAPTABLE എന്ന് കമന്റ് ചെയ്യൂ.')

