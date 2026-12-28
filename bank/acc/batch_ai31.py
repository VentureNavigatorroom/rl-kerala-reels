# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd147', 'nil_filer', 'B', 'metro', 'ബിസിനസ് ഇല്ലെങ്കിലും\nGST റിട്ടേൺ ഫയൽ\nചെയ്യണോ?', [('A', 'wide', 'കിരണേ, ഈ മാസം ഒരു കച്ചവടവും നടന്നില്ല, അപ്പോ GST റിട്ടേൺ വേണ്ടല്ലോ?'), ('V', 'V', 'അഞ്ജലീ, സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി നൽകണം.'), ('A', 'A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ ലേറ്റ് ഫീ വരും, പോർട്ടൽ ബ്ലോക്ക് ആകാനും സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ബിസിനസ് നടന്നില്ലെങ്കിലും റിട്ടേൺ ഒഴിവാക്കരുത്.')],
 'ബിസിനസ് ഇല്ലെങ്കിലും\nറിട്ടേൺ മറക്കരുത്', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കച്ചവടം നടന്നില്ലെങ്കിലും GST റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് നൽകാതിരുന്നാൽ പിന്നീട് പിഴ വരാൻ കാരണമാകും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Even with no sales, filing GST returns is mandatory. Skipping it can lead to late fees and portal blocking. What are your doubts about this? Comment below and we will make a reel for the best questions.',
 cap_mg='Kachavadam nadannillengilum GST return nalkendathundu. Ithu nalkathirunnal pinnidu pizha varan karanamakum. Ningalkku ithil enthu samshayam aanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('acd150', 'freelancer_itr', 'B', 'beach', 'ഇൻകം ടാക്സ് നിയമം\nമാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'നിഖിലേ, പഴയ ഇൻകം ടാക്സ് നിയമത്തിലെ സെക്ഷനുകൾ നോക്കി കൺഫ്യൂഷൻ ആകുന്നു.'), ('V', 'V', 'ദിവ്യേ, ഏപ്രിൽ 2026 മുതൽ പുതിയ ഇൻകം ടാക്സ് ആക്ട് 2025 നിലവിൽ വന്നു.'), ('A', 'A', 'ഇനി ടാക്സ് ഇയർ എന്ന പേരിലാകും കണക്കുകൾ പറയുക.'), ('V', 'wide', 'പുതിയ നിയമത്തിലെ മാറ്റങ്ങൾ മനസ്സിലാക്കി ITR ഫയൽ ചെയ്യുക.')],
 'പുതിയ നിയമം\nപഠിച്ചു തുടങ്ങാം', topics.CTAS['acc'][0], theme='new',
 cap_ml='ഇൻകം ടാക്സ് നിയമത്തിൽ വലിയ മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്. പുതിയ ആക്ട് അനുസരിച്ചുള്ള മാറ്റങ്ങൾ നിങ്ങളുടെ ടാക്സ് പ്ലാനിംഗിനെ ബാധിച്ചേക്കാം. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Major changes have arrived in the Income Tax law. The new Act might impact your tax planning. Send this video to your friend.',
 cap_mg='Income tax niyamathil valiya maattangal vannittundu. Puthiya Act anusarichulla maattangal ningalude tax planningine badhichekkam. Ee video ningalude suhruthinu ayachu kodukku.')

duo('acd151', 'notice_holder', 'A', 'home', 'ITR വൈകിയാൽ\nഎത്രയാണ് പിഴ?', [('A', 'wide', 'അരുണേ, കഴിഞ്ഞ വർഷത്തെ ITR നൽകാൻ വൈകിപ്പോയി, വലിയ പിഴ വരുമോ?'), ('V', 'V', 'സ്നേഹേ, വരുമാനം 5 ലക്ഷം വരെയാണെങ്കിൽ 1,000 രൂപയാണ് ലേറ്റ് ഫീ.'), ('A', 'A', 'അതിന് മുകളിൽ വരുമാനം ഉണ്ടെങ്കിൽ 5,000 രൂപ വരെ പിഴ വരാം.'), ('V', 'wide', 'അവസാന തീയതിക്ക് മുമ്പ് ഫയൽ ചെയ്താൽ പിഴ ഒഴിവാക്കാം.')],
 'വൈകിയാൽ പിഴ\nനൽകേണ്ടി വരും', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ITR ഫയൽ ചെയ്യാൻ വൈകുന്നത് പോക്കറ്റിനെ ബാധിക്കും. വരുമാനത്തിന് അനുസരിച്ച് 1,000 അല്ലെങ്കിൽ 5,000 രൂപ പിഴ വരാം. ഐ.ടി.ആർ സംബന്ധിച്ച കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Delaying your ITR filing will cost you. Depending on income, late fees can be 1,000 or 5,000 rupees. Comment for more details on ITR.',
 cap_mg='ITR file cheyyan vaigunnathu pocketine badhikkum. Varumanathinu anusarichu 1,000 allenkil 5,000 roopa pizha varam. ITR sambandhicha kooduthal vivarangalkku comment cheyyu.')

duo('acd152', 'small_trader_acc', 'B', 'gym', 'ബില്ലുകൾ സൂക്ഷിച്ചില്ലെങ്കിൽ\nപിഴ കിട്ടുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, എല്ലാ ചെറിയ കച്ചവടത്തിന്റെ ബില്ലും സൂക്ഷിച്ചു വെക്കണോ?'), ('V', 'V', 'റിയാ, ഓരോ പണമിടപാടും അക്കൗണ്ട് ബുക്കിൽ കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('A', 'A', 'പരിശോധന വരുമ്പോൾ ബില്ലുകൾ ഇല്ലെങ്കിൽ അത് വലിയ ബാധ്യതയാകും.'), ('V', 'wide', 'കൃത്യമായ അക്കൗണ്ട്സ് ബിസിനസ് സുരക്ഷിതമാക്കും.')],
 'ഓരോ ബില്ലും\nപ്രധാനമാണ്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ബിസിനസ്സിലെ ഓരോ വരവ് ചിലവുകളും കൃത്യമായി രേഖപ്പെടുത്തേണ്ടത് അത്യാവശ്യമാണ്. രേഖകൾ ഇല്ലാതെ ബിസിനസ് ചെയ്യുന്നത് റിസ്ക് ആണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Recording every income and expense in business is essential. Running a business without proper records is risky. What doubts do you have about this? Comment below.',
 cap_mg='Businessile oro varavu chilavukalum krithyamayi rekhappeduthendathu athyavashyamannu. Rekhakal illathe business cheyyunnathu risk aanu. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')
