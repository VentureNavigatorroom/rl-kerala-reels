# team: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd036', 'warning_process', 'A', 'library', 'സ്റ്റാഫിനെ പെട്ടെന്ന് പിരിച്ചുവിടാമോ?\nചട്ടങ്ങൾ അറിയാമോ?', [('A', 'wide', 'അനൂപേ, തെറ്റ് ചെയ്താൽ ഉടൻ പിരിച്ചുവിടാൻ പറ്റില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, കൃത്യമായ കാരണം കാണിക്കണം.'), ('A', 'A', 'അവർക്ക് വിശദീകരിക്കാൻ അവസരം കൊടുക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'കൃത്യമായ നടപടി\nവിവാദങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['team'][0], theme='crm',
 cap_ml='ജീവനക്കാരെ പെട്ടെന്ന് പിരിച്ചുവിടുമ്പോൾ കൃത്യമായ നടപടിക്രമങ്ങൾ പാലിക്കണം. പ്രശ്നം എന്താണെന്ന് കാണിച്ച് നോട്ടീസ് നൽകി വിശദീകരണം ചോദിക്കണം. രേഖകൾ സൂക്ഷിക്കുന്നത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.',
 cap_en='Terminating an employee requires a fair process. Explain the issue, give them a chance to respond, and document warnings. Proper process prevents future legal disputes.',
 cap_mg='ജീവനക്കാരെ പെട്ടെന്ന് പിരിച്ചുവിടുമ്പോൾ കൃത്യമായ നടപടിക്രമങ്ങൾ പാലിക്കണം. പ്രശ്നം എന്താണെന്ന് കാണിച്ച് നോട്ടീസ് നൽകി വിശദീകരണം ചോദിക്കണം. രേഖകൾ സൂക്ഷിക്കുന്നത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.')

duo('wxt038', 'hr_policy', 'A', 'office', '3 കാര്യം:\nഎച്ച്ആർ പോളിസി വേണം.', [('A', 'wide', 'രാഹുലേ, സ്ഥാപനത്തിൽ നിയമങ്ങൾ എഴുതി വെക്കണം.'), ('V', 'V', 'നേഹ, സമയവും ലീവും കൃത്യമായി വ്യക്തമാക്കണം.'), ('A', 'A', 'പെരുമാറ്റച്ചട്ടങ്ങളും ഡാറ്റ സുരക്ഷയും എഴുതുക.'), ('V', 'wide', 'എല്ലാവർക്കും ഇത് നൽകുന്നത് നല്ലതാണ്.')],
 'എഴുതിയ നിയമങ്ങൾ\nവ്യക്തത നൽകും', topics.CTAS['team'][0], theme='tip',
 cap_ml='ഓഫീസിൽ എഴുതി തയ്യാറാക്കിയ എച്ച്ആർ പോളിസി നിർബന്ധമാണ്. ജോലി സമയവും ലീവ് എടുക്കുന്ന രീതിയും ജീവനക്കാർക്ക് ആദ്യം തന്നെ നൽകുക. ഇത് സ്ഥാപനത്തിന്റെ കാര്യങ്ങൾ എളുപ്പമാക്കും.',
 cap_en='A written HR policy is essential for every business. Define work hours, leave rules, and conduct clearly. Share this document with everyone to avoid confusion.',
 cap_mg='ഓഫീസിൽ എഴുതി തയ്യാറാക്കിയ എച്ച്ആർ പോളിസി നിർബന്ധമാണ്. ജോലി സമയവും ലീവ് എടുക്കുന്ന രീതിയും ജീവനക്കാർക്ക് ആദ്യം തന്നെ നൽകുക. ഇത് സ്ഥാപനത്തിന്റെ കാര്യങ്ങൾ എളുപ്പമാക്കും.')

duo('wxd039', 'resignation', 'A', 'home', 'സ്റ്റാഫ് ജോലി വിട്ടുപോകുമ്പോൾ\nലാപ്ടോപ്പ് തിരികെ വാങ്ങണോ?', [('A', 'wide', 'അരുണേ, അവസാന ദിവസം എന്തൊക്കെ ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, കമ്പനിയുടെ ലാപ്ടോപ്പ് തിരികെ വാങ്ങണം.'), ('A', 'A', 'ഡാറ്റയും അക്കൗണ്ട് ആക്സസും ബ്ലോക്ക് ചെയ്യണം.'), ('V', 'wide', 'റിലീവിംഗ് ലെറ്റർ നൽകി യാത്ര പറയുക.')],
 'അവസാന ദിവസം\nഎല്ലാം തിരികെ വാങ്ങുക', topics.CTAS['team'][0], theme='crm',
 cap_ml='ജീവനക്കാരൻ ജോലി അവസാനിപ്പിക്കുന്ന ദിവസം തന്നെ ലാപ്ടോപ്പും കമ്പനി ഡാറ്റയും അക്കൗണ്ട് ആക്സസും തിരികെ വാങ്ങിയിരിക്കണം. സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് വളരെ പ്രധാനമാണ്. ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='On the last day, recover company laptops, data access, and account logins from the exiting employee. Security checks during exit are crucial for business safety.',
 cap_mg='ജീവനക്കാരൻ ജോലി അവസാനിപ്പിക്കുന്ന ദിവസം തന്നെ ലാപ്ടോപ്പും കമ്പനി ഡാറ്റയും അക്കൗണ്ട് ആക്സസും തിരികെ വാങ്ങിയിരിക്കണം. സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് വളരെ പ്രധാനമാണ്. ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?')
