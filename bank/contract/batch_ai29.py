# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd170', 'vendor_deal', 'B', 'library', 'വെൻഡറുമായുള്ള കരാറിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'അനൂപേ, സാധനങ്ങൾ നൽകേണ്ട തീയതി പലപ്പോഴും തെറ്റാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'വിലയും സമയവും കൃത്യമായി എഴുതി വെക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വ്യവസ്ഥകൾ ബിസിനസ് സുരക്ഷിതമാക്കും.')],
 'കൃത്യമായ വ്യവസ്ഥകൾ\nഅത്യാവശ്യമാണ്.', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെൻഡർ കരാറുകളിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം? അറിയാൻ VENDOR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What should be in vendor agreements? Comment VENDOR to know.',
 cap_mg='Vendor agreementsil enthellam sradhikkanam? Comment VENDOR.')

duo('kcd171', 'freelance_service', 'A', 'rooftop', 'വർക്ക് ചെയ്ത ശേഷം എക്സ്ട്രാ\nചോദിച്ചാലോ?', [('A', 'wide', 'ശ്യാമേ, ആദ്യ പറഞ്ഞ ജോലിയേക്കാൾ കൂടുതൽ വർക്ക് വരാം.'), ('V', 'V', 'ആര്യേ, ഇത് എങ്ങനെ പരിഹരിക്കും?'), ('A', 'A', 'സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതുക.'), ('V', 'wide', 'അധിക ജോലിക്കുള്ള വ്യവസ്ഥ കരാറിൽ വേണം.')],
 'സ്കോപ്പ് കൃത്യമായാൽ\nതർക്കങ്ങൾ കുറയും.', topics.CTAS['contract'][0], theme='new',
 cap_ml='ഫ്രീലാൻസ് വർക്കുകളിൽ എക്സ്ട്രാ ജോലികൾ എങ്ങനെ കൈകാര്യം ചെയ്യാം? CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to handle extra work in freelance projects? Comment CONTRACT.',
 cap_mg='Freelance workil extra jolikal engane handle cheyyam? Comment CONTRACT.')

duo('kcd172', 'staff_contract', 'A', 'office', 'സ്റ്റാഫ് കരാറിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുമായുള്ള കരാർ വളരെ പ്രധാനമാണ്.'), ('V', 'V', 'നേഹ, ഇതിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('A', 'A', 'ജോലിയുടെ ഉത്തരവാദിത്തങ്ങളും സമയവും എഴുതണം.'), ('V', 'wide', 'രഹസ്യസ്വഭാവമുള്ള കാര്യങ്ങളും ഉൾപ്പെടുത്തുക.')],
 'വ്യക്തമായ കരാർ\nതർക്കങ്ങൾ ഒഴിവാക്കും.', topics.CTAS['contract'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് കരാറുകൾ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important things in staff contracts. Comment CONTRACT.',
 cap_mg='Staff contract thararakkumbol sradhikkenda karyangal. Comment CONTRACT.')

duo('kct173', 'client_deal', 'B', 'metro', '3 കാര്യം: ബിസിനസ് കരാർ ഒപ്പിടും\nമുൻപ്', [('A', 'wide', 'കിരണേ, കരാറിൽ ഒപ്പിടും മുൻപ് മൂന്ന് കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'അഞ്ജലീ, അത് എന്തൊക്കെയാണ്?'), ('A', 'A', 'വിലയും സമയവും ആര് ഉത്തരവാദി എന്നതും നോക്കുക.'), ('V', 'wide', 'ചെറിയ അശ്രദ്ധ പോലും വലിയ പ്രശ്നമാകും.')],
 'ഓരോ വാക്കും\nശ്രദ്ധിച്ച് വായിക്കുക.', topics.CTAS['contract'][0], theme='tip',
 cap_ml='കരാർ ഒപ്പിടും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ. CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to check before signing any business contract. Comment CONTRACT.',
 cap_mg='Contract oppidum munpu ariyirikkenda 3 karyangal. Comment CONTRACT.')

duo('kcd174', 'vendor_deal', 'A', 'home', 'സപ്ലയർ സാധനം വൈകിപ്പിച്ചാൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'അരുണേ, കൃത്യസമയത്ത് സാധനങ്ങൾ കിട്ടിയില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, ഇത് ബിസിനസിനെ ബാധിക്കുമല്ലോ.'), ('A', 'A', 'ഡെലിവറി തീയതി കരാറിൽ കൃത്യമായി എഴുതുക.'), ('V', 'wide', 'കാലതാമസത്തിനുള്ള വ്യവസ്ഥകളും ചേർക്കണം.')],
 'സമയപരിധി പാലിക്കാൻ\nകരാർ സഹായിക്കും.', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സാധനങ്ങൾ വൈകി കിട്ടുമ്പോൾ എന്ത് ചെയ്യണം? ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do when suppliers delay delivery? Send this reel to a friend starting a business.',
 cap_mg='Sadhanam vaiki kittumbol enthu cheyyam? Send this reel to a friend starting a business.')

