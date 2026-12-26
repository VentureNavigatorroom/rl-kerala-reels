# contract: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd065', 'vendor_deal', 'A', 'home', 'സപ്ലയർ വൈകി\nനഷ്ടം നമ്മൾ വഹിക്കണോ?\nഉത്തരം കേൾക്കൂ', [('A', 'wide', 'അരുണേ, സപ്ലയർ സാധനം വൈകിപ്പിച്ചു. ഉൽപ്പാദനം നിന്നു. ഈ നഷ്ടം ആരാണ് വഹിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, നമ്മൾ തന്നേ? കാരണം കരാറിൽ എന്തെങ്കിലും ഉണ്ടോ?'), ('A', 'A', "കരാറിൽ 'ഡിലിവി ടൈം' ആയി ഏത് ദിവസം എന്ന് വ്യക്തമായി എഴുതിയിട്ടില്ലെങ്കിൽ, നേരിട്ട് നഷ്ടം ചോദിക്കാൻ കഴിയില്ല."), ('V', 'wide', 'കരാറിൽ സമയം വ്യക്തമാക്കിയില്ലെങ്കിൽ, വൈകാൻ സാധ്യത.')],
 'സമയം വ്യക്തമാക്കിയില്ല\nവൈകാൻ സാധ്യത', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയർ വൈകുമ്പോൾ, നഷ്ടം നേരിട്ട് ചോദിക്കാൻ കഴിയുന്നത് കരാറിൽ ഡിലിവറി ടൈം വ്യക്തമാക്കിയിട്ടുണ്ടെങ്കിൽ മാത്രം. സാധാരണക്കാർ ഈ കാര്യം മറക്കിക്കിടക്കുന്നു. നിങ്ങളുടെ വെൻഡർ കരാറിൽ ടൈംലൈൻ ഉണ്ടോ?',
 cap_en='When a supplier delays, you can only claim damages if the delivery timeline is clearly stated in the contract. Most people forget this detail. Does your vendor contract have a timeline?',
 cap_mg='Supplier vaikumpolo, damages neriid kutchodikkaan kazhikathu contract-ilu delivery timeline vyaakthamaakki ithuyonno ennil maathrom. Saadhaarnankaar ee kaaryam marakkidaakunnu. Ninguve vendor contract-ilu timeline undo?')

duo('kcd066', 'client_deal', 'B', 'rooftop', 'പകുതി പണി കഴിഞ്ഞു\nപണം തരാതെ ക്ലയന്റ് മുങ്ങിയോ?\nകാരണം എന്ത്', [('A', 'wide', 'ശ്യാമേ, പകുതി വർക്ക് കഴിഞ്ഞു. ക്ലയന്റ് ബാക്കി പണം തരുന്നില്ല. കോടതിയിൽ പോയാൽ സാക്ഷികൾ ആരും ഇല്ല.'), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ട്? ഞങ്ങൾ വാട്സാപ്പിൽ പറഞ്ഞിട്ടല്ലേ?'), ('A', 'A', "വാട്സാപ്പ് സന്ദേശങ്ങൾ സഹായകരമാണെങ്കിലും, എഴുതിയ കരാറല്ലാതെ 'സ്കോപ്പ് ഓഫ് വർക്ക്' തെളിയിക്കാൻ കഴിയില്ല."), ('V', 'wide', 'വാട്സാപ്പ് മതിയെന്ന ചിന്ത തെറ്റാണ്.')],
 'വാട്സാപ്പ് മതിയെന്ന\nചിന്ത തെറ്റ്', topics.CTAS['contract'][0], theme='new',
 cap_ml='വാട്സാപ്പ് ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചിട്ടുള്ളവർ ശ്രദ്ധിക്കൂ. വർക്കിന്റെ പരിധി (സ്കോപ്പ്) തെളിയിക്കാൻ വാട്സാപ്പ് മാത്രം പോരാ. എഴുതിയ കരാറാണ് ശക്തമായ തെളിവ്. നിങ്ങളുടെ ക്ലയന്റുമായുള്ള കരാർ എഴുതിയോ?',
 cap_en='Attention those who finalize deals on WhatsApp. Chat logs alone cannot prove the scope of work. A written contract is the stronger evidence. Have you drafted a contract with your client?',
 cap_mg='WhatsApp chaathil deal urupichittullavar shradhikkoo. Work-inde paridhi (scope) theliyaakkaan WhatsApp maaram poora. Ezhuthiya kaaraaram shaktamaaya theliv. Ningalle clientumaayuthu kaaraaram ezuthiyonno?')

duo('kcd067', 'unpaid_dues', 'A', 'metro', 'സ്റ്റാഫ് പോയി\nഅവരുടെ വർക്ക് ഉപയോഗിക്കുന്നു\nഇത്-legally ശരിയാണോ', [('A', 'wide', 'കിരണേ, ഒരു ഡിസൈനർ ജോലി വിട്ടു. അവർ ഉണ്ടാക്കിയ ലോഗോ ഞങ്ങൾ ഇപ്പോഴും ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അത് പറ്റുമോ? അവർക്കും അവകാശമുണ്ടാകില്ലേ?'), ('A', 'A', "ജോലി ചെയ്യുന്നതിനിടെ ഉണ്ടാക്കിയ വർക്കിന്റെ അവകാശം വ്യക്തമാക്കിയിരിക്കേണ്ടത് 'ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി' (IP) വ്യവസ്ഥയിലാണ്."), ('V', 'wide', 'IP വ്യവസ്ഥ ഇല്ലെങ്കിൽ, അവകാശം തർക്കമാകാം.')],
 'IP വ്യവസ്ഥ ഇല്ല\nഅവകാശം തർക്കം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ജോലി വിട്ട പോയവരുടെ ഉണ്ടാക്കിയ വർക്ക് ഉപയോഗിക്കുമ്പോൾ, അവകാശം (IP) വ്യക്തമാക്കിയിരിക്കണം. ഇല്ലെങ്കിൽ നടക്കാവുന്ന തർക്കം ഒഴിവാക്കാൻ കരാറിൽ IP വ്യവസ്ഥ ഉണ്ടാക്കുക. നിങ്ങളുടെ കരാറിൽ IP വ്യവസ്ഥ ഉണ്ടോ?',
 cap_en='When using work created by an ex-employee, you must clarify the ownership (IP). To avoid potential disputes, include an IP clause in your contract. Does your contract have an IP clause?',
 cap_mg='Job vitha poavarude undaakkiya work upayogikkumbol, ownership (IP) vyaakthamaakki irkenam. Ilinnil naadukaavunnu tharkam ozivaakkan contract-ilu IP vyavastha undaakkuka. Ningalle contract-ilu IP vyavastha undo?')
