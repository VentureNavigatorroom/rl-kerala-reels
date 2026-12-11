# jobsafe: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd019', 'fresher_offer', 'B', 'home', 'ഈ ശമ്പളത്തിൽ എത്ര തുക കയ്യിൽ കിട്ടും?', [('A', 'wide', 'അരുണേ, ഓഫർ ലെറ്ററിൽ വലിയ തുകയുണ്ട്. പക്ഷേ കയ്യിൽ കിട്ടുന്നത് കുറവാണ്.'), ('V', 'V', 'സ്നേഹേ, ശമ്പളം എങ്ങനെയാണ് ഭാഗിച്ചിരിക്കുന്നത് എന്ന് പരിശോധിച്ചോ?'), ('A', 'A', 'അലവൻസ് അൻപത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേതനത്തിൽ കൂടും.'), ('V', 'wide', 'ടേക്ക് ഹോം ശമ്പളവും പിഎഫ് വിഹിതവും കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ഓഫർ ലെറ്ററിലെ തുക വിഭജനം\nകൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ഓഫർ ലെറ്ററിൽ കാണുന്ന ആകെ തുകയും കയ്യിൽ കിട്ടുന്ന ശമ്പളവും തമ്മിൽ വ്യത്യാസം ഉണ്ടാകാം. അലവൻസുകൾ അൻപത് ശതമാനത്തിൽ കൂടിയാൽ അത് അടിസ്ഥാന വേതനത്തിന്റെ ഭാഗമായി കണക്കാക്കും. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Gross salary in an offer letter may differ from your take-home pay. Allowances above 50 percent of total pay are added back to wages for benefits. Drop a comment to check your offer.',
 cap_mg='Offer letter-il kaanunna thukayum kayyil kittunna salary-yum thammil vyathyaasam undaakaam. Allowances 50 percent-il koodiyaal athu wages-il koodum. doubts ungenkil comment cheyyoo.')

desk('jsk001', 'bond_clause', 'A', 'ട്രെയിനിംഗ് ബോണ്ട് തുക\nമുഴുവൻ കൊടുക്കണോ?', [('W', 'wide', 'ജോലി വിടുമ്പോൾ ബോണ്ട് തുക മുഴുവൻ കൊടുക്കണം എന്ന് പറയുന്നതിൽ സത്യമുണ്ടോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കമ്പനിക്ക് ഇതിനായി ചെലവായ യഥാർത്ഥ തുക മാത്രമേ വാങ്ങാൻ കഴിയൂ.'), ('W', 'close', 'അതായത് വെറുതെ വലിയൊരു തുക പിഴയായി കാണിക്കാൻ കഴിയില്ലേ?'), ('K', 'panel:docs', 'മാളവിക ജോലി മാറിയപ്പോൾ കമ്പനി ഒരു വലിയ സംഖ്യ ചോദിച്ചിരുന്നു.'), ('K', 'panel:approved', 'അവൾ ട്രെയിനിംഗിന്റെ ചെലവ് രേഖകൾ ആവശ്യപ്പെട്ടപ്പോൾ കാര്യങ്ങൾ വ്യക്തമായി.'), ('W', 'think:scale', 'അപ്പോൾ കമ്പനി ശരിക്കും ചെലവാക്കിയ പണം മാത്രമേ കൊടുക്കേണ്ടതുള്ളൂ?'), ('K', 'panel:shield', 'ട്രെയിനിംഗ് ബോണ്ട് എന്നത് ഒരു പിഴയോ ശിക്ഷയോ ആയി നൽകാൻ നിയമമില്ല.'), ('K', 'panel:notice', 'ന്യായമായ ചെലവുകൾക്ക് അപ്പുറമുള്ള വ്യവസ്ഥകൾ സാധാരണയായി നിലനിൽക്കില്ല.'), ('W', 'gag:shake', 'എനിക്ക് അറിയാതെ വെറുതെ പേടി തോന്നി പേപ്പറിൽ ഒപ്പിടേണ്ടി വന്നേനെ!'), ('K', 'wide', 'ജോലിയിൽ ചേരും മുമ്പ് ഓഫർ ലെറ്ററിലെ വ്യവസ്ഥകൾ വ്യക്തമായി വായിക്കണം.')],
 'വ്യവസ്ഥകൾ നോക്കി\nതീരുമാനമെടുക്കൂ', topics.CTAS['jobsafe'][0], example='മാളവിക', theme='faq', opener='docs',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ടുകൾ യഥാർത്ഥ പരിശീലന ചെലവുമായി ബന്ധപ്പെട്ടതായിരിക്കണം. വെറുതെ വലിയൊരു തുക പിഴയായി ചുമത്താൻ നിയമപരമായി കഴിയില്ല. നിങ്ങളുടെ ഓഫർ ലെറ്റർ പരിശോധിച്ചോ?',
 cap_en='Training bonds must reflect actual training costs rather than arbitrary penalties. Have you checked your job agreement clauses properly?',
 cap_mg='Training bonds thuka yathaartha chilavumaayi mathrame bandhapettathu aakaavoo. Ningalude offer letter vyakthamayi vaayicho?')
