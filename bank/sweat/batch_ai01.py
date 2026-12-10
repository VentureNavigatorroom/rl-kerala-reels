# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd025', 'tech_cofounder', 'A', 'home', 'ഷെയർ കൊടുത്തു\nപക്ഷെ അക്കൗണ്ടുകൾ ആരുടെ പേരിൽ?', [('A', 'wide', 'അരുണേ, കോ-ഫൗണ്ടർക്ക് 30 ശതമാനം ഷെയർ കൊടുത്തു, പുള്ളിയാണ് മൊത്തം കോഡിംഗും ചെയ്തത്.'), ('V', 'V', 'സ്നേഹേ, ശരി, പക്ഷെ ഗിറ്റ്ഹബ്ബ് അക്കൗണ്ടും ഡൊമൈനും ഒക്കെ കമ്പനിയുടെ പേരിൽ തന്നെയാണോ?'), ('A', 'A', 'അത് പുള്ളിയുടെ പേഴ്സണൽ ഐഡിയിലാണ്, ഷെയർ ഉണ്ടല്ലോ പിന്നെന്താ പ്രശ്നം?'), ('V', 'wide', 'നാളെ പുള്ളി പിണങ്ങിപ്പോയാൽ ഐപി കമ്പനിക്ക് കിട്ടില്ല, അക്കൗണ്ടുകൾ എപ്പോഴും കമ്പനി പേരിൽ വേണം.')],
 'അക്കൗണ്ടുകൾ എപ്പോഴും\nകമ്പനിയുടെ പേരിൽ തുടങ്ങുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ഷെയർ നൽകിയാലും ബിസിനസിന്റെ ഐപി അഥവാ ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി കമ്പനിയുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കണം. ഗിറ്റ്ഹബ്ബ്, ക്ലൗഡ് അക്കൗണ്ടുകൾ എന്നിവയുടെ അഡ്മിൻ ആക്സസ് ഫൗണ്ടർക്ക് ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ ടെക് അസറ്റുകൾ സുരക്ഷിതമാണോ?',
 cap_en="Even if you give equity, ensure all IP and accounts are in the company's name. The founder should have admin access to GitHub and cloud accounts. Are your tech assets secure?",
 cap_mg='Share nalkiyalum business-inte IP athava intellectual property company-yude peril thanneyannu urappakkanam. GitHub, cloud accounts ennivayude admin access founder-kku undayirikkanam. Ningalude tech assets safe aano?')

duo('swd026', 'left_halfway', 'A', 'beach', 'മൂന്ന് മാസം പണിതിട്ട്\nപകുതി ഷെയറും കൊണ്ട് പോയി', [('A', 'wide', 'നിഖിലേ, എന്റെ ടെക് പാർട്ണർ മൂന്ന് മാസം കഴിഞ്ഞ് പണി നിർത്തിപ്പോയി, ഇപ്പോൾ പകുതി ഷെയർ അവന്റെ കയ്യിലാണ്.'), ('V', 'V', 'ദിവ്യേ, നിങ്ങൾ അഗ്രിമെന്റിൽ വെസ്റ്റിംഗ് ക്ലിഫ് ഒന്നും വെച്ചിരുന്നില്ലേ?'), ('A', 'A', 'ഇല്ല, പണി തുടങ്ങിയപ്പോൾ തന്നെ ഷെയർ കൊടുത്തു, ഇപ്പോൾ ഇൻവെസ്റ്റേഴ്സ് വരാൻ പേടിക്കുന്നു.'), ('V', 'wide', 'ക്ലിഫ് പിരീഡ് ഉണ്ടെങ്കിൽ നിശ്ചിത കാലം തികയ്ക്കാത്തവർക്ക് ഷെയർ കിട്ടില്ലായിരുന്നു, ഇതിനെ ഡെഡ് ഇക്വിറ്റി എന്ന് പറയും.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='തുടക്കത്തിലേ വലിയൊരു ശതമാനം ഷെയർ നൽകുന്നത് വലിയ റിസ്കാണ്. വെസ്റ്റിംഗ് ക്ലിഫ് വെച്ചാൽ ഒരു നിശ്ചിത കാലം ജോലി ചെയ്തവർക്ക് മാത്രമേ ഷെയർ ലഭിക്കൂ. നിങ്ങളുടെ പാർട്ണർഷിപ്പ് അഗ്രിമെന്റിൽ വെസ്റ്റിംഗ് ഉണ്ടോ?',
 cap_en='Giving a large equity stake upfront is risky. A vesting cliff ensures shares are earned only after a specific period. Does your partnership agreement include vesting?',
 cap_mg='Thudakkathile valiya oru shathamaanam share nalkunnath valiya risk-aanu. Vesting cliff vechaal oru nishchitha kaalam joli cheythavarkku mathrame share labhikkoo. Ningalude partnership agreement-il vesting undo?')

duo('swd027', 'dev_for_equity', 'A', 'metro', 'പൈസക്ക് പകരം ഷെയർ\nഏറ്റവും വിലകൂടിയ വഴി?', [('A', 'wide', 'കിരണേ, ഡെവലപ്പർക്ക് ശമ്പളം കൊടുക്കാൻ പണമില്ല, അതുകൊണ്ട് 20 ശതമാനം ഷെയർ കൊടുക്കാം എന്ന് വെച്ചു.'), ('V', 'V', 'അഞ്ജലീ, സൂക്ഷിക്കണം, ഭാവിയിൽ കോടികൾ വിലയുള്ള കമ്പനിയുടെ വലിയൊരു ഭാഗമാണ് നിങ്ങൾ ഇപ്പോൾ നൽകുന്നത്.'), ('A', 'A', 'വേറെ വഴിയില്ലല്ലോ, പണി നടക്കണ്ടേ?'), ('V', 'wide', 'കാഷ് പ്ലസ് സ്മോൾ സ്റ്റേക്ക് അല്ലെങ്കിൽ ഒരു ഫാന്റം ഇക്വിറ്റി മോഡൽ ആലോചിക്കാവുന്നതാണ്.')],
 'ഷെയർ നൽകുന്നത്\nആലോചിച്ച് മാത്രം', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ബിസിനസിന്റെ തുടക്കത്തിൽ പണത്തിന് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും വലിയ ചിലവുള്ള കാര്യമാണ്. കമ്പനി വളരുമ്പോൾ ഈ ചെറിയ ശതമാനത്തിന് വലിയ മൂല്യം വരും. ഷെയർ നൽകുന്നതിന് മുൻപ് മറ്റ് ഓപ്ഷനുകൾ പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='Giving equity instead of cash is often the most expensive way to pay in the long run. As the company grows, that small percentage becomes very valuable. Have you explored other options before giving equity?',
 cap_mg='Business-inte thudakkathil panathinu pakaram share nalkunnath pala-ppozhum valiya chilavulla karyamanu. Company valarumbol ee cheriya shathamaanathinu valiya moolyam varum. Share nalkunnathinu munpu matte options parishodichittundo?')

duo('swd028', 'advisor_equity', 'A', 'rooftop', 'അഡ്വൈസർക്ക് ഷെയർ\nകൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, ഒരു മെന്റർ ഹെൽപ്പ് ചെയ്യുന്നുണ്ട്, പുള്ളിക്ക് 5 ശതമാനം ഷെയർ കൊടുക്കാം എന്ന് പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, അഡ്വൈസർ ഇക്വിറ്റിക്ക് എപ്പോഴും ഒരു ക്യാപ് വെക്കണം, കൂടാതെ അവർ കൂടെയുള്ളപ്പോൾ മാത്രം വെസ്റ്റ് ചെയ്യുന്ന രീതി വേണം.'), ('A', 'A', 'അതായത് പുള്ളി ഹെൽപ്പ് ചെയ്യുന്നത് നിർത്തിയാൽ ഷെയർ കിട്ടില്ലേ?'), ('V', 'wide', 'അതെ, മൈൽസ്റ്റോൺ വെസ്റ്റിംഗ് വെച്ചാൽ കൃത്യമായ റിസൾട്ട് കിട്ടുമ്പോൾ മാത്രം ഷെയർ നൽകിയാൽ മതി.')],
 'അഡ്വൈസർക്ക് നൽകുന്ന ഷെയറിന്\nപരിധി വെക്കുക', topics.CTAS['sweat'][0], theme='new',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുന്നത് നല്ലതാണ്, പക്ഷെ അതിന് കൃത്യമായ പരിധിയും നിബന്ധനകളും വേണം. അവർ ബിസിനസിനെ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ ലഭിക്കുന്ന രീതിയിൽ വെസ്റ്റിംഗ് ക്രമീകരിക്കാം. നിങ്ങളുടെ അഡ്വൈസർ അഗ്രിമെന്റ് കൃത്യമാണോ?',
 cap_en='Giving shares to advisors is good, but it needs limits and conditions. Arrange vesting so they earn shares only while they are actively helping. Is your advisor agreement legally clear?',
 cap_mg='Advisor-markku share nalkunnath nallathanu, pakshe athinu krithyamaya paridhiyum nibandhanakalum venam. Avar business-ine sahayikkunna kalayalavil mathram share labhikkunna reethiyil vesting kramageerikkam. Ningalude advisor agreement krithyamano?')

duo('swd029', 'agency_equity', 'B', 'library', 'ഷെയർ കിട്ടിയാൽ\nടാക്സ് അടയ്ക്കണോ?', [('A', 'wide', 'അനൂപേ, പൈസ വാങ്ങാതെ പണിക്ക് പകരം ഷെയർ കിട്ടിയാൽ ടാക്സ് കൊടുക്കണ്ടല്ലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, തെറ്റാണ്, ഷെയർ കിട്ടുന്ന വ്യക്തിക്കോ ഏജൻസിക്കോ അത് വരുമാനമായി കണക്കാക്കി ടാക്സ് വരാം.'), ('A', 'A', 'അപ്പോൾ ഏഞ്ചൽ ടാക്സ് പോയി എന്ന് കേട്ടതോ?'), ('V', 'wide', 'ഏഞ്ചൽ ടാക്സ് പോയി, പക്ഷെ ഷെയർ കിട്ടുന്ന ആളുടെ ഇൻകം ടാക്സ് ബാധ്യത നിലനിൽക്കുന്നുണ്ട്.')],
 'ഷെയർ കൈമാറുമ്പോൾ\nടാക്സ് ശ്രദ്ധിക്കുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='ഷെയർ ലഭിക്കുന്നത് ഒരു നേട്ടമാണെങ്കിലും അതിന്മേൽ ടാക്സ് ബാധ്യത വരാം. ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കപ്പെട്ടെങ്കിലും സ്വീകരിക്കുന്ന ആളുടെ വരുമാനമായി ഇത് കണക്കാക്കപ്പെടാം. ഈ വിവരം നിങ്ങളുടെ പാർട്ണർക്ക് അറിയാമോ? ഈ വീഡിയോ ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Receiving shares can trigger tax liabilities. Even though Angel Tax is gone, it can still be treated as income for the receiver. Does your partner know this? Send this to a friend.',
 cap_mg='Share labhikkunnath oru nethamanengilum athinmel tax badhyatha varaam. Angel tax ozhivakkappettengilum sweekarikkunna aalude varumanamayi ithu kanakkakkappedaam. Ee vivaram ningalude partner-kku ariyamoo? Ee video oru suhruthinu ayachu kodukkoo.')

duo('swt030', 'tech_cofounder', 'B', 'gym', '3 കാര്യം:\nഷെയർ നൽകും മുമ്പ്', [('A', 'wide', 'ജസ്റ്റിനേ, പാർട്ണർക്ക് ഷെയർ കൊടുക്കും മുമ്പ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, ഒന്ന് വെസ്റ്റിംഗ് പീരിയഡ് വെക്കുക, രണ്ട് എല്ലാ ഐപിയും കമ്പനിക്ക് അസൈൻ ചെയ്യുക.'), ('A', 'A', 'മൂന്നാമത്തേത് ബാഡ് ലീവർ ക്ലോസ് വെക്കുക എന്നതാണ്.'), ('V', 'wide', 'ഇത് ചെയ്താൽ ഒരാൾ പകുതിക്ക് വെച്ച് പോയാലും കമ്പനിയുടെ ഷെയർ സുരക്ഷിതമായിരിക്കും.')],
 'ഷെയർ നൽകും മുമ്പ്\nഅഗ്രിമെന്റ് നിർബന്ധം', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='ഷെയർ നൽകുന്നതിന് മുൻപ് കൃത്യമായ പാർട്ണർഷിപ്പ് അഗ്രിമെന്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. വെസ്റ്റിംഗ്, ഐപി അസൈൻമെന്റ്, എക്സിറ്റ് ക്ലോസുകൾ എന്നിവ ഇതിൽ ഉൾപ്പെടുത്തണം. നിങ്ങളുടെ കമ്പനിയിൽ ഈ നിബന്ധനകൾ ഉണ്ടോ?',
 cap_en='Ensure a proper partnership agreement before giving shares. Include vesting, IP assignment, and exit clauses. Does your company have these terms in place?',
 cap_mg='Share nalkunnathinu munpu krithyamaya partnership agreement undennu urappakkuka. Vesting, IP assignment, exit clauses enniva ithil ulppeduthanam. Ningalude company-yil ee nibandhanakal undo?')

toon('swx09', 'agency_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി\nനൽകാൻ പറ്റുമോ?', [('A', 'അമ്മൂമ്മേ, ആപ്പ് ഉണ്ടാക്കിയ ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി കൊടുത്താലോ എന്ന് ചോദിക്കുന്നു.'), ('B', 'ഡെന്നിസേ, സ്വെറ്റ് ഇക്വിറ്റി കമ്പനിയുടെ എംപ്ലോയീസിനും ഡയറക്ടർമാർക്കും മാത്രമുള്ളതാണ്.'), ('A', 'അപ്പോൾ പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് ഈ വഴി നിയമപരമായി കിട്ടില്ലെന്നാണോ?'), ('B', 'അതെ, അവർക്ക് വാല്യൂഡ് ഷെയർ ഇഷ്യൂ, ക്യാഷ് പ്ലസ് ചെറിയ സ്റ്റേക്ക് അല്ലെങ്കിൽ കൺവേർട്ടബിൾ രീതികൾ നോക്കാം.')],
 {'title': 'ഏജൻസിക്ക് ഷെയർ നൽകാൻ', 'rows': [('നിയമം', 'എംപ്ലോയീസിന് മാത്രം'), ('മാർഗ്ഗം', 'വാല്യൂഡ് ഷെയർ ഇഷ്യൂ'), ('മറ്റ് വഴികൾ', 'കൺവേർട്ടബിൾ രീതികൾ')], 'total': ('ശ്രദ്ധിക്കുക', 'നിയമങ്ങൾ പാലിക്കുക')},
 ['സ്വെറ്റ് ഇക്വിറ്റി എംപ്ലോയീസിനും ഡയറക്ടർമാർക്കും മാത്രം.', 'ഏജൻസികൾക്ക് മറ്റ് നിയമപരമായ വഴികൾ നോക്കുക.'],
 'നിയമങ്ങൾ അറിഞ്ഞ് മാത്രം\nവഴികൾ തിരഞ്ഞെടുക്കുക.', topics.CTAS['sweat'][1], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=9, next='ടാക്സ് നിയമങ്ങൾ ഓർക്കുക', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 9: ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ പറ്റുമോ എന്ന സംശയം പലർക്കുമുണ്ട്. നിയമപരമായി ഇത് എംപ്ലോയീസിന് മാത്രമാണ്. ഏജൻസികൾക്ക് മറ്റ് വഴികൾ നോക്കാം. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Deninsinte Share Deal, episode 9: Can you give sweat equity to an agency? Learn the legal rules for outside agencies. Follow so you don't miss the next episode!",
 cap_mg='Deninsinte Share Deal, episode 9: Agencykku sweat equity kodukkan pattumo? Legal vishayangal ariyan follow cheyyoo!')

toon('swx10', 'advisor_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'അഡ്വൈസർക്ക് ഷെയർ നൽകിയാൽ\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'അമ്മൂമ്മേ, അഡ്വൈസർക്ക് കമ്പനിയിൽ ചെറിയൊരു ഷെയർ കൊടുത്തോട്ടെ?'), ('B', 'ഡെന്നിസേ, അഡ്വൈസർ ഇക്വിറ്റിക്ക് ഒരു കാപ്പ് വേണം, അവർ സഹായിക്കുന്ന കാലത്ത് മാത്രം അത് വെസ്റ്റ് ചെയ്യണം.'), ('A', 'മനസ്സിലായി, അവർ സഹായിക്കുന്നത് നിർത്തിയാലോ?'), ('B', 'അതുകൊണ്ട് വെസ്റ്റിംഗ് നിബന്ധനകളും ബൈ-ബാക്ക് വ്യവസ്ഥകളും കൃത്യമായി വെക്കണം.')],
 {'title': 'അഡ്വൈസർ ഇക്വിറ്റി', 'rows': [('പരിധി', 'കാപ്പ് വെക്കുക'), ('ഉപാധി', 'സഹായം ഉള്ളപ്പോൾ മാത്രം'), ('സുരക്ഷ', 'ബൈ-ബാക്ക് വ്യവസ്ഥ')], 'total': ('നിയമം', 'കൃത്യമായ കരാർ')},
 ['അഡ്വൈസർ ഇക്വിറ്റിക്ക് കാപ്പ് ഉണ്ടാകണം.', 'സഹായം ഇല്ലാത്തപ്പോൾ ഷെയർ തിരികെ കിട്ടാൻ വ്യവസ്ഥ വേണം.'],
 'കൃത്യമായ കരാറുകൾ വഴി\nകമ്പനി സുരക്ഷിതമാക്കുക.', topics.CTAS['sweat'][0], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=10, next='അടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 10: അഡ്വൈസർക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കാപ്പും വെസ്റ്റിംഗും വളരെ പ്രധാനം. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Deninsinte Share Deal, episode 10: What to keep in mind when giving advisor equity. Caps and vesting are crucial. Follow so you don't miss the next episode!",
 cap_mg='Deninsinte Share Deal, episode 10: Advisor equity nalkumbol sradhikkenda karyangal. Follow cheyyoo!')

desk('swk001', 'dev_for_equity', 'A', 'ഡെവ് 6 മാസം പോയി. ഷെയർ അവന്റെ കയ്യിൽ', [('W', 'wide', 'സത്യം പറ, ഡെവ് 6 മാസം കഴിഞ്ഞു പോയി. ഷെയർ അവന്റെ കയ്യിൽ തന്നേ ഉണ്ടോ?'), ('K', 'react:shock', "ഞാൻ പറഞ്ഞോളൂ. അത് 'ഡെഡ് ഇക്വിറ്റി' ആയി മാറും. ഇൻവെസ്റ്റർ മടിക്കും."), ('W', 'close', 'ലോക്ക് ഇൻ 3 വർഷം ഉണ്ടായിരുന്നു. അത് വെസ്റ്റിംഗ് അല്ലല്ലോ.'), ('K', 'panel:warning', 'അതാണ് തിരുത്തൽ. വിദ്യ അവൻ്റ കോൺട്രാക്റ്റിൽ വെസ്റ്റിംഗ് ക്ലിഫ് വെച്ചു.'), ('K', 'panel:cross', 'MVP കഴിഞ്ഞല്ലാതെ ശേഷം ഷെയർ ലോക്ക്. പോയാൽ ബുയ് ബാക്ക്.'), ('W', 'think:scale', 'അപ്പോൾ അവൾ പോയപ്പോൾ ഷെയർ കയ്യിൽ നിന്ന് പോയി?'), ('K', 'panel:tick', 'അതെ. പോയവരെ പങ്കാളികളാക്കരുത്. കമ്പനിയുടെ വളർച്ചയ്ക്ക് അത് തടസ്സം.'), ('W', 'gag:papers', 'അപ്പോൾ എന്റെ കയ്യിലുള്ളവരെ എങ്ങനെ കൈകാര്യം ചെയ്യും?'), ('K', 'react:laugh', 'പഴയ കോൺട്രാക്റ്റുകൾ ഇപ്പോൾതന്നെ പരിശോധിക്കൂ. മറ്റുള്ളവർ വരും മുമ്പ്.')],
 'ലോക്ക് ഇൻ വെസ്റ്റിംഗ് അല്ല.\nപോയവർ ഷെയർ വേണ്ട.', topics.CTAS['sweat'][0], example='വിദ്യ', theme='new', opener='split',
 cap_ml='സ്വെറ്റ് ഇക്വിറ്റിയിൽ വെസ്റ്റിംഗ് ക്ലിഫ് നിർണായകം. ലോക്ക് ഇൻ മാത്രം മതിയല്ല. പോയവർ ഷെയർ കയ്യിൽ നിൽക്കുന്നത് ഇൻവെസ്റ്റർമാരെ ഭയമുളവാക്കും.',
 cap_en='Vesting is not lock-in. Dead equity from leavers scares investors away. Review your contracts now.',
 cap_mg='സ്വെറ്റ് ഇക്വിറ്റി നൽകുമ്പോൾ വെസ്റ്റിംഗ് ക്ലോസ് പാലിക്കേണ്ടത് ഏത് തരം ബിസിനസും?')

desk('swk002', 'tech_cofounder', 'A', 'ഫുൾ ടൈം അല്ല.\nഷെയർ കൊടുക്കണോ?', [('W', 'wide', 'സത്യം പറ, കോ-ഫൗണ്ടർ ഫുൾ ടൈം അല്ല. വൈകിട്ടം മാത്രം വരും. ഷെയർ കൊടുക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. അത് വെൻഡറുടെ ശ്രമം. സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാരന് മാത്രം.'), ('W', 'close', 'പക്ഷേ അദ്ദേഹം കോഡ് എഴുതും. എന്ത് ചെയ്യും?'), ('K', 'panel:handshake', "മഞ്ജു അവൻ്റ കോൺട്രാക്റ്റിൽ 'ഫാന്റം ഇക്വിറ്റി' വെച്ചു. ഷെയർ അല്ല."), ('K', 'wide', 'ലാഭത്തിൽ നിന്ന് പങ്ക്. ഷെയർ ടേബിളിൽ മാറ്റം വരില്ല.'), ('W', 'think:scale', 'അപ്പോൾ അവൻ്റ മൂല്യം എങ്ങനെ നിശ്ചയിക്കും?'), ('K', 'panel:docs', 'കോൺട്രാക്റ്റിൽ വ്യക്തമാക്കണം. മൈൽസ്റ്റോൺ പ്രകാരം പണം.'), ('W', 'gag:shake', 'അപ്പോൾ ഷെയർ കൊടുക്കരുത് എന്ന് പറയുകയോ?'), ('K', 'react:smile', 'അതെ. കോ-ഫൗണ്ടറും വെൻഡറും വ്യത്യസ്തം. ക്രമം പാലിക്കൂ.')],
 'വെൻഡർ വേറെ.\nഷെയർ ജീവനക്കാരന്.', topics.CTAS['sweat'][1], example='മഞ്ജു', theme='new', opener='split',
 cap_ml='സംഭാവന ചെയ്യുന്നവർ ഫുൾ ടൈം അല്ല. അവർ വെൻഡർ ആകാം. സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാരന്/ഡിറക്ടറിന് മാത്രം. മറ്റുള്ളവർ ഫാന്റം ഇക്വിറ്റി.',
 cap_en='Sweat equity is only for employees/directors. For part-time help, use phantom equity or contract-based upside.',
 cap_mg='ഫാന്റം ഇക്വിറ്റി എപ്പോൾ ഉപയോഗിക്കണം? കമന്റ് ചെയ്യൂ.')

