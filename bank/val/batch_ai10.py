# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd050', 'raising_round', 'B', 'office', 'നിക്ഷേപം എടുക്കുമ്പോൾ വാല്യുവേഷൻ\nനിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ കമ്പനിക്ക് മൂല്യനിർണ്ണയം വേണം.'), ('V', 'V', 'നേഹ, അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഡിസ്കൗണ്ടഡ് കാഷ് ഫ്ലോ രീതിയാണ് ഇതിനായി പ്രധാനമായും ഉപയോഗിക്കുന്നത്.'), ('V', 'wide', 'ശരിയായ കണക്കുകൾ ഇൻവെസ്റ്റർമാരെ ആകർഷിക്കാൻ സഹായിക്കും.')],
 'നിക്ഷേപത്തിന് മൂല്യനിർണ്ണയം\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='കമ്പനിയിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ മൂല്യനിർണ്ണയം വളരെ പ്രധാനമാണ്. ഇത് എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയൂ. മൂല്യനിർണ്ണയം എന്താണെന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Company valuation is crucial when raising funds from investors. Understand how the methods work for your business.',
 cap_mg='Nishepam edukkumbol valuation arinjirikkuka. Ithupole kooduthal vivarangalkkayi comment cheyyuka.')

duo('qvd053', 'nri_share_issue', 'B', 'metro', 'വിദേശത്തുനിന്നും നിക്ഷേപം വരുമ്പോൾ\nഫെയർ വാല്യു വേണോ?', [('A', 'wide', 'കിരണേ, പുറത്തുനിന്നുള്ള നിക്ഷേപകർ ഓഹരികൾ വാങ്ങുമ്പോൾ നിയമങ്ങൾ പാലിക്കണം.'), ('V', 'V', 'അഞ്ജലീ, ഏത് രീതിയാണ് ഇതിനായി ഉപയോഗിക്കുന്നത്?'), ('A', 'A', 'അംഗീകൃതമായ രീതിയിലൂടെയുള്ള ഫെയർ വാല്യു സർട്ടിഫിക്കറ്റ് വേണം.'), ('V', 'wide', 'ചട്ടങ്ങൾക്ക് വിധേയമായി മാത്രമേ ഓഹരികൾ നൽകാവൂ.')],
 'വിദേശ നിക്ഷേപത്തിന്\nവാല്യുവേഷൻ നിർബന്ധം', topics.CTAS['val'][0], theme='faq',
 cap_ml='വിദേശത്തുനിന്ന് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ കൃത്യമായ മൂല്യനിർണ്ണയ രേഖകൾ ആവശ്യമാണ്.',
 cap_en='Foreign investments into company shares require certified fair valuation according to established guidelines.',
 cap_mg='Videeshe nishabam varumbol fair value certificate eppozhum nalkuka.')

duo('qvt055', 'raising_round', 'B', 'office', '3 കാര്യം: നിക്ഷേപത്തിന് മുമ്പ്\nവാല്യുവേഷൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് രംഗത്ത് വളർച്ചയ്ക്ക് മുൻപ് മൂല്യനിർണ്ണയം ചെയ്യേണ്ടത് എപ്പോഴാണ്?'), ('V', 'V', 'നേഹ, ഇത് എന്ത് കാര്യത്തിനാണ് ഉപയോഗിക്കുന്നത്?'), ('A', 'A', 'ഓരോ ആവശ്യത്തിനും അതിന്റേതായ കണക്കുകളും രേഖകളും വേണം.'), ('V', 'wide', 'വളർച്ചയ്ക്കനുസരിച്ച് കണക്കുകൾ അപ്ഡേറ്റ് ചെയ്യാനും മറക്കരുത്.')],
 'മൂല്യനിർണ്ണയം എന്നത്\nകാലത്തിനനുസരിച്ച് മാറ്റുക', topics.CTAS['val'][0], theme='tip',
 cap_ml='ബിസിനസ് വളർച്ചയുടെ ഘട്ടങ്ങളിൽ മൂല്യനിർണ്ണയം എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ.',
 cap_en='Three key things to keep in mind while valuing your startup for growth and investment.',
 cap_mg='3 karyangal: Valuation cheyyumbol sradhikkendathaaya mukhyangal.')

duo('qvd056', 'raising_round', 'A', 'office', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് ഇത് അയച്ചുകൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ സംരംഭം തുടങ്ങുമ്പോൾ നിക്ഷേപത്തിനായി തയ്യാറെടുക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'നേഹ, ഇത് എങ്ങനെയാണ് മുന്നോട്ട് കൊണ്ടുപോകുന്നത്?'), ('A', 'A', 'കൃത്യമായ കണക്കുകളും പ്രൊജക്ഷനുകളും തയ്യാറാക്കുക.'), ('V', 'wide', 'ആദ്യം തന്നെ കൃത്യമായ വിവരങ്ങൾ ശേഖരിക്കുക.')],
 'നിക്ഷേപത്തിനായി കൂടെയുള്ള\nകൂട്ടുകാർക്ക് ഇത് അയക്കൂ', topics.CTAS['val'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരങ്ങൾ അയച്ചുകൊടുക്കൂ.',
 cap_en='Share this essential valuation guide with friends who are starting a new business.',
 cap_mg='Puthiya business thudangunna koottukarkku ithu ayachukodukku.')

