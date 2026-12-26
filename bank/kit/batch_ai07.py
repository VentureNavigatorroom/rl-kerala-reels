# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd026', 'tech_startup', 'B', 'office', 'സ്റ്റാർട്ടപ്പിന് KSUM യൂണിക്ക് ഐഡി\nഎന്തിന്?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് തുടങ്ങുമ്പോൾ ആദ്യമായി KSUM യൂണിക്ക് ഐഡി എടുക്കണം.'), ('V', 'V', 'നേഹ, ഇത് കൊണ്ട് എന്താണ് പ്രധാന നേട്ടം?'), ('A', 'A', 'സർക്കാർ ഗ്രാൻറുകളും പ്രത്യേക പരിപാടികളും ഇതിലൂടെ ലഭിക്കും.'), ('V', 'wide', 'ശരിയായ രേഖകൾ ഉണ്ടെങ്കിൽ ഈ അംഗീകാരം എളുപ്പമാകും.')],
 'ശരിയായ പ്ലാറ്റ്ഫോം\nവളർച്ചയ്ക്ക് വേഗത', topics.CTAS['kit'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് KSUM യൂണിക്ക് ഐഡി എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Learn how KSUM unique ID helps tech startups in Kerala. Comment your questions below.',
 cap_mg='Tech startupsinu KSUM unique ID enthu kondu venam ennu nokku. Ningalude samshyangal comment cheyyoo.')

duo('ktd027', 'food_business', 'A', 'home', 'കഫേ തുടങ്ങുമ്പോൾ FSSAI ലൈസൻസ് എവിടെ\nകിട്ടും?', [('A', 'wide', 'അരുണേ, ഭക്ഷണശാല നടത്തുമ്പോൾ FSSAI ലൈസൻസ് നിർബന്ധമാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇത് എപ്പോൾ എടുക്കണം എന്ന് പലർക്കും സംശയമുണ്ട്.'), ('A', 'A', 'വലിപ്പത്തിനനുസരിച്ച് രജിസ്ട്രേഷനോ ലൈസൻസോ ആണ് വേണ്ടത്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് വാങ്ങി വെക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'കൃത്യമായ ലൈസൻസ്\nവ്യാപാരത്തിന് സുരക്ഷിതത്വം', topics.CTAS['kit'][0], theme='faq',
 cap_ml='ഭക്ഷണശാലകൾക്ക് FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം എന്ന് അറിയാമോ? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how to get FSSAI license for food business? Send this to someone starting a cafe.',
 cap_mg='Food businessil FSSAI license enthu kondu anivaryamanu ennu arinjuko. Ithu kootukarkku send cheyyoo.')

duo('ktd028', 'online_seller', 'A', 'office', 'ഓൺലൈൻ വിൽപനയ്ക്ക് ജി.എസ്.ടി എപ്പോൾ\nവേണം?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ വഴിയുള്ള വിൽപനയ്ക്ക് നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('V', 'V', 'നേഹ, ചിലർക്ക് ആദ്യ ദിവസം മുതൽ ജി.എസ്.ടി ആവശ്യമായി വരാം.'), ('A', 'A', 'ഇ-കൊമേഴ്സ് പ്ലാറ്റ്\u200cഫോമുകളിൽ ഇത് കർശനമാണ്.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ ഘടന അനുസരിച്ച് നടപടികൾ മാറും.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nവ്യാപാരം തുടങ്ങൂ', topics.CTAS['kit'][1], theme='crm',
 cap_ml='ഓൺലൈൻ സെല്ലർമാർക്ക് ജി.എസ്.ടി എപ്പോഴാണ് ബാധകമാകുന്നത്? നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='When is GST mandatory for online sellers? Comment your thoughts below.',
 cap_mg='Online sellerkku GST eppozhanu vendathu? Ningalude abhiprayam comment cheyyoo.')

duo('ktt031', 'retail_shop', 'B', 'metro', '3 കാര്യം ഷോപ്പ് തുടങ്ങുമ്പോൾ നോക്കൂ', [('A', 'wide', 'കിരണേ, ഒരു പുതിയ ഷോപ്പ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം പേര് രജിസ്റ്റർ ചെയ്ത് ബാങ്ക് അക്കൗണ്ട് തുറക്കുക.'), ('A', 'A', 'തുടർന്ന് ഉദ്യോഗ് രജിസ്ട്രേഷനും ഷോപ്പ് ലൈസൻസും എടുക്കുക.'), ('V', 'wide', 'ജീവനക്കാർ ഉണ്ടെങ്കിൽ തൊഴിൽ നിയമങ്ങൾ പാലിക്കാൻ ശ്രദ്ധിക്കുക.')],
 'അടിത്തറ ശക്തമായാൽ\nവ്യാപാരം വളരും', topics.CTAS['kit'][1], theme='tip',
 cap_ml='ഷോപ്പ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ റീൽ സേവ് ചെയ്തു വെക്കൂ.',
 cap_en='Essential things to check when starting a retail shop. Save this reel for later.',
 cap_mg='Shop thudangumbol arinjirikkaneda karyangal entokke? Ithu save cheyyoo.')
