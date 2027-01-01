# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd150', 'dev_for_equity', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിക്കും: ഡെഡ്ലി\nഇക്വിറ്റി എന്താണ്?', [('A', 'wide', 'രാഹുലേ, പണി ചെയ്യാത്തവർക്കും കയ്യിൽ ഷെയർ.'), ('V', 'V', 'നേഹ, ഇത് ഡെഡ് ഇക്വിറ്റി എന്ന് പറയും.'), ('A', 'A', 'ഇത് പിന്നീട് ഇൻവെസ്റ്റേഴ്സിന് പ്രശ്നമാകും.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് ശ്രദ്ധിക്കുക.')],
 'ഡെഡ് ഇക്വിറ്റി ഒഴിവാക്കുക\nവളർച്ച ഉറപ്പാക്കുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ പണി ഇല്ലാത്തവരുടെ കയ്യിൽ ഷെയർ ഇരിക്കുന്നത് പ്രശ്നമാണ്. ഇത് ഇൻവെസ്റ്റേഴ്സിനെ ബാധിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Dead equity on your cap table creates issues with investors later. Clear it up early. What is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Dead equity cap tableil irikkunnathu investorukalukku prasnamanu. Ithu eppozhum sradhikkuka. Ningalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swd151', 'agency_equity', 'B', 'library', 'ആപ്പിന് പകരം ഏജൻസിക്ക് ഷെയർ കൊടുത്തു', [('A', 'wide', 'അനൂപേ, നിയമപ്രകാരം സ്വെറ്റ് ഇക്വിറ്റി ആർക്ക് കിട്ടും?'), ('V', 'V', 'ഗ്രീഷ്മേ, എംപ്ലോയീസിനും ഡയറക്ടേഴ്സിനും മാത്രം.'), ('A', 'A', 'പുറത്തുള്ള ഏജൻസിക്ക് ഇത് നൽകാൻ ആകില്ല.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതമായി മുന്നോട്ട് പോവുക', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='പുറത്തുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമം അനുവദിക്കുമോ? ഇല്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Can you give sweat equity to an outside agency? No. What is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Purathulla agencykku sweat equity nalkan niyamam anuvadikkumo? Illa. Ningalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swd152', 'advisor_equity', 'B', 'rooftop', 'അഡ്വൈസർക്ക് ഷെയർ നൽകുമ്പോൾ\nഅറിയേണ്ടത്', [('A', 'wide', 'ശ്യാമേ, അഡ്വൈസർക്ക് നൽകുന്ന ഷെയറിന് എന്തുണ്ട്?'), ('V', 'V', 'ആര്യേ, അത് സഹായിക്കുന്ന കാലം മാത്രം വെസ്റ്റ് ചെയ്യണം.'), ('A', 'A', 'ഒരു ക്യാപ് വെക്കുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'ഇത് കമ്പനിയുടെ സുരക്ഷിതത്വത്തിന് വേണ്ടിയാണ്.')],
 'അഡ്വൈസർക്ക് ലിമിറ്റ് വേണം\nകമ്പനി സുരക്ഷിതമാക്കൂ', topics.CTAS['sweat'][0], theme='new',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുമ്പോൾ വെസ്റ്റിംഗും ക്യാപും വെക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to set vesting and caps when giving advisor shares. What is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Advisorukkalukku share nalkumbol vestingum capum vekkunnathu enganeyennu nokkam. Ningalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swd153', 'tech_cofounder', 'A', 'home', 'ഡെവലപ്പർ പാതിവഴിയിൽ പണി നിർത്തി പോയി', [('A', 'wide', 'അരുണേ, അവന്റെ കയ്യിൽ വലിയൊരു ഷെയർ ഉണ്ട്.'), ('V', 'V', 'സ്നേഹേ, വെസ്റ്റിംഗ് ഇല്ലെങ്കിൽ ഇത് വലിയ നഷ്ടമാണ്.'), ('A', 'A', 'പിരിയുന്ന സമയത്തെ നിബന്ധനകൾ വേണം.'), ('V', 'wide', 'ഗുഡ് ലീവർ ബാഡ് ലീവർ വ്യവസ്ഥകൾ വെക്കുക.')],
 'ലീവർ വ്യവസ്ഥകൾ വെക്കുക\nനഷ്ടങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='ഡെവലപ്പർ പാതിവഴിയിൽ പോയാൽ ഷെയർ എന്ത് ചെയ്യും? ഗുഡ് ലീവർ ബാഡ് ലീവർ നിബന്ധനകൾ ആവശ്യമാണ്. ഈ വീഡിയോ സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What happens to shares if a developer leaves halfway? Good and bad leaver clauses are needed. Send this video to your friend who is starting a startup.',
 cap_mg='Developer pathivazhiyil poyal share enthu cheyyum? Good leaver bad leaver nibandhanakal avashyamanu. Ee video startup thudangunna ningalude suhruthu ayachu kodukku.')

duo('swd156', 'agency_equity', 'A', 'home', 'ഏജൻസിക്ക് പണത്തിന് പകരം ഷെയർ\nകൊടുക്കാമോ?', [('A', 'wide', 'അരുണേ, ഇത് ഏറ്റവും ചെലവേറിയ വഴിയാകാം.'), ('V', 'V', 'സ്നേഹേ, മൂല്യനിർണ്ണയം നടത്തി ഷെയർ നൽകുന്നതാണ് നല്ലത്.'), ('A', 'A', 'ക്യാഷ് പ്ലസ് ചെറിയ സ്റ്റേക്ക് നോക്കാം.'), ('V', 'wide', 'കരാറുകൾ കൃത്യമായി ഉണ്ടാക്കുക.')],
 'ശരിയായ വഴി തിരഞ്ഞെടുക്കുക\nസുരക്ഷിതമായി വളരുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ഏജൻസിക്ക് ഷെയർ നൽകുമ്പോൾ പകരമുള്ള വഴികൾ എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='What are the alternative routes when paying an agency with equity? What is your doubt on this? Comment below and we will make a reel for good questions.',
 cap_mg='Agencykku share nalkumbol pakarulla vazhikal entokkeyanu? Ningalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')
