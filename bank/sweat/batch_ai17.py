# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd110', 'tech_cofounder', 'B', 'metro', 'കോ-ഫൗണ്ടർക്ക്\nപകുതി ഷെയർ\nനൽകുന്നതിന് മുമ്പ്', [('A', 'wide', 'കിരണേ, ടെക്നോളജി നോക്കാൻ വരുന്ന ആൾക്ക് 50% ഷെയർ കൊടുക്കുകയാണ്.'), ('V', 'V', 'അഞ്ജലീ, അദ്ദേഹം ഫുൾടൈം ആയി കൂടെ നിൽക്കുമോ?'), ('A', 'A', 'അറിയില്ല, ഇപ്പോൾ കൂടെയുണ്ട്. അങ്ങനെ വന്നാൽ മതിയല്ലോ?'), ('V', 'wide', 'അതിനാണ് വെസ്റ്റിംഗ് വേണ്ടത്, ജോലി ചെയ്യുന്നതനുസരിച്ച് മാത്രം ഷെയർ നൽകുക.')],
 'ജോലിക്കനുസരിച്ച് മാത്രം\nഷെയർ നൽകുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ കോ-ഫൗണ്ടർക്ക് ഷെയർ നൽകുമ്പോൾ വെസ്റ്റിംഗ് നിബന്ധനകൾ വെച്ചിട്ടുണ്ടോ? തുടക്കത്തിലേ വലിയൊരു ശതമാനം നൽകുന്നത് പിന്നീട് ബിസിനസിനെ ബാധിച്ചേക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="Are you giving away too much equity to your co-founder too early? Learn why vesting is essential to protect your startup's future. Do you have a vesting agreement in place?",
 cap_mg='Co-founder-ku share nalkumbol vesting nirbandhangal vechittundo? Thudakkathile valiya oru shathamanm nalkunnath pinneedu businessine badhichekkam. Ithinekurichu kooduthal ariyano?')

duo('swd112', 'dev_for_equity', 'A', 'beach', 'ഡെവലപ്പർ പോയി\nപക്ഷെ ആപ്പ്\nഅവന്റെ പേരിൽ', [('A', 'wide', 'നിഖിലേ, ഡെവലപ്പർക്ക് ഷെയർ നൽകി, പക്ഷെ പണി പകുതിക്ക് നിർത്തി അയാൾ പോയി.'), ('V', 'V', 'ദിവ്യേ, ഗിറ്റ്ഹബ്ബും ക്ലൗഡ് അക്കൗണ്ടുകളും ആരുടെ പേരിലാണ്?'), ('A', 'A', 'അതൊക്കെ അയാളുടെ പേഴ്സണൽ അക്കൗണ്ടിലാണ് ഇരിക്കുന്നത്.'), ('V', 'wide', 'തുടങ്ങുമ്പോൾ തന്നെ എല്ലാ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ ആക്കണം.')],
 'അക്കൗണ്ടുകൾ എപ്പോഴും\nകമ്പനിയുടെ പേരിലാക്കുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ഡെവലപ്പർമാർക്ക് ഷെയർ നൽകി പണി തുടങ്ങുമ്പോൾ അക്കൗണ്ടുകൾ ആരുടെ പേരിലാണെന്ന് ശ്രദ്ധിക്കാറുണ്ടോ? എല്ലാ ഗിറ്റ്ഹബ്ബ്, ക്ലൗഡ് അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിലായിരിക്കണം. ഈ അറിവ് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Is your app's code safe? Always ensure GitHub and cloud accounts are in the company's name, especially when giving equity to developers. Send this to a friend starting a tech venture.",
 cap_mg='Developer-markku share nalki pani thudangumbol accounts aarude peril aanennu sredhikkarundo? Ella GitHub, cloud accounts-um company-ude peril aayirikkanam. Ee arivu ningalude suhruthinu ayachu kodukkoo.')

duo('swd113', 'left_halfway', 'A', 'library', 'പണി നിർത്തി\nപോയവന്റെ കയ്യിൽ\nകമ്പനിയുടെ ഷെയർ', [('A', 'wide', 'അനൂപേ, മൂന്ന് മാസം കൂടെയുണ്ടായിരുന്ന പാർട്ണർ 20% ഷെയറുമായി പോയി.'), ('V', 'V', 'ഗ്രീഷ്മേ, തിരികെ വാങ്ങാൻ അഗ്രിമെന്റിൽ വ്യവസ്ഥകൾ ഇല്ലായിരുന്നോ?'), ('A', 'A', 'ഇല്ല, ഞങ്ങൾ അന്ന് അതൊന്നും എഴുതി വെച്ചിരുന്നില്ല.'), ('V', 'wide', 'അൺവെസ്റ്റഡ് ഷെയറുകൾ തിരികെ വാങ്ങാൻ ബൈ ബാക്ക് ക്ലോസ് വേണം.')],
 'ബൈ ബാക്ക് ക്ലോസ്\nനിർബന്ധമായും വെക്കുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='കൂടെയുള്ളവർ പകുതിക്ക് ഇട്ടുപോകുമ്പോൾ അവരുടെ കയ്യിലുള്ള ഷെയർ തിരികെ വാങ്ങാൻ വ്യവസ്ഥകളുണ്ടോ? ഡെഡ് ഇക്വിറ്റി ഒഴിവാക്കാൻ കൃത്യമായ അഗ്രിമെന്റ് ആവശ്യമാണ്. നിങ്ങളുടെ അനുഭവം എന്താണ്?',
 cap_en='What happens to shares when a partner leaves early? Without a buy-back clause for unvested shares, you end up with dead equity. Have you faced this situation?',
 cap_mg='Koodeyullavar pakuthikku ittu pokumbol avarude kayyillulla share thirike vangan vyavasthakalundo? Dead equity ozhivakkan krithyamaya agreement aavashyam aanu. Ningalude anubhavam enthanu?')

duo('swd114', 'advisor_equity', 'B', 'rooftop', 'അഡ്വൈസർക്ക്\nഎന്നേക്കും ഷെയർ\nനൽകണോ?', [('A', 'wide', 'ശ്യാമേ, മെന്റർക്ക് കമ്പനിയുടെ 5% ഷെയർ നൽകാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, അദ്ദേഹം എത്ര കാലം കൂടെയുണ്ടാകുമെന്ന് ഉറപ്പുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഇപ്പോൾ ചില ഉപദേശങ്ങൾ തരുന്നുണ്ട്.'), ('V', 'wide', 'അഡ്വൈസർ സഹായിക്കുന്ന കാലം മാത്രം ഷെയർ വെസ്റ്റ് ചെയ്യുന്നതാണ് നല്ലത്.')],
 'സഹായിക്കുന്ന കാലം\nമാത്രം വെസ്റ്റിംഗ്', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='അഡ്വൈസർമാർക്ക് നൽകുന്ന ഷെയറിന് കൃത്യമായ പരിധി നിശ്ചയിക്കാറുണ്ടോ? അവർ ബിസിനസിനെ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ ലഭിക്കുന്ന രീതിയിൽ വെസ്റ്റിംഗ് ക്രമീകരിക്കണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Should advisors get equity forever? It is better to cap advisor equity and link it to the period they actually help the business. Do you have advisors in your startup?',
 cap_mg='Advisor-markku nalkunna share-inu krithyamaya paridhi nishchayikkarundo? Avar businessine sahayikkunna kalayalavil mathram share labhikkunna reethiyil vesting kramikarikkanam. Ithinekurichu kooduthal ariyano?')

duo('swt116', 'tech_cofounder', 'A', 'gym', '3 കാര്യം:\nഷെയർ നൽകി\nപണിയെടുപ്പിക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ഡെവലപ്പർക്ക് ഷെയർ നൽകി കൂടെക്കൂട്ടാൻ പോവുകയാണ്.'), ('V', 'V', 'റിയാ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ വലിയ നഷ്ടം ഒഴിവാക്കാം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('V', 'wide', 'വെസ്റ്റിംഗ് വെക്കുക, IP കമ്പനിക്ക് നൽകുക, അക്കൗണ്ടുകൾ മാറ്റുക.')],
 'ഈ 3 കാര്യങ്ങൾ\nമറക്കാതിരിക്കുക', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='ഡെവലപ്പർമാർക്കോ പാർട്ണർമാർക്കോ ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. വെസ്റ്റിംഗ്, ഐപി അസൈൻമെന്റ്, കമ്പനി അക്കൗണ്ടുകൾ എന്നിവ കൃത്യമാക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="3 things to remember before giving equity for work: setup vesting, ensure IP assignment, and keep all accounts in the company's name. What is your biggest challenge in hiring for equity?",
 cap_mg='Developer-markko partner-markko share nalkumbol sredhikkyenda 3 pradhana karyangal ivayanu. Vesting, IP assignment, company accounts enniva krithyamakkuka. Ningalude samshyangal comment cheyyu.')

