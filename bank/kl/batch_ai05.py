# kl: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd035', 'new_shop', 'B', 'rooftop', 'കട തുടങ്ങി 60 ദിവസം കഴിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, കട തുറന്നിട്ട് കുറച്ചുനാളായി, ഷോപ്സ് ആക്ട് എടുത്തിട്ടില്ല.'), ('V', 'V', 'ആര്യേ, എത്ര ദിവസത്തിനുള്ളിൽ എടുക്കണം?'), ('A', 'A', 'കട തുടങ്ങി 60 ദിവസത്തിനകം അപ്ലൈ ചെയ്യണം.'), ('V', 'wide', 'ഇനിയും വൈകിക്കാതെ ഇപ്പോൾ അപ്ലൈ ചെയ്യൂ.')],
 'കട തുടങ്ങി 60 നാൾ\n ഷോപ്സ് ആക്ട് ചെയ്യാം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='കേരളത്തിൽ കടയോ ബിസിനസോ തുടങ്ങി 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ അപേക്ഷ സമർപ്പിക്കേണ്ടതുണ്ട്. വൈകിയിട്ടുണ്ടെങ്കിൽ ഉടൻ തന്നെ അപേക്ഷിക്കുക. പുതിയ കട തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ.',
 cap_en="In Kerala, every shop and commercial establishment must register under the Shops Act within 60 days of starting. If you haven't registered yet, submit your application now. Send this to a friend who is starting a shop.",
 cap_mg='Kada thudangi 60 divasathinakam Shops Act registration edukkanam. Vaikiyaalum ippol apekshikkam. Pudiya kada thudangunna koottukaaranu idhu ayachu kodukku.')

duo('lct036', 'no_staff_shop', 'A', 'library', '3 കാര്യം: ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ', [('A', 'wide', 'അനൂപേ, കടയിൽ ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് വേണമെന്നു പറയുന്നത് ശരിയാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെ, ആരും ഇല്ലെങ്കിലും രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'തുടങ്ങി 60 ദിവസത്തിനകം തദ്ദേശ ലൈസൻസ് വെച്ച് അപ്ലൈ ചെയ്യണം.'), ('V', 'wide', 'വർഷം തോറും ഇത് പുതുക്കുകയും വേണം.')],
 'ആളില്ലെങ്കിലും വേണം\n ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ', topics.CTAS['kl'][0], theme='tip',
 cap_ml='ജീവനക്കാർ ആരും ഇല്ലെങ്കിലും കേരളത്തിലെ എല്ലാ കടകൾക്കും സ്ഥാപനങ്ങൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. തദ്ദേശ ലൈസൻസ് ലഭിച്ച് 60 ദിവസത്തിനകം ഓൺലൈനായി അപ്ലൈ ചെയ്യാം. എല്ലാ വർഷവും പുതുക്കാൻ ഓർക്കുക. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്കായി കൂടുതൽ വിവരങ്ങൾ ലഭിക്കാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Even with zero employees, every commercial establishment in Kerala must register under the Shops Act. Apply online using your local-body licence within 60 days and remember to renew it. Want to know more about registration rules?',
 cap_mg='Staff illenkilum Shops Act registration nirbandhaman. Kada thudangi 60 divasathinakam apply cheyyo. Sandheham ungenkil comment cheyyu.')

toon('lcx16', 'town_business', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'കട മറ്റൊരു സ്ഥലത്തേക്ക് മാറ്റിയോ?\nലൈസൻസ് മാറ്റേണ്ടേ?', [('A', 'അപ്പൂപ്പേ, ഞാൻ എന്റെ കട മറ്റൊരു മുറിയിലേക്ക് മാറ്റുകയാണ്.'), ('B', 'ബിനുവേ, പുതിയ സ്ഥലത്തേക്ക് മാറ്റുമ്പോൾ ലൈസൻസ് നടപടികൾ വീണ്ടും ചെയ്യണം.'), ('A', 'പഴയ സ്ഥലത്തെ ലൈസൻസ് പോരെ?'), ('B', 'പോരാ, ഏത് സ്ഥലത്താണോ കട പ്രവർത്തിക്കുന്നത് അവിടുത്തെ അനുമതി വേണം.')],
 {'title': 'സ്ഥലം മാറ്റം', 'rows': [('നടപടി', 'പുതിയ അനുമതി'), ('ശ്രദ്ധിക്കുക', 'സ്ഥലം മാറുമ്പോൾ'), ('നിയമം', 'പ്രാദേശിക അധികാരികൾ')], 'total': ('ആവശ്യം', 'പുതിയ ലൈസൻസ്')},
 ['പുതിയ സ്ഥലത്തിന് അനുമതി വാങ്ങുക', 'ലൈസൻസ് പുതുക്കി സൂക്ഷിക്കുക'],
 'കട മാറുമ്പോൾ രേഖകളും മാറ്റുക,\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['kl'][1], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=16, next='അടുത്ത എപ്പിസോഡിൽ പുതിയ വിശേഷങ്ങളുമായി!', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 16: കട മറ്റൊരു സ്ഥലത്തേക്ക് മാറ്റുമ്പോൾ ലൈസൻസ് മാറ്റേണ്ടതുണ്ടോ? പുതിയ സ്ഥലത്തിനായി അനുമതി വീണ്ടും നേടണം. നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ രേഖകൾ ശരിയാണോ? KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Binu's New Shop, episode 16: Need to change licence when shifting shop? Get new permission for the new location. Are your business documents correct? Comment KSMART.",
 cap_mg='Binuvinte Puthiya Kada, episode 16: Kada mattoru sthalathekku mattumbol licence marandundo? Puthiya sthalathinaayi anumathi vendam. Business documents sariyano? Comment KSMART.')

desk('lck001', 'new_shop', 'A', '60 ദിവസം കഴിഞ്ഞു,\nരജിസ്ട്രേഷൻ ചെയ്യണോ?', [('W', 'wide', 'സത്യം പറ, ഞാൻ കട തുറന്ന് 60 ദിവസം കഴിഞ്ഞു, രജിസ്ട്രേഷൻ വൈകിയോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ് എടുക്കണം.'), ('W', 'close', 'ഇത് നിർബന്ധമാണോ, ഓൺലൈൻ വഴി ചെയ്യാമോ?'), ('K', 'panel:docs', 'ജോബി പഞ്ചായത്ത് ലൈസൻസ് എടുത്തു, അതിന്റെ കോപ്പിയുമെടുത്തു.'), ('K', 'panel:office', 'അവൻ LCAS പോർട്ടലിൽ ഓൺലൈൻ വഴി കൃത്യമായി രജിസ്റ്റർ ചെയ്തു.'), ('W', 'think:calendar', 'രേഖകൾ നഷ്ടമായാൽ പിന്നെയും വൈകുമോ എന്ന് ഞാൻ ഭയപ്പെടുന്നു.'), ('K', 'panel:tick', 'തുടക്കത്തിൽ തന്നെ ലോക്കൽ ബോഡി ലൈസൻസ് കോപ്പി ചേർക്കണം.'), ('K', 'panel:clock', '60 ദിവസത്തിനകം അപേക്ഷിക്കുക, കാലാവധി കഴിയാൻ മുമ്പ് പുതുക്കുക.'), ('W', 'gag:papers', 'പേപ്പറുകൾ ചുറ്റി വീഴുമ്പോൾ ഞാൻ ആകെ പരിഭ്രാന്തനാകുന്നു!'), ('K', 'react:laugh', 'ശാന്തമായി ചെയ്യാം.\nഎല്ലാം കൃത്യമാക്കൂ.')],
 'കൃത്യമായ രീതിയിൽ,\nമുന്നോട്ട് പോകൂ.', topics.CTAS['kl'][0], example='ജോബി', theme='faq', opener='phone',
 cap_ml='ഷോപ്പ്സ് ആക്ട് രജിസ്ട്രേഷൻ 60 ദിവസത്തിനുള്ളിൽ. ലോക്കൽ ബോഡി ലൈസൻസ് ആദ്യം. LCAS പോർട്ടലിൽ ഓൺലൈൻ പുതുക്കൽ. എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Register under Shops Act within 60 days. Get local body licence first. Renew online via LCAS. Any other doubts?',
 cap_mg='ഷോപ്പ്സ് ആക്ട് രജിസ്ട്രേഷൻ 60 ദിവസത്തിൽ. ലൈസൻസ് എടുത്തു. LCAS-ൽ പുതുക്കൽ ചെയ്യൂ. കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?')

