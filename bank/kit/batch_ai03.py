# kit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd012', 'food_business', 'B', 'home', 'ഫുഡ് ബിസിനസ് തുടങ്ങാൻ എവിടെ ലൈസൻസ്\nഎടുക്കണം?', [('A', 'wide', 'അരുണേ, ഫുഡ് ബിസിനസ് രജിസ്ട്രേഷൻ കിട്ടാൻ ആദ്യം FSSAI പോർട്ടലിൽ അപേക്ഷിക്കണം.'), ('V', 'V', 'സ്നേഹേ, തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് മാത്രം പോരെ?'), ('A', 'A', 'പോരാ, FSSAI കൂടാതെ പഞ്ചായത്ത് അല്ലെങ്കിൽ നഗരസഭ അനുമതിയും വേണം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വലിപ്പം അനുസരിച്ച് ലൈസൻസ് തരം മാറും.')],
 'FSSAI നിർബന്ധമാണ്\nതുടങ്ങും മുൻപേ എടുക്കൂ', topics.CTAS['kit'][0], theme='faq',
 cap_ml='ഫുഡ് ബിസിനസ് തുടങ്ങാൻ FSSAI രജിസ്ട്രേഷനും തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസും നിർബന്ധമാണ്. ബിസിനസിന്റെ വലിപ്പം അനുസരിച്ച് വേണം അപേക്ഷിക്കാൻ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Starting a food business in Kerala requires FSSAI registration and local body licences. The exact requirements depend on your operation size. What questions do you have?',
 cap_mg='Food business thudangan FSSAI registrationum local body licencum nirbandham aanu. Njangale contact cheyyu.')

duo('ktd016', 'online_seller', 'A', 'office', 'ഓൺലൈൻ വിൽപനയ്ക്ക് ബ്രാൻഡ് പേര്\nസംരക്ഷിക്കണോ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ബിസിനസ് രജിസ്ട്രേഷൻ ചെയ്യുമ്പോൾ വിൽപനയ്ക്കായി GST നിർബന്ധമാണ്.'), ('V', 'V', 'നേഹ, ബ്രാൻഡ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിക്കാതിരിക്കാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'നിങ്ങളുടെ ബ്രാൻഡ് നാമത്തിന് ട്രേഡ്മാർക്ക് അപേക്ഷിക്കുന്നതാണ് സുരക്ഷിതം.'), ('V', 'wide', 'ഒപ്പം വെബ്സൈറ്റിൽ റിട്ടേൺ പോളിസിയും വ്യക്തമായി നൽകണം.')],
 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nബ്രാൻഡ് പ്രൊട്ടക്ഷൻ വേണം', topics.CTAS['kit'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വിൽപന തുടങ്ങാൻ GST രജിസ്ട്രേഷനും ബ്രാൻഡ് പേര് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്കും അനിവാര്യമാണ്. കൂടുതൽ അറിയാൻ ONLINEKIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Online sellers need GST registration and trademark protection for their brand identity. Comment ONLINEKIT to get details in DM.',
 cap_mg='Online vilpanakku GSTyum trademark protectionum nallathanu. Kooduthal ariyan ONLINEKIT enn comment cheyyu.')

duo('ktd017', 'clinic_owner', 'A', 'hospital', 'ക്ലിനിക്ക് തുടങ്ങാൻ എന്തൊക്കെ\nഅനുമതികൾ വേണം?', [('A', 'wide', 'ജോസഫേ, പുതിയ ക്ലിനിക്ക് രജിസ്ട്രേഷൻ കേരള ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് വഴിയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, മാലിന്യ സംസ്കരണത്തിന് പ്രത്യേക പേപ്പർ വേണമെന്നുണ്ടോ?'), ('A', 'A', 'അതെ, ബയോമെഡിക്കൽ വേസ്റ്റ് മാനേജ്മെന്റ് അനുമതി ബോർഡിൽ നിന്ന് വേണം.'), ('V', 'wide', 'മെഡിക്കൽ ഷോപ്പ് കൂടെയുണ്ടെങ്കിൽ ഡ്രഗ് ലൈസൻസും എടുക്കണം.')],
 'ക്ലിനിക്ക് തുടങ്ങുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കൂ', topics.CTAS['kit'][1], theme='new',
 cap_ml='ക്ലിനിക്ക് ആരംഭിക്കുമ്പോൾ ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷനും മലിനീകരണ നിയന്ത്രണ ബോർഡിന്റെ അനുമതിയും വേണം. സംശയങ്ങൾക്ക് CLINICKIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Starting a healthcare clinic requires Clinical Establishments Act registration and Pollution Control Board clearance. Comment CLINICKIT for the checklist.',
 cap_mg='Clinic thudangumbol Clinical Establishments Act sammathavum PCB clearanceum venam. CLINICKIT enn comment cheyyu.')
