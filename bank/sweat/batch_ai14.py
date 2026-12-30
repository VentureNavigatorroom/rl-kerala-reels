# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd094', 'dev_for_equity', 'A', 'office', 'ഷെയറിന് പകരം കോഡ്\nഎഴുതാൻ കൊടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ഡെവലപ്പർക്ക് പണത്തിന് പകരം ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, അതിന് എന്താണ് കുഴപ്പം?'), ('A', 'A', 'സ്വെറ്റ് ഇക്വിറ്റി നിയമപ്രകാരം ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ്.'), ('V', 'wide', 'പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് ഇത് നൽകാൻ കഴിയില്ല.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nമാത്രം ചെയ്യുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമപരമായി സാധിക്കില്ലെന്ന് അറിയാമോ? ഇതേക്കുറിച്ച് കൂടുതൽ അറിയാം.',
 cap_en='Did you know sweat equity cannot be given to an outside agency? Here is what you need to know about equity rules.',
 cap_mg='Purathuninnulla agencykku sweat equity nalkan niyamaparamaayi sadhikkillennu ariyamoo?')

duo('swd095', 'agency_equity', 'B', 'library', 'ഐപി കമ്പനിയുടെ പേരിൽ\nഅല്ലെങ്കിൽ എന്ത് സംഭവിക്കും', [('A', 'wide', 'അനൂപേ, ആപ്പും കോഡും ഡെവലപ്പറുടെ പേരിൽ തന്നെയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് കമ്പനിയുടെ പേരിൽ അല്ലേ?'), ('A', 'A', 'ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസിൽ ഇത് വലിയ തടസ്സമാകും.'), ('V', 'wide', 'എല്ലാ ഐപിയും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.')],
 'ഐപി സംരക്ഷണം\nവളരെ പ്രധാനം', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ആപ്പും ഡൊമെയ്നും കമ്പനിയുടെ പേരിൽ അല്ലേ? നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ ഇത് എങ്ങനെ ബാധിക്കുമെന്ന് നോക്കാം.',
 cap_en="Are your app and domain in the company name? Let's see how this affects investor due diligence.",
 cap_mg='Appum domainum companyude peril alle? Nishedhakar parishodhikkumbol ithu engane badhikkumennu nokkaam.')

duo('swd098', 'dev_for_equity', 'B', 'home', 'ഏജൻസിക്ക് ഷെയർ\nനൽകുമ്പോൾ ഉള്ള വഴികൾ', [('A', 'wide', 'അരുണേ, സൗജന്യമായി പണിക്ക് പകരം ഷെയർ ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് എങ്ങനെ നിയമപരമായി ചെയ്യാം?'), ('A', 'A', 'വിലമതിച്ച ഷെയർ ഇഷ്യു അല്ലെങ്കിൽ ക്യാഷ് നൽകാം.'), ('V', 'wide', 'കൺവെർട്ടബിൾ രീതികളും ഉപയോഗിക്കാം.')],
 'ശരിയായ വഴി\nതിരഞ്ഞെടുക്കുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ഏജൻസികൾക്ക് പകരം ഷെയർ നൽകുമ്പോൾ സ്വീകരിക്കാവുന്ന നിയമപരമായ മറ്റ് വഴികൾ എന്തൊക്കെയാണെന്ന് അറിയാം.',
 cap_en="What are the legal alternative routes when giving shares instead of cash to agencies? Let's check.",
 cap_mg='Agencykku pakaram share nalkumbol sweekarikkavuna niyamaparamaaya matra vazhigal enthennennu arinjaam.')

