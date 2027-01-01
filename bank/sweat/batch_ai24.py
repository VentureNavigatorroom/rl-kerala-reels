# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd152', 'tech_cofounder', 'B', 'beach', 'കോഡ് അവന്റെ കൈയിൽ ആയ സ്ഥിതിക്ക്?', [('A', 'wide', 'നിഖിലേ, ആപ്പ് ഡെവലപ്പ് ചെയ്തയാൾ പകുതി വഴിയിൽ പോയാലോ?'), ('V', 'V', 'ദിവ്യേ, ഐപി അവകാശം കമ്പനിയുടെ പേരിൽ അല്ലേ?'), ('A', 'A', 'എല്ലാ കോഡും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ വേണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് എഴുതി വെക്കുക.')],
 'ഡിജിറ്റൽ ആസ്തികൾ\nകമ്പനിയുടെ പേരിൽ ആക്കുക', topics.CTAS['sweat'][0], theme='new',
 cap_ml='ആപ്പ് കോഡും ഡൊമെയ്\u200cനും കമ്പനിയുടെ പേരിൽ തന്നെ സൂക്ഷിക്കുക.\nഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Keep all digital assets and code under the company's name.\nSend this to a friend starting out.",
 cap_mg='App codeum domainum companyude peril thane sookshikkuka.\nSend this to a friend.')

duo('swd153', 'left_halfway', 'A', 'home', 'പാതിവഴിയിൽ പോയ പാർട്ണറുടെ ഷെയർ\nതിരികെ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, സ്റ്റാർട്ടപ്പ് തുടങ്ങി മാസങ്ങൾക്കുള്ളിൽ പാർട്ണർ പിന്മാറി.'), ('V', 'V', 'സ്നേഹേ, അയാൾ കൈവശം വെച്ച ഷെയർ എന്ത് ചെയ്യും?'), ('A', 'A', 'വെസ്റ്റിംഗ് ക്ലിഫ് വ്യവസ്ഥകൾ ഇവിടെയാണ് പ്രയോജനപ്പെടുന്നത്.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഡെഡ് ഇക്വിറ്റി പ്രശ്നമാകും.')],
 'കരാർ ഉണ്ടാക്കുമ്പോൾ\nക്ലിഫ് വ്യവസ്ഥ വെക്കുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='പാർട്ണർമാർ പാതിവഴിയിൽ ഇറങ്ങിപ്പോയാൽ ഓഹരികൾ എങ്ങനെ തിരിച്ചുപിടിക്കാം?\nഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to handle shares when a partner leaves halfway.\nShare this with your business partner.',
 cap_mg='Partnermar irangippoyal share engane thirichupidikkam?\nShare this with your business partner.')

duo('swd154', 'dev_for_equity', 'B', 'metro', 'ESOP ഏജൻസിക്ക് കൊടുക്കാമെന്ന്\nകരുതിയോ?', [('A', 'wide', 'കിരണേ, പുറത്തുനിന്നുള്ള കമ്പനിക്ക് ESOP നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് ജീവനക്കാർക്ക് മാത്രം ഉള്ളതാണ്.'), ('A', 'A', 'മറ്റ് വഴികൾ നോക്കുകയാണ് വേണ്ടത്.'), ('V', 'wide', 'നിയമ വശങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ചട്ടങ്ങൾ അറിഞ്ഞ്\nമാത്രം നടപ്പിലാക്കുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ESOP ആർക്കൊക്കെ നൽകാം എന്നതിനെക്കുറിച്ചുള്ള വിവരങ്ങൾ.\nകൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Know who is eligible for ESOPs in a company.\nComment below for details.',
 cap_mg='ESOP arkkokke nalkam ennathinekkurichulla vivarangal.\nComment cheyyu.')

duo('swt155', 'agency_equity', 'B', 'gym', '3 കാര്യം: വെണ്ടർക്ക് ഷെയർ\nകൊടുക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, പണത്തിന് പകരം ഷെയർ ചോദിക്കുന്ന വെണ്ടർമാർ ഉണ്ടോ?'), ('V', 'V', 'റിയാ, അവരുടെ യഥാർത്ഥ മൂല്യം കണക്കാക്കണം.'), ('A', 'A', 'പണവും ചെറിയ ഓഹരിയും നൽകുന്ന രീതി നോക്കാം.'), ('V', 'wide', 'കരാർ പ്രകാരം മാത്രം മുന്നോട്ട് പോവുക.')],
 'വെണ്ടറുമായുള്ള കരാർ\nവളരെ വ്യക്തമായിരിക്കണം', topics.CTAS['sweat'][1], theme='tip',
 cap_ml='വെണ്ടർമാർക്ക് ഓഹരി നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.\nകൂടുതൽ സഹായത്തിന് കമന്റ് ചെയ്യൂ.',
 cap_en='Three things to keep in mind while giving shares to vendors.\nComment for details.',
 cap_mg='Vendormark share kodukumpol sradhikenda moonu karyangal.\nComment cheyyu.')
