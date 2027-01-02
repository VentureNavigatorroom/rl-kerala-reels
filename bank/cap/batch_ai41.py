# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd304', 'messy_shares', 'B', 'library', 'ഓഹരി കൈമാറ്റം രേഖകളിൽ ഇല്ലേ?', [('A', 'wide', 'അനൂപേ, ഓഹരികൾ നൽകിയ വിവരം പലരും എഴുതി വെക്കാറില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പിന്നീട് വലിയ കുഴപ്പമാകാറില്ലേ?'), ('A', 'A', 'ROC ഫയലിംഗ് കൃത്യമായി നടത്തിയില്ലെങ്കിൽ പണികിട്ടും.'), ('V', 'wide', 'ഓരോ മാറ്റവും രജിസ്റ്ററിൽ ചേർക്കണം.')],
 'കണക്കുകൾ സൂക്ഷിക്കുക\nപിന്നീട് വിഷമിക്കേണ്ട', topics.CTAS['cap'][1], theme='faq',
 cap_ml='ഓഹരി കൈമാറ്റങ്ങൾ രേഖകളിൽ കൃത്യമായി ചേർക്കണം. നിയമപരമായ നടപടികൾ എന്തൊക്കെയാണെന്ന് അറിയുക. SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share transfers must be accurately recorded. Know the legal steps. Comment SHARES.',
 cap_mg='Share kaimatangal rekhaльil kuttamayi cherakkanam. Niyamaparamaaya nadapadiyariyuka. Comment SHARES.')

duo('ctd306', 'demat_due', 'A', 'home', 'നിക്ഷേപകർ രേഖകൾ പരിശോധിക്കുമ്പോൾ?', [('A', 'wide', 'അരുണേ, കണക്കുകളിൽ ചെറിയ വ്യത്യാസം വന്നാൽ പണിയാകും.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ രേഖകളും ഒരേപോലെ ഒത്തുപോകുമോ?'), ('A', 'A', 'രജിസ്റ്ററും ഫയലിംഗും തമ്മിൽ ഒത്തുപോകണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ വലിയ തടസങ്ങൾ വരും.')],
 'കണക്കുകൾ ഒപ്പിക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='നിക്ഷേപകർ രേഖകൾ പരിശോധിക്കുമ്പോൾ കണക്കുകൾ കൃത്യമായിരിക്കണം. SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When investors check records, numbers must match. Comment SHARES.',
 cap_mg='Investors rekha parishothikkumbol kanakukal kuttamayirikkanam. Comment SHARES.')

duo('ctd307', 'founder_split', 'B', 'metro', 'ഓഹരി ശതമാനം കുറഞ്ഞുപോയോ?', [('A', 'wide', 'കിരണേ, പുതിയ നിക്ഷേപം വരുമ്പോൾ പങ്ക് കുറയും.'), ('V', 'V', 'അഞ്ജലീ, ഇത് എല്ലാവർക്കും സംഭവിക്കുന്നതാണോ?'), ('A', 'A', 'ഓരോ പുതിയ റൗണ്ടിലും ശതമാനം മാറും.'), ('V', 'wide', 'മുൻകൂട്ടി കണക്കുകൂട്ടി മുന്നോട്ട് പോവുക.')],
 'കണക്ക് കൂട്ടുക\nതുടർന്ന് ചെയ്യുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപങ്ങൾ വരുമ്പോൾ ഓഹരി വിഹിതത്തിൽ വരുന്ന മാറ്റങ്ങൾ അറിയുക. ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know the changes in shareholding when new investments come. Comment CAPTABLE.',
 cap_mg='Puthiya nishedhangal varumbol share vihithathil varunna matangal ariyan. Comment CAPTABLE.')

desk('ctk012', 'demat_due', 'A', 'ഷെയറുകൾ ഡീമാറ്റിലാക്കാൻ വൈകിപ്പോയോ?', [('W', 'wide', 'ഷെയറുകൾ ഡീമാറ്റിലാക്കാൻ വൈകിപ്പോയോ എന്ന് ഭയമുണ്ടോ?'), ('K', 'react:mouth', 'ചെറിയ കമ്പനിയാണെങ്കിൽ ഇല്ല. പക്ഷേ മറ്റുള്ളവർക്ക് സമയം കഴിഞ്ഞു.'), ('W', 'close', 'പ്രൈവറ്റ് കമ്പനികൾക്ക് ഇത് നിർബന്ധമാണോ എന്ന് പറയൂ?'), ('K', 'panel:shield', 'ആരതി അവളുടെ ഓഹരികൾ ഡീമാറ്റ് ആയി തന്നെ സൂക്ഷിച്ചു.'), ('K', 'panel:office', 'പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഓഹരികൾ മുൻപേ മാറ്റി.'), ('W', 'think:clock', 'ചെറിയ കമ്പനികൾക്ക് ഇതിൽ ഇളവുണ്ടോ എന്ന് അറിയണം.'), ('K', 'panel:certificate', 'ചെറിയ കമ്പനികൾ ഈ ഡീമാറ്റ് ചട്ടത്തിൽ നിന്ന് ഒഴിവാണ്.'), ('K', 'panel:tick', 'പുതിയ ഓഹരികൾ നൽകുന്നതിന് മുൻപ് ഇത് ചെയ്തു.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കാനുണ്ടോ എന്ന് ഞാൻ ഞെട്ടി!'), ('K', 'wide', 'നിയമം അറിഞ്ഞ് കൃത്യമായി പ്രവർത്തിക്കുക എന്നതാണ് നല്ലത്.'), ('W', 'close', 'അപ്പോൾ ഞാൻ ഇത് ശരിയായി ചെയ്തോളാം!')],
 'ഡീമാറ്റ് ചട്ടങ്ങൾ,\nകൃത്യമായി പാലിക്കുക.', topics.CTAS['cap'][1], example='ആരതി', theme='faq', opener='notice',
 cap_ml='ചെറിയ കമ്പനികൾ ഒഴികെയുള്ള പ്രൈവറ്റ് കമ്പനികൾ ഓഹരികൾ ഡീമാറ്റ് ആയി നൽകണം; സമയപരിധി 30 ജൂൺ 2025 ആയിരുന്നു. പുതിയ ഓഹരികൾ നൽകുന്നതിന് മുൻപ് പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഓഹരികൾ ഡീമാറ്റ് ചെയ്യണം. നിങ്ങളുടെ കമ്പനി ഏത് വിഭാഗമാണ്?',
 cap_en="Private companies other than small companies must hold and transfer securities in demat form; the deadline was 30 June 2025. Promoters' and directors' holdings must be demat before a new issue, while small companies are exempt. Which category does your company fall in?",
 cap_mg='ചെറിയ കമ്പനികളല്ലാത്ത പ്രൈവറ്റ് കമ്പനികൾ ഓഹരികൾ ഡീമാറ്റ് ആയി സൂക്ഷിക്കണം; സമയപരിധി 30 ജൂൺ 2025 ആയിരുന്നു. നിങ്ങളുടെ കമ്പനി ഏത് വിഭാഗമാണ്?')

