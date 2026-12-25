# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd055', 'dev_for_equity', 'A', 'office', 'ആപ്പിന് പകരം ഷെയർ ചോദിച്ച ഡെവലപ്പർ', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കാൻ പണം ഇല്ലാത്തതിനാൽ 30% ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, ഇത് ഇൻവെസ്റ്റർക്ക് പ്രശ്നമാകുമോ?'), ('A', 'A', 'പുറത്തുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നിയമപ്രകാരം നൽകാൻ പറ്റില്ല.'), ('V', 'wide', 'വലിയ സ്റ്റേക്ക് ആദ്യം തന്നെ നൽകുന്നത് ഭാവിയിൽ കമ്പനിയെ ബാധിക്കും.')],
 'ഷെയർ നൽകും മുൻപ്\nനിയമങ്ങൾ പരിശോധിക്കൂ', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ആപ്പുകൾക്ക് പകരം ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Giving shares instead of cash to outside developers can create issues later. Understand the legal rules before you decide.',
 cap_mg='App undakkan panam illathathinal share koduthu. ithu investorukku prashnamakumoo? Legal rules ariyan comment cheyyoo.')

duo('swd056', 'agency_equity', 'B', 'library', 'ആറു മാസം പണിതിട്ട് ഏജൻസി മുങ്ങി', [('A', 'wide', 'അനൂപേ, ഡെവലപ്മെന്റ് ഏജൻസിക്ക് പണത്തിന് പകരം 20% ഷെയർ നൽകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, അവർ പകുതി വഴിക്ക് വെച്ച് പണി നിർത്തുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് ഇല്ലാതെ ഷെയർ കൊടുത്താൽ അവർ അത് കൈവശം വെച്ച് പോകും.'), ('V', 'wide', 'പ്രവർത്തനങ്ങൾക്ക് അനുസരിച്ചുള്ള ഘട്ടങ്ങളായേ ഷെയർ കൈമാറാവൂ.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ഏജൻസിക്ക് ഷെയർ നൽകുമ്പോൾ വെസ്റ്റിംഗ് ഇല്ലാത്തത് വലിയ നഷ്ടമാകും. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Giving shares without vesting can lead to losing equity when partners leave early. Send this to a friend starting a business.',
 cap_mg='Agencykku share nalkumbol vesting illathathu valiya nashtam akum. Share this reel to a friend starting a business.')

duo('swd057', 'advisor_equity', 'B', 'rooftop', 'അഡ്വൈസർക്ക് നൽകിയ ഷെയർ\nതിരിച്ചെടുക്കാൻ പറ്റുമോ', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയെ സഹായിക്കാൻ വന്ന അഡ്വൈസർക്ക് കുറച്ചു ഷെയർ നൽകി.'), ('V', 'V', 'ആര്യേ, അവർ പിന്നീട് സഹായിക്കുന്നത് നിർത്തിയാലോ?'), ('A', 'A', 'അഡ്വൈസർക്ക് നൽകുന്ന ഷെയറിന് കൃത്യമായ ക്യാപ്പും വ്യവസ്ഥകളും വേണം.'), ('V', 'wide', 'സഹായം തുടരുന്ന കാലയളവിൽ മാത്രമേ ആ ഷെയർ അവകാശപ്പെടാൻ പറ്റൂ.')],
 'അഡ്വൈസർക്ക് ഷെയർ\nനിയന്ത്രിക്കണം', topics.CTAS['sweat'][0], theme='new',
 cap_ml='അഡ്വൈസർമാർക്ക് നൽകുന്ന ഓഹരികളിൽ കൃത്യമായ നിയന്ത്രണങ്ങൾ ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Advisor equity needs proper limits and conditions so it vests only while they actively help.',
 cap_mg='Advisorukku nalkunna shareinukku nniyandranangal venam. Ningalude abhiprayangal comment cheyyoo.')

duo('swd058', 'tech_cofounder', 'A', 'metro', 'ടെക് കോ-ഫൗണ്ടർ പകുതി വഴിക്ക് പോയാൽ', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ ഒപ്പമുണ്ടായിരുന്ന കോ-ഫൗണ്ടർ കുറച്ചു മാസങ്ങൾ കഴിഞ്ഞു പോയി.'), ('V', 'V', 'അഞ്ജലീ, അയാൾ കൊണ്ടുപോയ ഷെയർ കമ്പനിക്ക് തിരികെ കിട്ടുമോ?'), ('A', 'A', 'ക്ലിഫ് പിരീഡ് അല്ലെങ്കിൽ വെസ്റ്റിംഗ് വ്യവസ്ഥകൾ ഇല്ലാതിരുന്നത് തിരിച്ചടിയായി.'), ('V', 'wide', 'നല്ലതും ചീത്തയുമായ പുറത്തുപോകലുകൾക്കായി കരാറിൽ മുൻകൂട്ടി എഴുതണം.')],
 'കരാറിൽ വ്യക്തത\nഉണ്ടായിരിക്കണം', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങുമ്പോൾ തന്നെ കോ-ഫൗണ്ടർമാരുടെ കരാറിൽ ഇത്തരം കാര്യങ്ങൾ ചേർക്കണം. ഈ റീൽ കൂടെ ജോലി ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Founders leaving early without vesting terms can hurt the startup. Send this to someone planning a new venture.',
 cap_mg='Founder pathi vazhiyil poyaal share thirike kittumoo? Send this reel to a friend planning a startup.')

duo('swd059', 'left_halfway', 'B', 'gym', 'കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ ബാക്കിയായി', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പ് ഉണ്ടാക്കിയ ഡെവലപ്പർ പെട്ടെന്ന് ഫോൺ എടുക്കാതെയായി.'), ('V', 'V', 'റിയാ, ആപ്പിന്റെ കോഡും അക്കൗണ്ടുകളും ആരുടെ പേരിലാണ്?'), ('A', 'A', 'എല്ലാ ഡൊമൈനും ഗിറ്റ്ഹബ്ബും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ ഡ്യൂ ഡിജിലൻസിൽ കമ്പനി പരാജയപ്പെടും.')],
 'അക്കൗണ്ടുകൾ കമ്പനിയുടെ\nപേരിൽ വേണം', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ആപ്പും കോഡും ഡെവലപ്പറുടെ പേരിൽ രജിസ്റ്റർ ചെയ്താൽ പിന്നീട് വലിയ പ്രയാസമാകും. പുതിയ വിവരങ്ങൾ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='All app repositories and accounts must be in the company name to avoid future issues.',
 cap_mg='Appum codum developerude peril irunnal, pinne prashnamakum. Comment your doubts below.')

duo('swd060', 'dev_for_equity', 'A', 'home', 'ഐപി മാറ്റാതെ ഷെയർ നൽകിയാൽ എന്ത്\nസംഭവിക്കും', [('A', 'wide', 'അരുണേ, ഡിസൈനർ തയാറാക്കിയ ലോഗോയുടെ ഐപി കമ്പനിക്ക് കൈമാറിയിട്ടില്ല.'), ('V', 'V', 'സ്നേഹേ, ഇത് പിന്നീട് വലിയ നിയമക്കുരുക്കിലേക്ക് നയിക്കുമോ?'), ('A', 'A', 'ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി പൂർണ്ണമായും കമ്പനിയുടെ പേരിൽ എഴുതി നൽകണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ ഫണ്ടിംഗ് സമയത്ത് വലിയ പരിശോധനകളിൽ കമ്പനി തടയും.')],
 'ഐപി കൈമാറ്റം\nഉറപ്പാക്കുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='ഐപി കമ്പനിയുടെ പേരിലേക്ക് മാറ്റാത്തത് സ്റ്റാർട്ടപ്പുകൾക്ക് വലിയ തിരിച്ചടിയാണ്. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Failing to assign intellectual property to the company creates issues during investor due diligence. Send this to a founder friend.',
 cap_mg='IP companyude peril mathramayirikkanam. Send this reel to a friend starting a business.')

duo('swt061', 'agency_equity', 'A', 'office', '3 കാര്യം: ഷെയർ നൽകും മുൻപ്\nഅറിയേണ്ടത്', [('A', 'wide', 'രാഹുലേ, പുറത്തുള്ള ഏജൻസിക്ക് പണത്തിന് പകരം ഷെയർ നൽകാൻ നോക്കുന്നുവോ?'), ('V', 'V', 'നേഹ, ഇത് കമ്പനിയുടെ ഓഹരികളെ എങ്ങനെ ബാധിക്കുമെന്ന് അറിയാമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ്, ഐപി കൈമാറ്റം, നിയമപരമായ വഴികൾ എന്നിവ പാലിക്കണം.'), ('V', 'wide', 'സൗജന്യമായ ഓഹരികൾ നൽകുമ്പോൾ കൃത്യമായ കരാറുകൾ ഉണ്ടായിരിക്കണം.')],
 'നിയമങ്ങൾ അറിഞ്ഞു\nമാത്രം ചെയ്യുക', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='ഓഹരികൾ നൽകി ബിസിനസ് വളർത്തുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Key checks to perform before giving equity to external agencies or partners for work.',
 cap_mg='Share nalkum munpu ariy வேண்டிய 3 karyangal. Comment your questions below.')

toon('swx13', 'agency_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'പുറത്തുള്ള ഏജൻസിക്ക്\nസ്വെറ്റ് ഇക്വിറ്റി\nകൊടുക്കാമോ?', [('A', 'അമ്മൂമ്മേ, ആപ്പ് ഉണ്ടാക്കി തന്ന ഏജൻസിക്ക് പണത്തിന് പകരം സ്വെറ്റ് ഇക്വിറ്റി കൊടുത്താലോ?'), ('B', 'ഡെന്നിസേ, സ്വെറ്റ് ഇക്വിറ്റി നിയമപ്രകാരം എംപ്ലോയീസിനും ഡയറക്ടേഴ്സിനും മാത്രമേ കൊടുക്കാൻ പറ്റൂ.'), ('A', 'അപ്പോൾ പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് ആ വഴിയില്ലേ?'), ('B', 'ഇല്ല, പുറത്തുള്ളവർക്ക് വാല്യൂഡ് ഷെയർ ഇഷ്യു അല്ലെങ്കിൽ ക്യാഷ് പ്ലസ് ചെറിയ സ്റ്റേക്ക് പോലുള്ള വഴികൾ നോക്കണം.')],
 {'title': 'ഏജൻസി ഇക്വിറ്റി നിയമങ്ങൾ', 'rows': [('സ്വെറ്റ് ഇക്വിറ്റി', 'എംപ്ലോയീസ് മാത്രം'), ('പുറത്തുള്ള ഏജൻസി', 'വാല്യൂഡ് ഷെയർ'), ('മറ്റ് വഴികൾ', 'ക്യാഷ് പ്ലസ് സ്റ്റേക്ക്')], 'total': ('ശരിയായ വഴി', 'നിയമപ്രകാരം ചെയ്യുക')},
 ['സ്വെറ്റ് ഇക്വിറ്റി എംപ്ലോയീസിനും ഡയറക്ടേഴ്സിനും മാത്രമാണ് നൽകാൻ കഴിയുന്നത്.', 'പുറത്തുള്ള ഏജൻസികൾക്ക് അനുയോജ്യമായ മറ്റ് ഷെയർ വഴികൾ തിരഞ്ഞെടുക്കുക.'],
 'നിയമങ്ങൾ അറിയാതെ ഷെയർ നൽകിയാൽ\nബിസിനസ് വലിയ\nപ്രതിസന്ധിയിലാകും.', topics.CTAS['sweat'][0], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=13, next='അടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 13: പുറത്തുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി കൊടുക്കാൻ പറ്റുമോ എന്ന് നോക്കാം. നിയമങ്ങൾ അറിഞ്ഞു മാത്രം ഷെയർ നൽകുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Dennisiinte Share Deal, episode 13: Can sweat equity be given to an outside agency? Know the rules before giving shares. Follow so you don't miss the next episode.",
 cap_mg='Dennisiinte Share Deal, episode 13: Purathulla agencykku sweat equity kodukkan pattumo? Follow cheyyoo.')
