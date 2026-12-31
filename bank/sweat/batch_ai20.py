# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd131', 'dev_for_equity', 'A', 'office', 'കോഡ് തന്ന ഡെവലപ്പർക്ക് ഷെയർ\nകൊടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, വെണ്ടർക്ക് പണത്തിന് പകരം ഷെയർ കൊടുക്കുന്നത് വലിയ തുകയാണ്.'), ('V', 'V', 'നേഹ, അപ്പോൾ ഇത് ഒരു വെസ്റ്റ്ഡ് രീതിയിൽ ആക്കണമോ?'), ('A', 'A', 'അതെ, വെസ്റ്റിംഗും ക്ലിഫും വെച്ചില്ലെങ്കിൽ പണി പാളും.'), ('V', 'wide', 'തരും മുമ്പ് ശരിയായ നിയമങ്ങൾ ഉറപ്പാക്കുക.')],
 'ഷെയർ നൽകുമ്പോൾ\nശ്രദ്ധ വേണം', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='വെണ്ടർക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to watch out for when giving shares to vendors.',
 cap_mg='Vendorukku shares kodukkumbol ശ്രദ്ധikkenda karyangal.')

duo('swt132', 'advisor_equity', 'B', 'library', '3 കാര്യം: അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കും\nമുമ്പ്', [('A', 'wide', 'അനൂപേ, അഡ്വൈസർക്ക് ആദ്യമേ വലിയ പങ്ക് കൊടുക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നീട് അവർ വഴിയിൽ വെച്ച് സഹായം നിർത്തുന്നു.'), ('A', 'A', 'ഇത് തടയാൻ വെസ്റ്റിംഗും ക്യാപും വെക്കണം.'), ('V', 'wide', 'സഹായം ഉള്ള കാലം മാത്രം ഷെയർ നൽകുക.')],
 'അഡ്വൈസർക്ക് നൽകും മുമ്പ്\nവ്യക്തത വേണം', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കും മുമ്പ് ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.',
 cap_en='Three things before giving equity to an advisor.',
 cap_mg='Advisorukku shares kodukkum munpu ശ്രദ്ധikkenda moonu karyangal.')

duo('swd133', 'tech_cofounder', 'A', 'classroom', 'ടെക് കോ-ഫൗണ്ടർ പാതിവഴിയിൽ പോയാൽ?', [('A', 'wide', 'ആദർശേ, തുടക്കത്തിൽ ഒപ്പമുണ്ടായിരുന്നയാൾ പെട്ടെന്ന് പോയി.'), ('V', 'V', 'നിമ്മീ, അപ്പോൾ കൈവശമുള്ള ഷെയർ എന്തുചെയ്യും?'), ('A', 'A', 'ക്ലിഫും വെസ്റ്റിംഗും ഉണ്ടെങ്കിൽ ഇത് പരിഹരിക്കാം.'), ('V', 'wide', 'പോയ ആളുടെ ഷെയർ തിരികെ എടുക്കാൻ വഴിയുണ്ട്.')],
 'പാതിവഴിയിൽ പോയാൽ\nവഴി കാണുക', topics.CTAS['sweat'][0], theme='new',
 cap_ml='കോ-ഫൗണ്ടർ പാതിവഴിയിൽ പോയാൽ ഷെയർ എന്ത് ചെയ്യും.',
 cap_en='What happens to shares if a co-founder leaves halfway.',
 cap_mg='Co-founder pathivazhiyil poyal shares enthu cheyyum.')

desk('swk005', 'agency_equity', 'A', 'പണി നിർത്തി പോയാൽ\nഷെയർ കിട്ടുമോ?', [('W', 'wide', 'അന്ന പാതിവഴിയിൽ പണി നിർത്തി പോയാൽ കൊടുത്ത ഷെയർ തിരികെ കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. വെസ്റ്റിംഗ് ഇല്ലെങ്കിൽ പോയ ആൾ വലിയ സ്റ്റേക്ക് കൈവശം വെക്കും.'), ('W', 'close', 'അത് കമ്പനിക്ക് വലിയ നഷ്ടമല്ലേ വരുത്തുക?'), ('K', 'wide', 'മൂന്ന് വർഷത്തെ ലോക്ക്-ഇൻ വെസ്റ്റിംഗ് അല്ലെന്ന് ഓർക്കുക.'), ('K', 'panel:scale', 'ക്ലിഫ് അല്ലെങ്കിൽ മൈൽസ്റ്റോൺ വെസ്റ്റിംഗ് വെക്കണം.'), ('W', 'think:docs', 'നല്ല ലീവർ, ചീത്ത ലീവർ വ്യവസ്ഥകൾ ഉണ്ടോ?'), ('K', 'panel:tick', 'അൺവെസ്റ്റഡ് ഷെയർ തിരികെ വാങ്ങാൻ ബൈ-ബാക്ക് വേണം.'), ('K', 'panel:shield', 'ഡെഡ് ഇക്വിറ്റി ഒഴിവാക്കാൻ ഈ വ്യവസ്ഥകൾ അത്യാവശ്യമാണ്.'), ('W', 'gag:papers', 'ഇതെല്ലാം കരാറിൽ എഴുതാൻ മറന്നു.'), ('K', 'wide', 'ഇപ്പോൾ തന്നെ പ്രൊട്ടക്റ്റീവ് ടേംസ് ചേർക്കുക.')],
 'വെസ്റ്റിംഗും\nബൈ-ബാക്കും', topics.CTAS['sweat'][1], example='അന്ന', theme='faq', opener='calendar',
 cap_ml='വെസ്റ്റിംഗും ക്ലിഫും ഇല്ലാതെ ഷെയർ നൽകിയാൽ വലിയ പ്രശ്നമാകും. ഡെഡ് ഇക്വിറ്റി ഒഴിവാക്കാൻ ബൈ-ബാക്ക് വ്യവസ്ഥകൾ വെക്കുക. DEVSHARE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Implement proper vesting and buy-back terms to avoid dead equity issues.',
 cap_mg='Vesting and buy-back in equity.')

