# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd050', 'community_first', 'B', 'office', 'ഫണ്ട് റൈസിംഗ് കൂട്ടുകാരന് അയക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ ബിസിനസ് തുടങ്ങാൻ സുഹൃത്ത് പണം അന്വേഷിക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇക്വിറ്റിയും ലോണും തമ്മിലുള്ള വ്യത്യാസം അറിയാമോ?'), ('A', 'A', 'ഫണ്ട് സ്വീകരിക്കും മുൻപ് സ്റ്റേജും ഡെക്കും തയ്യാറാക്കണം.'), ('V', 'wide', 'ആദ്യം ബൂട്ട്സ്ട്രാപ്പിംഗ് നോക്കി കൃത്യമായ പടി മുന്നോട്ട് വെക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['raise'][1], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ. ഫണ്ട് റെയ്സിംഗ് ഘട്ടങ്ങൾ കൃത്യമായി അറിയാൻ ഇത് സഹായിക്കും.',
 cap_en='Send this to your friend who is getting ready to start a business. This helps understand fundraising stages.',
 cap_mg='Business thudangan thayyaredukkunna ningalude suhruthinu ithu ayachu kodukku. Fund raising stages krithyamayi ariyan ithu sahayamakum.')

desk('rzk002', 'angel_round', 'A', 'ആദ്യ നിക്ഷേപകൻ\nഎന്ത് നോക്കും?', [('W', 'wide', 'ആദ്യമായി ഫണ്ട് ചോദിക്കുമ്പോൾ ദിവ്യ എന്ത് ചെയ്യും?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിക്ഷേപകർ ടീമിനെയാണ് നോക്കുന്നത്.'), ('W', 'close', 'നല്ലൊരു ഐഡിയ മാത്രം പോരേ?'), ('K', 'panel:team', 'ഒപ്പമുള്ള ടീം എത്രത്തോളം സ്ട്രോംഗ് ആണെന്ന് നോക്കും.'), ('K', 'panel:growth', 'വളർച്ച കാണിക്കാനുള്ള കൃത്യമായ പ്ലാൻ വേണം.'), ('W', 'think:search', 'എത്ര തുക ചോദിക്കണം എന്ന് എങ്ങനെ അറിയും?'), ('K', 'panel:scale', 'അടുത്ത മൈൽസ്റ്റോൺ എത്താൻ വേണ്ട തുക ചോദിക്കുക.'), ('K', 'panel:docs', 'ഡെക്കിലെ തുകയും കണക്കും ഒരേപോലെ ഇരിക്കണം.'), ('W', 'gag:shake', 'എല്ലാം പെട്ടെന്ന് ശരിയാക്കണം!'), ('K', 'wide', 'പതുക്കെ, പ്ലാൻ ചെയ്ത് മുന്നോട്ട് പോകൂ.'), ('W', 'close', 'ഇനി ഇൻവെസ്റ്ററെ കാണാൻ തയ്യാർ.')],
 'അടുത്ത ലക്ഷ്യത്തിന്\nകൃത്യമായ തുക ചോദിക്കൂ', topics.CTAS['raise'][1], example='ദിവ്യ', theme='faq', opener='bank',
 cap_ml='ആദ്യ നിക്ഷേപകരെ കാണുമ്പോൾ ഡെക്കിലെയും കണക്കിലെയും തുക ഒന്നായിരിക്കണം. അടുത്ത മൈൽസ്റ്റോണിന് വേണ്ട കൃത്യമായ തുക ചോദിക്കുക. നിങ്ങൾക്ക് എന്താണ് ചോദിക്കാനുള്ളത്?',
 cap_en='When pitching to angel investors, keep your numbers consistent across all decks. Raise strictly for your next milestone. What is your biggest funding doubt?',
 cap_mg='നിങ്ങൾക്ക് ഫണ്ട് റൈസിംഗിൽ എന്താണ് സംശയം?')

