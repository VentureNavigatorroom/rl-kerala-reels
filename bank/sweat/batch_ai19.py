# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd124', 'dev_for_equity', 'B', 'office', 'ഡെവലപ്പർക്ക് ജോലിക്ക് പകരം ഷെയർ\nനൽകിയോ?', [('A', 'wide', 'രാഹുലേ, ഡെവലപ്പർക്ക് പണത്തിന് പകരം ഷെയർ നൽകി.'), ('V', 'V', 'നേഹ, ഇത് വലിയൊരു ചെലവുള്ള ഏർപ്പാടാണോ?'), ('A', 'A', 'നിയമപരമായി സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ ചില വ്യവസ്ഥകളുണ്ട്.'), ('V', 'wide', 'ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ് ഇത് നൽകാനാകുക.')],
 'പുറത്തുള്ള ഏജൻസിക്ക് സ്വെറ്റ്\nഇക്വിറ്റി നൽകാൻ പറ്റില്ല.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ നൽകും മുൻപ് നിയമങ്ങൾ അറിയൂ.\nപുറത്തുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാനാകില്ല.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Know the rules before giving shares to developers.\nOutside agencies cannot get sweat equity.\nDrop a comment if you have any questions.',
 cap_mg='Developerku share nalkum munpu niyangal ariyoo.\nOutside agencykku sweat equity nalkanakilla.\nNingalkku ithil enthu samshayamanu? Comment cheyyoo.')

duo('swd125', 'agency_equity', 'B', 'library', 'ആപ്പ് ഡെവലപ്പ് ചെയ്യാൻ ഏജൻസിക്ക്\nഷെയറോ?', [('A', 'wide', 'അനൂപേ, ഏജൻസിക്ക് ജോലി ചെയ്ത വകയിൽ ഷെയർ നൽകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പിന്നീട് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകുമോ?'), ('A', 'A', 'വിലമതിച്ച ഷെയർ നൽകുകയോ ക്യാഷ് നൽകുകയോ ചെയ്യാം.'), ('V', 'wide', 'ജോലിയുടെ മൂല്യത്തെച്ചൊല്ലി തർക്കങ്ങൾ ഉണ്ടാകാം.')],
 'മൂല്യം കൃത്യമായി അറിഞ്ഞു\nമാത്രം കരാർ ഉണ്ടാക്കുക.', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ഏജൻസിക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.\nമൂല്യം കൃത്യമായി നിർണയിക്കുക.\nDEVSHARE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Things to watch out for when giving shares to an agency.\nDetermine the value precisely.\nComment DEVSHARE.',
 cap_mg='Agencykku share nalkumbol shraddhikkenda karyangal.\nMulayam krithyamayi nirnayikkuka.\nComment DEVSHARE.')

duo('swd127', 'tech_cofounder', 'B', 'home', 'ഡെവലപ്പർ പകുതിക്ക് പോയാൽ ഷെയർ എന്തു\nചെയ്യും?', [('A', 'wide', 'അരുണേ, കൂടെ നിന്ന ഡെവലപ്പർ കുറച്ചു മാസങ്ങൾ കഴിഞ്ഞു പോയി.'), ('V', 'V', 'സ്നേഹേ, അയാൾ കൈവശം വെച്ച ഷെയർ കമ്പനിക്ക് നഷ്ടമാകുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് സംവിധാനവും ക്ലിഫും ഇതിന് പരിഹാരമാണ്.'), ('V', 'wide', 'മുന്നേ കരാർ ഉണ്ടാക്കിയാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.')],
 'വെസ്റ്റിംഗ് ഇല്ലെങ്കിൽ\nഷെയർ നഷ്ടപ്പെടാം.', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='പാർട്ണർ വഴിയിൽ വെച്ച് പോയാൽ ഷെയർ സുരക്ഷിതമാക്കാൻ.\nവെസ്റ്റിംഗ് നിർബന്ധമാണ്.\nDEVSHARE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to secure shares if your partner leaves midway.\nVesting is mandatory.\nComment DEVSHARE.',
 cap_mg='Partner vazhiyil vechu poyal share surakshithamakkan.\nVesting nirbandhamanu.\nComment DEVSHARE.')

duo('swd128', 'left_halfway', 'B', 'metro', 'കോഡും ആപ്പും ഡെവലപ്പറുടെ പേരിൽ ആണോ?', [('A', 'wide', 'കിരണേ, ആപ്പും ഗിറ്റ്ഹബ്ബും ഡെവലപ്പറുടെ പേരിൽ രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് കമ്പനിക്ക് ഭാവിയിൽ വലിയ വിനയാകുമോ?'), ('A', 'A', 'എല്ലാ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ വേണം.'), ('V', 'wide', 'ഐപി അവകാശം പൂർണ്ണമായി കമ്പനിക്ക് കൈമാറണം.')],
 'അക്കൗണ്ടുകൾ സ്ഥാപകന്റെ\nപേരിൽ ആയിരിക്കണം.', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ഡിജിറ്റൽ ആസ്തികൾ സ്ഥാപകന്റെ പേരിൽ സൂക്ഷിക്കുക.\nഇല്ലെങ്കിൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.\nSWEAT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Keep digital assets in the founder's name.\nOtherwise it will be difficult later.\nComment SWEAT.",
 cap_mg='Digital asthikal sthapanthinte peril sookshikkuka.\nIllenkil pinnedu buddhimuttakum.\nComment SWEAT.')

duo('swd130', 'agency_equity', 'A', 'hospital', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ജോസഫേ, പുതിയ ബിസിനസ്സിൽ ഡെവലപ്പർക്ക് ഷെയർ നൽകാൻ നോക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, നിയമങ്ങൾ അറിയാതെ ഷെയർ നൽകുന്നത് അപകടമാണ്.'), ('A', 'A', 'ഐപിയും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ വെക്കുക.'), ('V', 'wide', 'തെറ്റായ കരാറുകൾ കമ്പനിയെ തകർത്തേക്കാം.')],
 'ബിസിനസ്സ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.\nനിയമങ്ങൾ അറിഞ്ഞു മാത്രം പ്രവർത്തിക്കുക.\nഈ വീഡിയോ ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend starting a business.\nOperate knowing the rules.\nSend this video to your friend.',
 cap_mg='Business thudangunna ningalude kootukaranu ithu ayachu kodukku.\nNiyangal arinju mathram pravarthikkuka.\nEe video kootukaranu ayachu kodukku.')

