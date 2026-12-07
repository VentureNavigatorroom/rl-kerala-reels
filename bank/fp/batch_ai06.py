# fp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd043', 'early_revenue', 'A', 'rooftop', 'കസ്റ്റമർ വരുന്നുണ്ട്\nപക്ഷെ പണം കയ്യിൽ\nനിൽക്കുന്നില്ല', [('A', 'wide', 'ശ്യാമേ, സെയിൽസ് നടക്കുന്നുണ്ട്, പക്ഷെ മാസാവസാനം ശമ്പളം കൊടുക്കാൻ തികയുന്നില്ല.'), ('V', 'V', 'ആര്യേ, ക്യാഷ് ഫ്ലോ സ്റ്റേറ്റ്\u200cമെന്റ് നോക്കിയോ? പണം വരുന്നത് എപ്പോഴാണ്?'), ('A', 'A', 'ഇൻവോയ്സ് കൊടുക്കുന്നുണ്ട്, പക്ഷെ പണം വരാൻ വൈകുന്നു.'), ('V', 'wide', 'ലാഭം മാത്രം നോക്കിയാൽ പോരാ, പണം കയ്യിൽ വരുന്ന കണക്കും നോക്കണം.')],
 'ലാഭം വേറെ\nക്യാഷ് ഫ്ലോ വേറെ', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ബിസിനസ്സിൽ ലാഭം ഉണ്ടായാലും കയ്യിൽ പണം ഉണ്ടാവണം എന്നില്ല. ക്യാഷ് ഫ്ലോ കൃത്യമായി പ്ലാൻ ചെയ്തില്ലെങ്കിൽ ശമ്പളം കൊടുക്കാൻ പോലും ബുദ്ധിമുട്ടും. നിങ്ങളുടെ ബിസിനസ് പ്ലാനിൽ ഇത് ഉൾപ്പെടുത്തൂ.',
 cap_en="Profit doesn't always mean cash in hand. If you don't manage your cash flow, you might struggle even with sales. Include this in your business plan. Comment for info.",
 cap_mg='Business-il labham undayalum kayyil panam undavanam ennilla. Cash flow krithyamayi plan cheyyuka. Kooduthal ariyan comment cheyyoo.')

duo('fpd044', 'pre_revenue', 'B', 'home', 'വരുമാനം തുടങ്ങിയില്ല\nപിന്നെ എങ്ങനെ\nഫോർകാസ്റ്റ് ചെയ്യും?', [('A', 'wide', 'അരുണേ, പ്രൊഡക്റ്റ് റെഡി ആയിട്ടില്ല, അതിനു മുൻപേ കണക്കുകൾ ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, പ്രൈസ്, കസ്റ്റമർ എണ്ണം, മാർക്കറ്റിംഗ് ചെലവ് എന്നിവ വെച്ച് കണക്കാക്കാം.'), ('A', 'A', 'ഇതൊക്കെ വെറും ഊഹങ്ങൾ ആവില്ലേ ഇൻവെസ്റ്ററുടെ മുന്നിൽ?'), ('V', 'wide', 'മാർക്കറ്റ് പഠിച്ചുള്ള കണക്കുകൾ ആണെങ്കിൽ അവർ അത് സ്വീകരിക്കും.')],
 'പഠനം വേണം\nപിന്നെ കണക്കും', topics.CTAS['fp'][0], theme='faq',
 cap_ml='വരുമാനം തുടങ്ങുന്നതിന് മുൻപ് തന്നെ പ്രൊജക്ഷൻ തയ്യാറാക്കുന്നത് ബിസിനസ് പ്ലാനിങ്ങിന്റെ ഭാഗമാണ്. മാർക്കറ്റ് പഠനത്തിന്റെ അടിസ്ഥാനത്തിൽ വേണം ഈ നമ്പറുകൾ നൽകാൻ. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Creating projections before earning revenue is part of solid business planning. Base your numbers on market research to convince stakeholders. Comment to know more.',
 cap_mg='Varumanam thudangunnathinu munpe projection thayyarakkunnathu nallathanu. Market study-ye adisthanamakki nambarukal nalkuka. Comment cheyyu.')
