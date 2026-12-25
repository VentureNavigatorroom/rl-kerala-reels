# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd055', 'dev_for_equity', 'B', 'office', 'ഡെവലപ്പർക്ക് ആപ്പിന്റെ 30% ഷെയർ\nകൊടുത്തു', [('A', 'wide', 'രാഹുലേ, ഡെവലപ്പർക്ക് പണത്തിന് പകരം ആപ്പിന്റെ വലിയൊരു പങ്ക് കൊടുത്തു.'), ('V', 'V', 'നേഹ, ആദ്യം ജോലി ചെയ്ത ആൾ പെട്ടെന്ന് വഴിയിൽ വെച്ച് പണി നിർത്തുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് ഇല്ലാതെ കൊടുത്താൽ പിന്നീട് തിരികെ എടുക്കാൻ കഴിയില്ല.'), ('V', 'wide', 'ജോലിക്കും ഇക്വിറ്റിക്കും ഇടയിൽ വ്യക്തമായ കരാർ വേണം.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ നൽകുമ്പോൾ വെസ്റ്റിംഗ് ഇല്ലാത്തത് വലിയ പ്രശ്നമാണ്. ഇത് കമ്പനിയെ എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയൂ.',
 cap_en='Giving shares to a developer without vesting is risky. Learn how to protect your startup equity.',
 cap_mg='Developerku share nalkumbol vesting illathathu bhari prashnam aanu. Ithu eppadi thadukkamennu ariyu.')

duo('swt057', 'advisor_equity', 'B', 'library', 'അഡ്വൈസർക്ക് ഷെയർ നൽകുമ്പോൾ 3 കാര്യം', [('A', 'wide', 'അനൂപേ, വളർച്ച സഹായിക്കാൻ എത്തിയ അഡ്വൈസർക്ക് കമ്പനിയിൽ ഷെയർ നൽകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ അദ്ദേഹം പിന്നീട് കാര്യമായി സഹായിക്കുന്നില്ല.'), ('A', 'A', 'ഷെയറിന് മേൽ കൃത്യമായ ക്യാപ്പും വെസ്റ്റിംഗും വെക്കണം.'), ('V', 'wide', 'സഹായം തുടരുമ്പോൾ മാത്രം ഷെയർ കൈമാറുന്നതാണ് നല്ലത്.')],
 'അഡ്വൈസർക്ക് നൽകും മുൻപ്\nവ്യക്തമായ കരാർ വേണം', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുമ്പോൾ ക്യാപ്പും വെസ്റ്റിംഗും വെക്കുന്നത് എങ്ങനെ എന്ന് നോക്കൂ.',
 cap_en='Keep a cap and vesting on advisor equity so shares are earned through ongoing support.',
 cap_mg='Advisorvarkku share nalkumbol cappum vestingum vekkunnathu eppadi ennu nokku.')

duo('swd058', 'tech_cofounder', 'B', 'metro', 'കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ ഇരിക്കുന്നു', [('A', 'wide', 'കിരണേ, ആപ്പ് ഉണ്ടാക്കിയ ആൾ കയ്യിൽ കോഡുമായി പെട്ടെന്ന് പിരിഞ്ഞുപോയി.'), ('V', 'V', 'അഞ്ജലീ, ഇപ്പോൾ ആപ്പിന്റെ കൺട്രോൾ കമ്പനിയുടെ കയ്യിലില്ല.'), ('A', 'A', 'എല്ലാ അക്കൗണ്ടുകളും ഗിറ്റ്ഹബ്ബും കമ്പനിയുടെ പേരിൽ തന്നെ വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കമ്പനിയുടെ നിലനിൽപ്പ് തന്നെ പ്രതിസന്ധിയിലാകും.')],
 'ഡിജിറ്റൽ അക്കൗണ്ടുകൾ\nകമ്പനിയുടെ പേരിൽ ആക്കുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ആപ്പും കോഡും കമ്പനിയുടെ പേരിൽ അല്ലാതിരുന്നാൽ ഉണ്ടാകുന്ന നിയമപ്രശ്നങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en="Ensure code, domain, and app store accounts are held in the company's name.",
 cap_mg='Appum kodum companyude peril allathirunnal undakkuna prashnangal entokke aanu.')

duo('swt061', 'agency_equity', 'B', 'hospital', 'ഇക്വിറ്റി കൊടുക്കുന്നതാണോ ഏറ്റവും\nവലിയ ചിലവ്?', [('A', 'wide', 'ജോസഫേ, പണം കൊടുക്കാതെ കമ്പനി ഷെയർ നൽകി പ്രശ്നം തീർക്കാൻ നോക്കി.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ ഇത് ബിസിനസിന് ഏറ്റവും ചെലവേറിയ വഴിയായി മാറിയേക്കാം.'), ('A', 'A', 'വളരെ വേഗം കൂടുതൽ ഓഹരികൾ പുറത്തുപോകുന്നത് നഷ്ടമാണ്.'), ('V', 'wide', 'കറൻ്റ് ക്യാഷും ചെറിയൊരു സ്റ്റേക്കും നൽകുന്നതാണ് നല്ലത്.')],
 'വിലയേറിയ ഓഹരികൾ\nപെട്ടെന്ന് നൽകി തീർക്കരുത്', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് ഇക്വിറ്റി നൽകുന്നത് എന്തിനാണ് ഏറ്റവും വിലകൂടിയ പണമാകുന്നത്?',
 cap_en='Why giving away too much equity too early is often the most expensive payment method.',
 cap_mg='Startuppukalukku equity nalkunnathu enthinaanu ettavum vilakoodiya panamaakunathu?')

toon('swx13', 'dev_for_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'ഷെയർ കൊടുത്തു പക്ഷെ\nകോഡ് ആരുടെ പേരിൽ?', [('A', 'ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്തു. പക്ഷെ ആപ്പും ഗിറ്റ്ഹബ്ബും അവരുടെ പേരിലാണ്.'), ('B', 'അനഘേ, കോഡും ഡൊമെയ്നും ആപ്പും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('A', 'അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('B', 'അല്ലെങ്കിൽ ഫൗണ്ടർക്ക് നിയന്ത്രണം കിട്ടില്ല. എല്ലാ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ ആക്കുക.')],
 {'title': 'കമ്പനി അക്കൗണ്ടുകൾ', 'rows': [('കോഡും ആപ്പും', 'കമ്പനിയുടെ പേരിൽ'), ('അക്കൗണ്ടുകൾ', 'ഫൗണ്ടർ അഡ്മിൻ'), ('നിയന്ത്രണം', 'സുരക്ഷിതം')], 'total': ('ശ്രദ്ധിക്കുക', 'കമ്പനി ഉടമസ്ഥത')},
 ['കോഡും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ ആയിരിക്കണം.', 'ഫൗണ്ടർ തന്നെ അഡ്മിൻ ആയിരിക്കണം.'],
 'കമ്പനി അക്കൗണ്ടുകൾ സുരക്ഷിതം.\nഅടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', topics.CTAS['sweat'][0], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=13, next='അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 13: കമ്പനിക്ക് കിട്ടേണ്ട ആപ്പും കോഡും വേറെ ആരുടെയെങ്കിലും പേരിൽ ആണെങ്കിൽ പിന്നീട് വലിയ പ്രശ്നമാകും. അക്കൗണ്ടുകൾ എങ്ങനെ സൂക്ഷിക്കണം എന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Dennisiinte Share Deal, episode 13: Keeping code and app accounts in the company name is vital. Comment your questions and follow for more.',
 cap_mg='Dennisiinte Share Deal, episode 13: Code and app accounts shubham aayirikkanam. Comment cheyyu, follow cheyyu.')

toon('swx14', 'advisor_equity', 'B', {'A': 'ഡെന്നിസ്', 'B': 'അമ്മൂമ്മ', 'C': 'മരിയ'}, 'അഡ്വൈസർക്ക് ഷെയർ\nഎത്ര കൊടുക്കണം?', [('A', 'അമ്മൂമ്മേ, ഉപദേശം തരുന്ന അഡ്വൈസർക്ക് എത്ര ഷെയർ കൊടുക്കാം?'), ('B', 'അനഘേ, അഡ്വൈസർക്ക് കൃത്യമായ ക്യാപ് വെക്കണം. സഹായിക്കുന്ന കാലം മാത്രമേ ഷെയർ കിട്ടാവൂ.'), ('A', 'അത് എങ്ങനെയുറപ്പാക്കാം?'), ('B', 'വെസ്റ്റിംഗ് വഴി അത് നടപ്പിലാക്കാം. സഹായം നിൽക്കുമ്പോൾ ഷെയറും നിൽക്കും.')],
 {'title': 'അഡ്വൈസർ ഷെയർ', 'rows': [('ക്യാപ്', 'നിശ്ചയിക്കുക'), ('വെസ്റ്റിംഗ്', 'സഹായത്തിനനുസരിച്ച്'), ('ഉറപ്പ്', 'കൃത്യമായ കരാർ')], 'total': ('നിയമം', 'കരുതലോടെ ചെയ്യുക')},
 ['അഡ്വൈസർക്ക് കൃത്യമായ ക്യാപ് വെക്കണം.', 'സഹായിക്കുന്ന കാലം മാത്രമേ ഷെയർ വെസ്റ്റ് ചെയ്യൂ.'],
 'അഡ്വൈസർക്ക് കൃത്യമായ നിയമങ്ങൾ.\nഅടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', topics.CTAS['sweat'][1], mentor='B', series='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ', ep=14, next='അടുത്ത അപ്ഡേറ്റുകൾ ഉടൻ', scene='teashop', theme='faq',
 cap_ml='ഡെന്നിസിന്റെ ഷെയർ ഡീൽ, എപ്പിസോഡ് 14: അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ ക്യാപ് എങ്ങനെ വെക്കാം എന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Dennisiinte Share Deal, episode 14: Advisor equity needs proper capping and vesting. Comment your questions and follow for more.',
 cap_mg='Dennisiinte Share Deal, episode 14: Advisor equity terms. Comment cheyyu, follow cheyyu.')

