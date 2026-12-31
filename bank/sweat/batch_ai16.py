# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd105', 'tech_cofounder', 'B', 'office', 'ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി\nകൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, വെണ്ടർക്ക് പണിക്ക് പകരം ഷെയർ നൽകുന്നു.'), ('V', 'V', 'നേഹ, ഇത് നിയമപരമായി ശരിയാണോ?'), ('A', 'A', 'ഇത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം ഉള്ളതാണ്.'), ('V', 'wide', 'പുറത്തുള്ള സ്ഥാപനങ്ങൾക്ക് ഇത് നൽകാൻ നിയമമില്ല.')],
 'വ്യത്യസ്ത വഴികൾ തേടുക\nനിയമങ്ങൾ അറിഞ്ഞു ചെയ്യുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പുറത്തുള്ള ഏജൻസികൾക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമമില്ല. ഇത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമുള്ളതാണ്.\nനിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Sweat equity is only for employees and directors, not for outside agencies.\nComment your doubts below.',
 cap_mg='Purathulla agencies-ku sweat equity nalkan niyamamilat. Ithu employees-m directors-m mathramullathanu.\nComments-il chodikkuk.')

duo('swd107', 'left_halfway', 'B', 'metro', 'ഡെവലപ്പർ പാതിവഴിയിൽ പോയാൽ?', [('A', 'wide', 'കിരണേ, ആറു മാസം പണിതിട്ട് ഡെവലപ്പർ പോയി.'), ('V', 'V', 'അഞ്ജലീ, അവന്റെ കയ്യിൽ വലിയൊരു ഷെയർ ഉണ്ട്.'), ('A', 'A', 'ഇത് ഡെഡ് ഇക്വിറ്റി പ്രശ്നം ഉണ്ടാക്കാം.'), ('V', 'wide', 'ഗുഡ് ലീവർ ബാഡ് ലീവർ വ്യവസ്ഥകൾ വേണം.')],
 'ഷെയർ തിരികെ വാങ്ങാൻ\nവ്യവസ്ഥകൾ വെക്കുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പകുതി വഴിയിൽ പോകുന്നവരുടെ കയ്യിൽ ഷെയർ കെട്ടിക്കിടക്കുന്നത് ഒഴിവാക്കുക. ബൈ-ബാക്ക് വ്യവസ്ഥകൾ അത്യാവശ്യമാണ്.\nനിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid dead equity when someone leaves early. Have buy-back terms in place.\nComment your questions below.',
 cap_mg='Pakkuthi vazhiyil pokunnavarude kayyil share kettikidakkunnathu ozhivakkuk. Buy-back terms avashyamanu.\nComments-il chodikkuk.')

duo('swd108', 'agency_equity', 'B', 'hospital', 'ഏജൻസിക്ക് പണത്തിന് പകരം ഷെയർ നൽകാം?', [('A', 'wide', 'ജോസഫേ, കയ്യിൽ പണമില്ലാത്തതിനാൽ ഷെയർ നൽകുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ഏറ്റവും ചെലവേറിയ വഴിയാകാം.'), ('A', 'A', 'കൂടുതൽ ഓഹരി നേരത്തെ നൽകരുത്.'), ('V', 'wide', 'മറ്റ് മാർഗ്ഗങ്ങൾ ആലോചിക്കുക.')],
 'വിലകൂടിയ വഴി ഒഴിവാക്കി\nസുരക്ഷിതമായി മുന്നോട്ട് പോവുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='പണത്തിന് പകരം ഷെയർ നൽകുന്നത് പലപ്പോഴും ഏറ്റവും ചെലവേറിയ വഴിയാണ്. ജാഗ്രത പാലിക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Giving equity instead of cash is often the most expensive way to pay. Be careful.\nComment your question, we will make a reel on good questions.',
 cap_mg='Panathinu pakaram share nalkunnathu palappozhum chilaveriya vazhiyanu. Jagratha palikkuk.\nNikkalude doubts comment cheyyuk.')

duo('swd109', 'tech_cofounder', 'B', 'home', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുമ്പോൾ ഈ അബദ്ധം\nഒഴിവാക്കൂ', [('A', 'wide', 'അരുണേ, തുടക്കത്തിൽ തന്നെ ഷെയർ പങ്കിട്ടു.'), ('V', 'V', 'സ്നേഹേ, പ്രവർത്തിക്കാത്തവർ കൂടെയുണ്ടായാൽ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'വെസ്റ്റിംഗ് ക്ലിഫ് സമയം നിശ്ചയിക്കുക.'), ('V', 'wide', 'സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. അവർക്ക് ഇത് ഉപകാരപ്പെടും.\nഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is starting a business. It will help them.\nSend this to your friend.',
 cap_mg='Business thudangunna koottukarukku ee reel ayachu kodukkuk.\nEe koottukarukku ayachu kodukkuk.')

