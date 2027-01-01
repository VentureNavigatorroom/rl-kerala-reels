# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd138', 'dev_for_equity', 'A', 'office', 'ഷെയറിന് പകരം കോഡ് എഴുതാൻ\nകൊടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, സൗജന്യമായി കോഡ് എഴുതി തരാമെന്ന് പറഞ്ഞ് ആളുകൾ വരാറുണ്ട്.'), ('V', 'V', 'നേഹ, അതിന് പകരം അവർക്ക് കമ്പനിയിൽ ഷെയർ കൊടുത്താലോ?'), ('A', 'A', 'പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി കൊടുക്കാൻ നിയമമില്ല.'), ('V', 'wide', 'നിയമപരമായി ശരിയായ വഴിയിലൂടെ മാത്രം മുന്നോട്ട് പോവുക.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nബിസിനസ് ചെയ്യുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ കഴിയുമോ? നിയമപരമായി ഇത് സാധ്യമല്ല. വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Can you give sweat equity to outside agencies? Legally it is not allowed. Comment below to know the correct way.',
 cap_mg='Purathuninnulla agensikalkku sweat equity nalkaan kazhiyo? Niyamaparamayi ithu saadhyamalla. Vivaram ariyaan comment cheyoo.')

duo('swd140', 'tech_cofounder', 'B', 'metro', 'ഡെവലപ്പർ പാതിവഴിയിൽ പോയാൽ ഷെയർ\nഎന്ത്?', [('A', 'wide', 'കിരണേ, കൂടെ തുടങ്ങിയ ടെക് കോ-ഫൗണ്ടർ കുറേ മാസങ്ങൾക്ക് ശേഷം ഇറങ്ങിപ്പോയി.'), ('V', 'V', 'അഞ്ജലീ, അയാൾ കൈവശം വെച്ച ഷെയർ കമ്പനിക്ക് തിരികെ കിട്ടുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് ക്ലിഫ് ഇല്ലാതെ ഷെയർ കൊടുത്താൽ വലിയ തിരിച്ചടിയാകും.'), ('V', 'wide', 'ഓഹരികൾ നൽകും മുൻപ് കൃത്യമായ വ്യവസ്ഥകൾ വെക്കുക.')],
 'വെസ്റ്റിംഗ് ഉണ്ടെങ്കിൽ\nസുരക്ഷിതരാകാം', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കൂടെയുള്ളവർ പാതിവഴിയിൽ ഇറങ്ങിപ്പോയാൽ കമ്പനിയുടെ ഷെയർ എന്ത് സംഭവിക്കും? കമന്റ് ചെയ്യൂ.',
 cap_en='What happens to company shares if a co-founder leaves halfway? Comment below.',
 cap_mg='Koodeyullavar paathivazhiyile irangippoyaal companyude share entu sambhavikkum? Comment cheyoo.')

duo('swd143', 'agency_equity', 'B', 'office', 'ഏജൻസിക്ക് ഷെയർ കൊടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, പണിക്ക് പകരം ഷെയർ ചോദിക്കുന്ന ഏജൻസികളോട് എന്ത് പറയണം?'), ('V', 'V', 'നേഹ, ഇത് ഡെഡ് ഇക്വിറ്റിക്ക് കാരണമാകുമോ എന്ന് നോക്കണം.'), ('A', 'A', 'ഭാവിയിലെ നിക്ഷേപകരെ ഇത് എന്ത് വിധത്തിൽ ബാധിക്കും?'), ('V', 'wide', 'കൃത്യമായ വാല്യുവേഷനും രേഖകളും ഇല്ലാതെ ഓഹരി നൽകരുത്.')],
 'വ്യക്തതയോടെ മാത്രം\nഓഹരികൾ നൽകുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ഏജൻസികൾക്ക് ഷെയർ നൽകുമ്പോൾ സ്റ്റാർട്ടപ്പുകൾ വരുത്തുന്ന പ്രധാന തെറ്റുകൾ എന്തൊക്കെയാണ്? ഈ റീൽ ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Common mistakes startups make when giving shares to agencies. Send this reel to your business friend.',
 cap_mg='Agensikalkku share nalkumbol startupukal varuthunna pradhana thettukal entokkeyaan? Ee reel business cheyyunna ningalude suhruthinu ayachukodukku.')

