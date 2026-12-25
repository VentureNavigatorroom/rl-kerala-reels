# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd012', 'food_business', 'B', 'office', 'ബേക്കറിക്ക് FSSAI ലൈസൻസ് എടുക്കാൻ\nമറന്നു', [('A', 'wide', 'രാഹുലേ, ബേക്കറി തുറന്നു, FSSAI ലൈസൻസ് എടുക്കാൻ വൈകി.'), ('V', 'V', 'നേഹ, ഇത് വലിയ പ്രശ്നമാകുമോ?'), ('A', 'A', 'വലിപ്പത്തിനനുസരിച്ച് FSSAI രജിസ്ട്രേഷനോ ലൈസൻസോ വേണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഈ രേഖകൾ ശരിയാക്കണം.')],
 'കൃത്യമായ രേഖകൾ\nവ്യാപാരത്തിന് അത്യാവശ്യം', topics.CTAS['kit'][0], theme='crm',
 cap_ml='ബേക്കറി തുടങ്ങുമ്പോൾ എഫ്.എസ്.എസ്.എ.ഐ ലൈസൻസ് എന്തിന് വേണം? വിശദമായി അറിയാം. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Why FSSAI license is crucial for your bakery business. Comment your questions below.',
 cap_mg='Bakery thudangumbol FSSAI licence enthinu venam? Chodyangal comment cheyyoo.')

duo('ktd014', 'online_seller', 'A', 'rooftop', 'ഓൺലൈൻ വിൽപനയ്ക്ക് ജി.എസ്.ടി\nആവർത്തിച്ചു', [('A', 'wide', 'ശ്യാമേ, ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ തുടങ്ങി.'), ('V', 'V', 'ആര്യേ, ജി.എസ്.ടി ഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഇ-കോമേഴ്സ് പ്ലാറ്റ്\u200cഫോമുകളിൽ വിൽക്കാൻ ജി.എസ്.ടി വേണം.'), ('V', 'wide', 'ഉദ്യാം രജിസ്ട്രേഷൻ സൗജന്യമായി എടുക്കാം.')],
 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['kit'][1], theme='new',
 cap_ml='ഓൺലൈൻ വഴി കച്ചവടം തുടങ്ങുമ്പോൾ എന്തൊക്കെ വേണം? ഷോപ്പ് കെയർ കിറ്റിനായി കമന്റ് ചെയ്യൂ.',
 cap_en='What do you need when starting online sales? Comment for SHOPKIT details.',
 cap_mg='Online vazhi kachavadam thudangumbol enthokke venam? Comment for SHOPKIT.')

duo('ktd015', 'tech_startup', 'B', 'library', 'സ്റ്റാർട്ടപ്പിന് KSUM യൂണിക്ക് ഐഡി\nകിട്ടി', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ടെക് സ്റ്റാർട്ടപ്പ് രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി KSUM യൂണിക്ക് ഐഡി എങ്ങനെ കിട്ടും?'), ('A', 'A', 'കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ പോർട്ടലിൽ അപേക്ഷിക്കാം.'), ('V', 'wide', 'ഇത് പല ആനുകൂല്യങ്ങൾക്കും സഹായിക്കും.')],
 'സ്റ്റാർട്ടപ്പ് വളർത്താൻ\nശരിയായ വഴി', topics.CTAS['kit'][1], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് മിഷൻ ഐഡിയുടെ ഗുണങ്ങൾ എന്തൊക്കെ? വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the benefits of Startup Mission ID? Comment to know more.',
 cap_mg='Startup mission IDyude gunangal enthokke? Comment cheyyoo.')

duo('ktt018', 'manufacturer', 'A', 'gym', '3 കാര്യം നിർമ്മാണ യൂണിറ്റ് തുടങ്ങാൻ\nനോക്കൂ', [('A', 'wide', 'ജസ്റ്റിനേ, ഫാക്ടറി തുടങ്ങാൻ ഉദ്ദേശിക്കുന്നുണ്ടോ?'), ('V', 'V', 'റിയാ, ആദ്യം ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെ?'), ('A', 'A', 'ഉദ്യാം രജിസ്ട്രേഷൻ, മലിനീകരണ ബോർഡ് അനുമതി, ഫാക്ടറി ലൈസൻസ്.'), ('V', 'wide', 'വലുപ്പത്തിനനുസരിച്ച് അനുമതികൾ മാറും.')],
 'ശരിയായ തുടക്കം\nവിജയത്തിലേക്ക് നയിക്കും', topics.CTAS['kit'][1], theme='tip',
 cap_ml='നിർമ്മാണ യൂണിറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ഫുഡ് കിറ്റ് അല്ലെങ്കിൽ ഷോപ്പ് കിറ്റിനായി കമന്റ് ചെയ്യൂ.',
 cap_en='Three things to know when starting a manufacturing unit. Comment for details.',
 cap_mg='Nirmana unit thudangumbol arinjirikkanaya moonu karyangal. Comment cheyyoo.')

desk('ktk001', 'retail_shop', 'A', 'ഷോപ്പ് തുടങ്ങാൻ ജി.എസ്.ടി വേണോ?', [('W', 'wide', 'കട തുടങ്ങാൻ ജി.എസ്.ടി രജിസ്ട്രേഷൻ നിർബന്ധമാണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഹേമ ആദ്യം ഉദ്യം രജിസ്ട്രേഷൻ ആണ് എടുത്തത്.'), ('W', 'close', 'ഉദ്യം കൊണ്ട് എന്താണ് പ്രയോജനം?'), ('K', 'panel:docs', 'ബാങ്ക് വായ്പകൾക്കും സർക്കാർ ആനുകൂല്യങ്ങൾക്കും ഇത് വളരെ ഉപകാരപ്പെടും.'), ('K', 'panel:scale', 'വിറ്റുവരവ് പരിധി കടക്കുമ്പോൾ ജി.എസ്.ടി എടുക്കേണ്ടി വരും.'), ('W', 'think:calendar', 'മറ്റ് ലൈസൻസുകൾ എപ്പോഴാണ് എടുക്കേണ്ടത്?'), ('K', 'panel:shop', 'സ്റ്റാഫുകൾ വന്നാൽ കേരള ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷൻ വേണം.'), ('K', 'panel:shield', 'ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷനും നോക്കാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ കൃത്യമായി ചെയ്യേണ്ടി വരുമല്ലോ!'), ('K', 'react:laugh', 'ആദ്യം വേണ്ടത് ചെയ്യുക, ബാക്കി പിന്നീട് നോക്കാം.')],
 'വ്യാപാര ലൈസൻസുകൾ\nപടിയടിയായി ചെയ്യുക', topics.CTAS['kit'][1], example='ഹേമ', theme='faq', opener='notice',
 cap_ml='ഒരു റീട്ടെയിൽ ഷോപ്പ് തുടങ്ങുമ്പോൾ എടുത്തേക്കേണ്ട പ്രധാന ലൈസൻസുകളും രജിസ്ട്രേഷനുകളും എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='What are the key registrations needed when starting a retail shop? What is your doubt?',
 cap_mg='SHOPKIT എന്ന് കമന്റ് ചെയ്യൂ')

