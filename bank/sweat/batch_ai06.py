# sweat: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd051', 'agency_equity', 'A', 'rooftop', 'ഏജൻസിക്ക് ഷെയർ കൊടുക്കുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ഏജൻസിക്ക് ഷെയർ കൊടുക്കുമ്പോൾ സ്വെറ്റ് ഇക്വിറ്റി അല്ല.'), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ട് സ്വെറ്റ് ഇക്വിറ്റി അല്ല?'), ('A', 'A', 'സ്വെറ്റ് ഇക്വിറ്റി ഏജൻസിക്ക് കൊടുക്കാൻ നിയമം അനുവദിക്കില്ല.'), ('V', 'wide', 'ഏജൻസിക്ക് വേറേ വഴി ഉണ്ട്.')],
 'ഏജൻസിക്ക്\nവേറേ വഴി ഉണ്ട്', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ഏജൻസിക്ക് ഷെയർ കൊടുക്കുമ്പോൾ സ്വെറ്റ് ഇക്വിറ്റി അല്ല. സ്വെറ്റ് ഇക്വിറ്റി ഏജൻസിക്ക് കൊടുക്കാൻ നിയമം അനുവദിക്കില്ല. ഏജൻസിക്ക് വേറേ വഴി ഉണ്ട്. നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='When giving shares to agency, it is not sweat equity. Law does not allow sweat equity for agency. There is another way for agency. Do you know it?',
 cap_mg='Agencyku share kodukkumpole sweat equity alla. Sweat equity agencyku kodukkaan niyamam anuvadikkilla. Agencyku vere vazi undu. Nimgalku ariyamo?')

duo('swd052', 'advisor_equity', 'A', 'library', 'അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ക്യാപ്പ് വെക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തുകൊണ്ട് ക്യാപ്പ് വെക്കണം?'), ('A', 'A', 'അഡ്വൈസർ സഹായിക്കുന്ന കാലം മാത്രം ഷെയർ വെസ്റ്റ് ആകണം.'), ('V', 'wide', 'അഡ്വൈസർക്ക് ക്യാപ്പ് വെക്കൂ.')],
 'അഡ്വൈസർക്ക്\nക്യാപ്പ് വെക്കൂ', topics.CTAS['sweat'][0], theme='new',
 cap_ml='അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കുമ്പോൾ ക്യാപ്പ് വെക്കണം. അഡ്വൈസർ സഹായിക്കുന്ന കാലം മാത്രം ഷെയർ വെസ്റ്റ് ആകണം. നിങ്ങൾക്ക് അഡ്വൈസർക്ക് ക്യാപ്പ് വെച്ചിട്ടുണ്ടോ?',
 cap_en='When giving shares to advisor, set a cap. Shares should vest only while advisor helps. Have you set a cap for your advisor?',
 cap_mg='Advisoru share kodukkumpole cap vekkanam. Advisoru sahayikkunna kaalam maathram share vest aakanam. Nimgalku advisoru cap vechittundo?')

duo('swd053', 'left_halfway', 'A', 'beach', 'പാർട്ണർ പോയപ്പോൾ ഷെയർ', [('A', 'wide', 'നിഖിലേ, പാർട്ണർ പോയപ്പോൾ ഷെയർ തിരികെ കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, എങ്ങനെ തിരികെ കിട്ടും?'), ('A', 'A', 'ബുയ്-ബാക്ക് ക്ലോസ് ഇല്ലെങ്കിൽ ഷെയർ അവന്റെ കയ്യിൽ തന്നെ.'), ('V', 'wide', 'ബുയ്-ബാക്ക് ക്ലോസ് ഇല്ലാതെ ഷെയർ കൊടുക്കരുത്.')],
 'ബുയ്-ബാക്ക് ക്ലോസ്\nഇല്ലാതെ ഷെയർ കൊടുക്കരുത്', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പാർട്ണർ പോയപ്പോൾ ഷെയർ തിരികെ കിട്ടുമോ? ബുയ്-ബാക്ക് ക്ലോസ് ഇല്ലെങ്കിൽ ഷെയർ അവന്റെ കയ്യിൽ തന്നെ. നിങ്ങളുടെ പാർട്ണർക്ക് ബുയ്-ബാക്ക് ക്ലോസ് ഉണ്ടോ?',
 cap_en='When partner leaves, will you get shares back? Without buy-back clause, shares stay with him. Does your partner have a buy-back clause?',
 cap_mg='Partner poyappole share thirike kittumo? Buy-back clause illenkil share avane kailil thanne. Ningalude partneru buy-back clause undo?')

duo('swd054', 'dev_for_equity', 'A', 'metro', 'ആപ്പ് ആരുടെ പേരിൽ? ഡെവലപ്പർ', [('A', 'wide', 'കിരണേ, ആപ്പ് ആരുടെ പേരിൽ? ഡെവലപ്പറുടെ പേരിൽ.'), ('V', 'V', 'അഞ്ജലീ, എന്തുകൊണ്ട് ഡെവലപ്പറുടെ പേരിൽ?'), ('A', 'A', 'ഐപി അസൈൻമെന്റ് ഇല്ലെങ്കിൽ കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ.'), ('V', 'wide', 'ഐപി അസൈൻമെന്റ് ഇല്ലാതെ ഷെയർ കൊടുക്കരുത്.')],
 'ഐപി അസൈൻമെന്റ്\nഇല്ലാതെ ഷെയർ കൊടുക്കരുത്', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ആപ്പ് ആരുടെ പേരിൽ? ഡെവലപ്പറുടെ പേരിൽ. ഐപി അസൈൻമെന്റ് ഇല്ലെങ്കിൽ കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ. നിങ്ങളുടെ ഡെവലപ്പറുടെ പേരിൽ ആപ്പ് ഉണ്ടോ? ഇത് സന്തോഷകരമായ വ്യക്തിയ്ക്ക് അയയ്ക്കൂ.',
 cap_en="Whose name is the app on? Developer's name. Without IP assignment, code is in his GitHub. Is your app on your developer's name? Send this to a happy person.",
 cap_mg='App aarude paelil? Developerude paelil. IP assignment illenkil code avane GitHubil. Ningalude developerude paelil app undo? Ithu santoshakara vyaktiku aaykkoo.')
