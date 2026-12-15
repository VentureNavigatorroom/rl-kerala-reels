# cfa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cfd090', 'friends_cofounders', 'B', 'office', 'കോ-ഫൗണ്ടർ ഇറങ്ങിപ്പോയാൽ\nഓഹരി തിരികെ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മൾ കമ്പനി തുടങ്ങി കുറച്ചു കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, കൂട്ടുകാരൻ പാതിവഴിയിൽ പിന്മാറുന്നു.'), ('A', 'A', 'വെസ്റ്റിംഗ് വ്യവസ്ഥകൾ ഉണ്ടെങ്കിൽ ഓഹരി തിരികെ എടുക്കാം.'), ('V', 'wide', 'അതുകൊണ്ട് കരാറിൽ കൃത്യമായി ചേർക്കണം.')],
 'വെസ്റ്റിംഗ് ഉണ്ടെങ്കിൽ\nഓഹരി സുരക്ഷിതം', topics.CTAS['cfa'][0], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങുമ്പോൾ കോ-ഫൗണ്ടർമാരുടെ ഓഹരി വിഭജനം എങ്ങനെ ആയിരിക്കണം? വെസ്റ്റിംഗ് കരാറിന്റെ പ്രാധാന്യത്തെക്കുറിച്ച് അറിയൂ.',
 cap_en='Curious about how co-founder equity vesting works when someone leaves the company? Here is what you need to know.',
 cap_mg='Company thudangumbol co-founder equity vesting ethre important aanu ennu nokku.')

duo('cfd091', 'tech_nontech', 'B', 'rooftop', 'ആപ്പ് ഉണ്ടാക്കിയവൻ\nപോയാൽ കോഡ് ആരുടെ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ ഐഡിയ കൊടുത്തു, അവൻ കോഡ് എഴുതി.'), ('V', 'V', 'ആര്യേ, ഇനി ആപ്പ് നമ്മുടെ കൈയിൽ നിൽക്കുമോ?'), ('A', 'A', 'എല്ലാ ഐപിയും കമ്പനിയുടെ പേരിൽ എഴുതി വെക്കണം.'), ('V', 'wide', 'അതുണ്ടെങ്കിൽ കോഡ് വേറെ ആർക്കും കൊണ്ടുപോകാൻ പറ്റില്ല.')],
 'ഐപി കമ്പനിക്ക്\nകോഡ് സുരക്ഷിതം', topics.CTAS['cfa'][0], theme='crm',
 cap_ml='ബിസിനസ്സിൽ കോഡ് അല്ലെങ്കിൽ ഡിസൈൻ പോലുള്ള എല്ലാ ഐപിയും കമ്പനിയുടെ പേരിലേക്ക് മാറ്റേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='Make sure all intellectual property and code belong to the company from day one.',
 cap_mg='Business-il codeyum designum company-kku vendi ezhuthi vekkanam.')

duo('cfd092', 'family_cofounders', 'A', 'home', 'വീട്ടുകാർ തമ്മിലുള്ള ബിസിനസ്സിൽ\nഎഗ്രിമെന്റ് വേണോ?', [('A', 'wide', 'അരുണേ, ഞാനും അളിയനും ചേർന്നാണ് പുതിയ സ്റ്റാർട്ടപ്പ്.'), ('V', 'V', 'സ്നേഹേ, കുടുംബം അല്ലേ, പിന്നെ എന്തിനാ പേപ്പർ വർക്ക്?'), ('A', 'A', 'നാളത്തെ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ എഗ്രിമെന്റ് അത്യാവശ്യമാണ്.'), ('V', 'wide', 'തീരുമാനങ്ങളും ചുമതലകളും ആദ്യം തന്നെ എഴുതി വെക്കണം.')],
 'കരാർ ഉണ്ടായാൽ\nബന്ധങ്ങൾ തകരാറില്ല', topics.CTAS['cfa'][1], theme='new',
 cap_ml='കുടുംബാംഗങ്ങൾ ചേർന്ന് ബിസിനസ്സ് തുടങ്ങുമ്പോൾ എന്തുകൊണ്ട് ഒരു വ്യക്തമായ കരാർ വേണം എന്ന് അറിയാമോ?',
 cap_en='Starting a business with family? Why a clear co-founder agreement is still necessary.',
 cap_mg='Family members aayi business thudangumbol agreement vekkendathu enthennu ariyamo?')

duo('cfd093', 'late_joiner', 'B', 'library', 'പിന്നീട് ജോയിൻ ചെയ്ത പാർട്ണർക്ക്\nഎങ്ങനെ ഓഹരി കൊടുക്കും?', [('A', 'wide', 'അനൂപേ, നമ്മൾ തുടങ്ങി ഒരു വർഷം കഴിഞ്ഞാണ് അവൻ വന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അവന് തുല്യ ഓഹരി കൊടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് പീരിയഡ് വെച്ചുകൊണ്ട് ഓഹരികൾ ഘട്ടം ഘട്ടമായി നൽകാം.'), ('V', 'wide', 'അത് കമ്പനിയുടെ സുരക്ഷിതത്വത്തിന് നല്ലതാണ്.')],
 'ഘട്ടങ്ങളായി മാത്രം\nഓഹരി നൽകുക', topics.CTAS['cfa'][1], theme='faq',
 cap_ml='പിന്നീട് ടീമിലേക്ക് വരുന്ന കോ-ഫൗണ്ടർമാർക്ക് എങ്ങനെ ഓഹരികൾ നൽകണം എന്ന് നോക്കാം.',
 cap_en='How to onboard a late-joining co-founder with proper equity structures.',
 cap_mg='Late joiner-inu equity eppadi kodukkanam ennu ariyo?')

duo('cfd094', 'remote_cofounder', 'B', 'metro', 'മറുനാട്ടിൽ ഇരിക്കുന്ന പാർട്ണറുമായി\nതർക്കം വന്നാൽ?', [('A', 'wide', 'കിരണേ, അവൻ ദുബായിലാണ്, ഞാൻ കേരളത്തിലും.'), ('V', 'V', 'അഞ്ജലീ, ഇനി ബിസിനസ്സ് തീരുമാനങ്ങളിൽ തർക്കം വന്നാലോ?'), ('A', 'A', 'കരാറിൽ തർക്കപരിഹാര വഴികൾ കൃത്യമായി ചേർക്കണം.'), ('V', 'wide', 'നിയമപരമായ വഴികൾ നേരത്തെ പ്ലാൻ ചെയ്യുക.')],
 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ\nകൃത്യമായ കരാർ', topics.CTAS['cfa'][0], theme='crm',
 cap_ml='ദൂരെ നിന്നു പ്രവർത്തിക്കുന്ന കോ-ഫൗണ്ടർമാരുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Managing co-founders who work remotely and handling potential disputes.',
 cap_mg='Remote co-founder-umayi agreement undakkumbol enthellam sradhikkanam?')

duo('cfd095', 'friends_cofounders', 'A', 'metro', 'ബിസിനസ്സ് പൂട്ടുമ്പോൾ\nആദ്യം ആര് പിരിക്കും?', [('A', 'wide', 'കിരണേ, ഞാനും കൂട്ടുകാരനും തുല്യ പണമാണ് ഇട്ടത്.'), ('V', 'V', 'അഞ്ജലീ, നാളെ കമ്പനി പൂട്ടിയാൽ ആസറ്റ്സ് ആർക്ക് കിട്ടും?'), ('A', 'A', 'എക്സിറ്റ് വ്യവസ്ഥകൾ കരാറിൽ എഴുതി വെച്ചിരിക്കണം.'), ('V', 'wide', 'അത് രണ്ടുപേരുടെയും താൽപ്പര്യങ്ങൾ സംരക്ഷിക്കും.')],
 'എക്സിറ്റ് നിയമങ്ങൾ\nതുടക്കത്തിൽ തന്നെ എഴുതുക', topics.CTAS['cfa'][1], theme='new',
 cap_ml='ബിസിനസ്സ് അവസാനിപ്പിക്കുമ്പോഴോ ഒരാൾ പിന്മാറുമ്പോഴോ ഉള്ള ബൈ-ബാക്ക് വ്യവസ്ഥകളെക്കുറിച്ച് അറിയൂ.',
 cap_en='Understanding buy-back and exit clauses for co-founders in your agreement.',
 cap_mg='Business stop cheyyumbol exit rules enthennu munne ezhuthi vekkanam.')

duo('cft096', 'family_cofounders', 'A', 'office', '3 കാര്യം:\nകോ-ഫൗണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി ഓഹരി വിഭജനവും വെസ്റ്റിംഗും വ്യക്തമാക്കുക.'), ('V', 'V', 'നേഹ, രണ്ടാമതായി എല്ലാ ഐപിയും കമ്പനിയുടെ പേരിൽ ആക്കുക.'), ('A', 'A', 'മൂന്നാമതായി തർക്കങ്ങൾ തീർക്കാനുള്ള വഴി എഴുതുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ നിങ്ങളുടെ ബിസിനസ്സ് രക്ഷിക്കും.')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nകരാറിൽ വേണം', topics.CTAS['cfa'][0], theme='tip',
 cap_ml='ഒരു കോ-ഫൗണ്ടർ കരാറിൽ നിർബന്ധമായും ഉണ്ടാകേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ റീൽ നിങ്ങളുടെ ബിസിനസ്സ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three essential things every co-founder agreement must have. Send this to a friend who is starting a business.',
 cap_mg='Co-founder agreement-il irikkendiya 3 mukhyapetta karyangal. Business thudangunna friend-inu ithu send cheyyu.')

