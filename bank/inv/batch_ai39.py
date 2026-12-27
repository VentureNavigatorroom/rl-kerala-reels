# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vt217', 'founder_raising', 'A', 'hospital', '3 കാര്യം: നിക്ഷേപം എടുക്കുമ്പോൾ ഈ\nരേഖകൾ വേണം', [('A', 'wide', 'ജോസഫേ, ആദ്യം ടേം ഷീറ്റിൽ ഒപ്പിടണം.'), ('V', 'V', 'ലക്ഷ്മീ, പിന്നീട് ഷെയർ സബ്സ്\u200cക്രിപ്ഷൻ കരാർ ഒപ്പിടണം.'), ('A', 'A', 'അവസാനം ഷെയർഹോൾഡേഴ്സ് കരാർ തയ്യാറാക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് രേഖകളും ബിസിനസിന് നിർബന്ധമാണ്.')],
 'നിക്ഷേപത്തിന് മൂന്ന്\nപ്രധാന രേഖകൾ', topics.CTAS['inv'][0], theme='tip',
 cap_ml='ബിസിനസിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ടേം ഷീറ്റ്, ഷെയർ സബ്സ്\u200cക്രിപ്ഷൻ അഗ്രിമെന്റ്, ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റ് എന്നിവ ഘട്ടം ഘട്ടമായി തയ്യാറാക്കണം. ഈ രേഖകൾ സുഹൃത്തുക്കൾക്കും ബന്ധുക്കൾക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en="When raising investment, you need a term sheet, share subscription agreement, and shareholders' agreement in proper sequence. Send this reel to a friend starting a business.",
 cap_mg='Investment edukkuvonam enkil term sheet, SSA, SHA enniva venam. ee reel business thudangunna frindinu send cheyyu.')

duo('vd218', 'family_money', 'B', 'beach', 'ഷെയർഹോൾഡേഴ്സ് കരാറിലെ അവകാശങ്ങൾ\nകമ്പനിയെ ബാധിക്കുമോ?', [('A', 'wide', 'നിഖിലേ, കരാറിൽ ഒപ്പിട്ടതുകൊണ്ട് മാത്രം എല്ലാ കാര്യങ്ങളും നടക്കുമോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല, ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ മാറ്റം വരുത്തിയാൽ മാത്രമേ കമ്പനിയെ ബാധിക്കൂ.'), ('A', 'A', 'അതുകൊണ്ട് നിയമങ്ങൾ മാറ്റിയെഴുതണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ കരാറിന് വിലയുണ്ടാകില്ല.')],
 'ആർട്ടിക്കിൾസ് മാറ്റിയാൽ\nമാത്രമേ ബാധിക്കൂ', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ പ്രധാന അവകാശങ്ങൾ കമ്പനിയെ നിയമപരമായി ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഭേദഗതി ചെയ്യണം. നിങ്ങളുടെ കമ്പനി രേഖകളിൽ ഈ മാറ്റങ്ങൾ വരുത്തിയിട്ടുണ്ടോ?',
 cap_en="Rights in the shareholders' agreement bind the company only if they are written into the Articles of Association by amending it. Have you updated your company documents?",
 cap_mg='SHA-le rights company-ye badhikkane enkil AoA-il amend cheyyanam. Ningalude company documents-il ithu cheythittundo?')

desk('vk012', 'angel', 'A', 'ഇക്വിറ്റി ഫണ്ട് എടുക്കാൻ\nഎൽ.എൽ.പി മതിയോ?', [('W', 'wide', 'ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ എൽ.എൽ.പി മതിയോ, സന്ധ്യ ഫണ്ട് നഷ്ടപ്പെടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം.'), ('W', 'close', 'എൽ.എൽ.പി-ക്ക് ഷെയർ കൊടുക്കാൻ പറ്റില്ലേ?'), ('K', 'panel:rejected', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ പറ്റൂ.'), ('K', 'panel:approved', 'അവൻ ഷെയർ ഇഷ്യു ചെയ്ത് ഫണ്ട് സുരക്ഷിതമായി സ്വീകരിച്ചു.'), ('W', 'think:idea', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ എൽ.എൽ.പി മതിയെന്ന് ഞാൻ കരുതി.'), ('K', 'panel:office', 'മറ്റ് ബിസിനസ്സ് ഘടനകൾക്ക് ഇക്വിറ്റി ഓഹരികൾ നൽകാൻ കഴിയില്ല.'), ('K', 'panel:scale', 'ഫണ്ട് വാങ്ങും മുൻപ് പ്രൈവറ്റ് ലിമിറ്റഡ് ആയി മാറ്റുക.'), ('W', 'gag:papers', 'നിയമങ്ങൾ നോക്കി എനിക്ക് തലവേദനയായി!'), ('K', 'react:laugh', 'ആദ്യം ബിസിനസ്സ് ഘടന മാറ്റൂ, എന്നിട്ട് ഫണ്ട് എടുക്കൂ.'), ('W', 'close', 'ശരി, ഞാൻ ഉടൻ മാറ്റങ്ങൾ വരുത്താം.')],
 'ഇക്വിറ്റി ഫണ്ടിനായി\nകമ്പനി വേണം.', topics.CTAS['inv'][1], example='സന്ധ്യ', theme='new', opener='docs',
 cap_ml='ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം. എൽ.എൽ.പി-ക്ക് ഷെയർ ഇഷ്യു ചെയ്യാൻ കഴിയില്ല.',
 cap_en='Only a private limited company can take equity investment. LLPs and partnerships cannot issue shares.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.')
