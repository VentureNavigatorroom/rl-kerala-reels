# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd024', 'retail_shop', 'A', 'home', 'ഷോപ്പിൽ ആൾക്കാർ കൂടി', [('A', 'wide', 'അരുണേ, ഷോപ്പിൽ വിൽപന കൂടിയപ്പോൾ ജി.എസ്.ടി ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, എപ്പോഴാണ് ജി.എസ്.ടി നമ്പർ എടുക്കേണ്ടത്?'), ('A', 'A', 'വിറ്റുവരവ് പരിധി കടക്കുമ്പോൾ നിർബന്ധമായും എടുക്കണം.'), ('V', 'wide', 'ഓൺലൈൻ വഴി ഇതിനായി അപേക്ഷിക്കാം.')],
 'നിയമപരമായ വഴിയിലൂടെ\nവ്യാപാരം വളർത്തൂ', topics.CTAS['kit'][1], theme='faq',
 cap_ml='എപ്പോഴാണ് ജി.എസ്.ടി രജിസ്ട്രേഷൻ നിർബന്ധമാകുന്നത് എന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know when GST registration becomes mandatory? Share this with friends.',
 cap_mg='GST registration eppozhanu anivaryamavunnathennu ariyunnathellam friendsinu ayachu kodukkoo.')

desk('ktk001', 'food_business', 'A', 'കഫേ തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെ?', [('W', 'wide', 'കഫേ തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെ, റോയിക്ക് ഫുഡ് ലൈസൻസ് കിട്ടിയോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ എഫ്.എസ്.എസ്.ഐ ലൈസൻസ് നീ തന്നെ എടുക്കണം.'), ('W', 'close', 'ഫുഡ് സേഫ്റ്റി ലൈസൻസ് എപ്പോൾ എടുക്കണം?'), ('K', 'wide', 'അവൻ കട തുറക്കും മുൻപ് ഫോസ്കോസ് പോർട്ടൽ വഴി അപേക്ഷിച്ചു.'), ('K', 'panel:shop', 'കൂടെ ലോക്കൽ ബോഡി ലൈസൻസും എടുത്തു.'), ('W', 'think:certificate', 'സ്റ്റാഫിന് ഫുഡ് സേഫ്റ്റി ട്രെയിനിങ് വേണോ?'), ('K', 'panel:students', '25 പേർക്ക് ഒരു സൂപ്പർവൈസർക്ക് ഫോസ്റ്റക് സർട്ടിഫിക്കറ്റ് വേണം.'), ('K', 'panel:tick', 'ഹൈജീൻ റേറ്റിംഗും ബിസിനസിന് ഗുണം ചെയ്യും.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണം അല്ലേ!'), ('K', 'wide', 'ആദ്യം ഇത് ചെയ്താൽ പിന്നീട് ടെൻഷൻ വേണ്ട.'), ('W', 'close', 'ശരി, നോക്കട്ടെ.')],
 'ഫുഡ് ബിസിനസിന്\nആദ്യം ലൈസൻസ്', topics.CTAS['kit'][0], example='റോയ്', theme='faq', opener='food',
 cap_ml='ഭക്ഷണശാല തുടങ്ങുമ്പോൾ ഫുഡ് സേഫ്റ്റി ലൈസൻസും ലോക്കൽ ബോഡി അനുമതിയും എങ്ങനെ എടുക്കാം? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Starting a food business? Here is the checklist for FSSAI licence and local body permissions.',
 cap_mg='food, cafe, fssai, license, kerala')

