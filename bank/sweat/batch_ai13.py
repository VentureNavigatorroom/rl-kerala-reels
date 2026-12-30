# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd088', 'dev_for_equity', 'A', 'office', 'ഇൻവെസ്റ്റർമാർ നോക്കുന്നത് ഡെഡ്\nഇക്വിറ്റി ഉണ്ടോ എന്നാണ്', [('A', 'wide', 'രാഹുലേ, പണി ചെയ്യാത്തവർക്ക് കൊടുത്ത ഷെയർ പിന്നീട് പണിയാകും.'), ('V', 'V', 'നേഹ, ഇതൊക്കെ എങ്ങനെ ഒഴിവാക്കാം?'), ('A', 'A', 'വെസ്റ്റിംഗും ക്ലിഫും വെച്ച് മാത്രം ഷെയർ നൽകുക.'), ('V', 'wide', 'ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഇത് വേണം.')],
 'കമ്പനി വളരുമ്പോൾ\nഷെയർ സൂക്ഷിക്കുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കമ്പനി വളരുമ്പോൾ മുൻകൂട്ടി കരുതിയില്ലെങ്കിൽ ഡെഡ് ഇക്വിറ്റി വലിയ പ്രശ്നമാകും. ഇത് ഒഴിവാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Dead equity can become a major issue later on. What should you keep in mind to avoid this?\nWhat is your doubt regarding this? Comment below and we will make a reel on good questions.',
 cap_mg='Dead equity kariyathiyillel orupaad prashnam varum. Ithu ozhivakkan enthellam shradhikkam?\nNingalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swd089', 'agency_equity', 'B', 'library', 'പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് സ്വെറ്റ്\nഇക്വിറ്റി കൊടുക്കാമോ?', [('A', 'wide', 'അനൂപേ, ആപ്പിന് പകരം ഷെയർ ചോദിക്കുന്നുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, നിയമപരമായി ഇത് സാധ്യമാണോ?'), ('A', 'A', 'എംപ്ലോയീസിനും ഡയറക്ടർമാർക്കും മാത്രമാണ് സ്വെറ്റ് ഇക്വിറ്റി.'), ('V', 'wide', 'ഏജൻസിക്ക് മറ്റുവഴികൾ നോക്കേണ്ടി വരും.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nമാത്രം ചെയ്യുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമപരമായി കഴിയുമോ? എന്തൊക്കെയാണ് മറ്റ് വഴികൾ?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Can you legally give sweat equity to external agencies? What are the other routes?\nWhat is your doubt regarding this? Comment below and we will make a reel on good questions.',
 cap_mg='Purathuninnulla agencykku sweat equity kodukkan pattumo? Enthellam matru vazhikal undu?\nNingalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swd091', 'tech_cofounder', 'A', 'home', 'കോഡ് മുഴുവൻ ഡെവലപ്പറുടെ\nഗിറ്റ്ഹബ്ബിലാണോ?', [('A', 'wide', 'അരുണേ, ആപ്പും ഡൊമെയ്നും അവരുടെ പേരിൽ രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, ഇത് കമ്പനിക്ക് വലിയ പ്രശ്നമാകുമോ?'), ('A', 'A', 'ഐപി പൂർണ്ണമായി കമ്പനിയുടെ പേരിലേക്ക് മാറ്റണം.'), ('V', 'wide', 'ഫൗണ്ടർ തന്നെ അഡ്മിൻ ആയിരിക്കണം.')],
 'ഡിജിറ്റൽ അസറ്റുകൾ\nകമ്പനിയുടെ പേരിൽ ആക്കുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ആപ്പും ഗിറ്റ്ഹബ്ബും മറ്റ് അസറ്റുകളും ഡെവലപ്പറുടെ പേരിൽ ആണെങ്കിൽ പിന്നീട് എന്ത് സംഭവിക്കും?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="What happens later if apps and GitHub accounts are in the developer's name?\nWhat is your doubt regarding this? Comment below and we will make a reel on good questions.",
 cap_mg='Appum githubum matru assetsum developerude peril anel pinne enthu sambhavikkum?\nNingalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('swt093', 'tech_cofounder', 'B', 'classroom', '3 കാര്യം: ഐപി കമ്പനിയുടെ പേരിൽ\nആക്കുമ്പോൾ', [('A', 'wide', 'ആദർശേ, ഡിസൈനും കോഡും കമ്പനിയുടെ പേരിലാണെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'നിമ്മീ, ഇതിൽ വീഴ്ച വന്നാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ ഇത് തടസ്സമാകും.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ കരാർ എഴുതി വെക്കുക.')],
 'ഐപി മാറ്റാൻ\nമടി കാണിക്കരുത്', topics.CTAS['sweat'][1], theme='tip',
 cap_ml='കമ്പനിയുടെ ഐപി കൃത്യമായി കൈമാറ്റം ചെയ്തില്ലെങ്കിൽ നിക്ഷേപകർക്ക് മുന്നിൽ എന്ത് പ്രശ്നം വരും?\nഇത് ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What problem arises in front of investors if IP is not properly transferred to the company?\nSend this to your friend who is starting a business.',
 cap_mg='Companyude IP krithyamayi kaimattam cheythillel nikshepakarukku munnil enthu prashnam varum?\nIthu business thudangunna ningalude koottukaranayittu ayachu kodukku.')

