# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd062', 'tech_cofounder', 'B', 'metro', 'രണ്ട് വർഷം പണിതിട്ടും\nഗിറ്റ്ഹബ് ഐഡി ഡെവലപ്പറുടെ പേരിൽ', [('A', 'wide', 'കിരണേ, നമ്മുടെ സ്റ്റാർട്ടപ്പിന്റെ എല്ലാ കോഡും ഡെവലപ്പറുടെ സ്വന്തം പേഴ്സണൽ ഗിറ്റ്ഹബ്ബിലാണ്.'), ('V', 'V', 'അഞ്ജലീ, അതിനെന്താ കുഴപ്പം? അയാൾക്ക് നമ്മൾ ഷെയർ കൊടുക്കുന്നുണ്ടല്ലോ.'), ('A', 'A', 'കമ്പനിയുടെ പേരിൽ അക്കൗണ്ട് എടുത്ത് അതിലേക്ക് മാറ്റണം, അല്ലെങ്കിൽ പണി പാളും.'), ('V', 'wide', 'ഐപി കമ്പനിയുടേതായാലേ നാളെ ഇൻവെസ്റ്റേഴ്സ് വരുമ്പോൾ വാല്യൂ ഉണ്ടാവൂ.')],
 'അക്കൗണ്ടുകൾ എപ്പോഴും\nകമ്പനിയുടെ പേരിൽ വേണം', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന്റെ കോഡും ഡൊമെയ്നും ആരുടെ പേരിലാണ്? ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്തത് കൊണ്ട് മാത്രം ഐപി നിങ്ങളുടെ കമ്പനിയുടേതാകില്ല. എല്ലാ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെയാക്കാൻ ശ്രദ്ധിക്കുക.',
 cap_en="Is your startup's code and domain in the developer's personal name? Giving equity doesn't automatically assign IP to the company. Ensure all accounts are in the company's name.",
 cap_mg='Ningalude startup-inte code-um domain-um aaruude peril aanu? Developer-kku equity koduthathu kondu mathram IP company-yudethilla. Ella accounts-um company peril aakkan shradhikkuka.')

duo('swt065', 'advisor_equity', 'B', 'library', '3 കാര്യം:\nഅഡ്വൈസർക്ക് ഷെയർ നൽകുമ്പോൾ', [('A', 'wide', 'അനൂപേ, നമ്മളെ സഹായിക്കുന്ന മെന്റർക്ക് 5 ശതമാനം ഷെയർ നൽകാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അഡ്വൈസർ ഇക്വിറ്റിക്ക് ഒരു ക്യാപ്പ് വെക്കുന്നത് എപ്പോഴും നല്ലതാണ്.'), ('A', 'A', 'അവർ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ വെസ്റ്റ് ചെയ്യുന്ന രീതി വേണം.'), ('V', 'wide', 'കോൺഫിഡൻഷ്യാലിറ്റി കരാറും കൂടെ ഉണ്ടെന്ന് ഉറപ്പ് വരുത്തുക.')],
 'അഡ്വൈസർ ഷെയറിൽ\nലിമിറ്റ് വേണം', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഇവയാണ്. അവർ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ ലഭിക്കുന്ന രീതിയിൽ വെസ്റ്റിംഗ് ക്രമീകരിക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Here are 3 things to watch out for when giving advisor equity. Ensure vesting happens only while they are actively helping. Comment to know more.',
 cap_mg='Advisor-markku share nalkumbol shradhikkenda 3 karyangal ivayaanu. Avar sahayikkunna kalayalavil mathram share labhikkunna reethiyil vesting kramayikkuka. Kooduthal ariyaan comment cheyyoo.')

duo('swd067', 'tech_cofounder', 'A', 'gym', 'ഷെയർ കൊടുത്തു\nപക്ഷെ കോഡ് എവിടെ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഡെവലപ്പർക്ക് 20 ശതമാനം ഷെയർ കൊടുത്തു, പക്ഷെ അയാൾ കോഡ് തരുന്നില്ല.'), ('V', 'V', 'റിയാ, ഐപി അസൈൻമെന്റ് കരാർ നേരത്തെ ഒപ്പിട്ടിരുന്നില്ലേ?'), ('A', 'A', 'ഇല്ല, പണി കഴിഞ്ഞാൽ തരാം എന്നാണ് അയാൾ പറഞ്ഞിരിക്കുന്നത്.'), ('V', 'wide', 'പണി ചെയ്യുന്ന സമയത്ത് തന്നെ ഐപി കമ്പനിയുടേതാകുമെന്ന് കരാർ വേണം.')],
 'ഐപി അസൈൻമെന്റ്\nആദ്യം തന്നെ ചെയ്യണം', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ഷെയർ നൽകിയാലും കോഡ് കൈമാറാൻ ഡെവലപ്പർ മടിക്കുന്നുണ്ടോ? പണി തുടങ്ങുമ്പോൾ തന്നെ ഐപി അസൈൻമെന്റ് കരാർ നിർബന്ധമായും ചെയ്തിരിക്കണം. ഈ വീഡിയോ നിങ്ങളുടെ ബിസിനസ് പാർട്ണർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is the developer hesitating to hand over the code despite getting shares? An IP assignment agreement is mandatory from day one. Send this to your business partner.',
 cap_mg='Share nalkiyaalum code kaimaran developer madikkunnundo? Pani thudangumbol thanne IP assignment agreement nirbandhamayum cheythirikkanam. Ee video ningalude business partner-kku ayachu kodukkoo.')

toon('swx16', 'agency_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'ഏജൻസിക്ക് ഷെയർ\nനൽകാൻ പറ്റുമോ?', [('A', 'മരിയേ, ഏജൻസി പണത്തിന് പകരം ഷെയർ ചോദിക്കുന്നു.'), ('B', 'ഡെന്നിസേ, ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമം സമ്മതിക്കില്ല.'), ('A', 'പിന്നെ എങ്ങനെയാണ് ചെയ്യേണ്ടത്?'), ('B', 'വിലമതിച്ച ഷെയർ ഇഷ്യൂ അല്ലെങ്കിൽ ക്യാഷ് കൊടുക്കുക.')],
 {'title': 'ഏജൻസി ഷെയർ', 'rows': [('വഴി', 'വിലമതിച്ച ഷെയർ'), ('നിയമം', 'സ്വെറ്റ് ഇക്വിറ്റി ഇല്ല'), ('മാற்று', 'പണം നൽകുക')], 'total': ('രീതി', 'ശ്രദ്ധിക്കുക')},
 ['ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമം സമ്മതിക്കില്ല.', 'വിലമതിച്ച ഷെയർ ഇഷ്യൂ അല്ലെങ്കിൽ ക്യാഷ് കൊടുക്കുക.'],
 'ഏജൻസിക്ക് ഷെയർ നൽകുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['sweat'][0], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=16, next='അടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 16: ഏജൻസിക്ക് ഷെയർ നൽകുന്നതിലെ നിയമങ്ങൾ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത ഭാഗം നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Denniste Share Deal, episode 16: Rules of giving shares to an agency. What are your doubts? Comment below, and we will make a reel on good questions. Follow so you don't miss the next episode.",
 cap_mg='Denniste Share Deal, episode 16: Agency share rules. Comment nte doubts, nallathinu reel cheyyum. Follow cheyyu.')

