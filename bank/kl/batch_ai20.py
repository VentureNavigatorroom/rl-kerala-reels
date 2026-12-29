# kl: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd103', 'town_business', 'B', 'metro', 'ടൗണിലെ കടയ്ക്ക്\nപഞ്ചായത്ത് ലൈസൻസ്\nമതിയാകുമോ?', [('A', 'wide', 'കിരണേ, നമ്മുടെ പുതിയ ഷോപ്പ് ടൗണിലാണ്, പഞ്ചായത്ത് ലൈസൻസ് എടുത്താൽ മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, ടൗൺ ഏരിയ മുനിസിപ്പാലിറ്റി അല്ലെങ്കിൽ കോർപ്പറേഷൻ പരിധിയിൽ അല്ലേ വരുന്നത്?'), ('A', 'A', 'അതെ, അങ്ങനെയുള്ള സ്ഥലങ്ങളിൽ കെസ്മാർട്ട് വഴിയാണ് ലൈസൻസ് എടുക്കേണ്ടത്.'), ('V', 'wide', 'സ്ഥലം എവിടെയാണോ അവിടുത്തെ തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് തന്നെ വേണം.')],
 'കട നിൽക്കുന്ന സ്ഥലത്തെ\nലൈസൻസ് തന്നെ എടുക്കുക', topics.CTAS['kl'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് സ്ഥാപനം ഏത് തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിന്റെ പരിധിയിലാണോ വരുന്നത് അവിടെ നിന്നാണ് ലൈസൻസ് എടുക്കേണ്ടത്. ടൗൺ മേഖലകളിൽ ഇപ്പോൾ കെസ്മാർട്ട് വഴിയാണ് അപേക്ഷിക്കേണ്ടത്. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='You must take the local-body licence from the specific panchayat, municipality or corporation where your shop is located. Towns now use the K-SMART portal for this. Share this with other business owners.',
 cap_mg='Ningalude business sthapanam ethu local body paridhiyil aanonno avide ninnu venam licence edukkan. Towns ippo KSMART vazhi aanu apply cheyyendath. Share this info with others.')

duo('lcd105', 'new_shop', 'B', 'office', 'കട തുടങ്ങിയിട്ട്\n60 ദിവസം കഴിഞ്ഞോ?\nഈ രേഖ വേണം', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ഷോപ്പ് തുടങ്ങിയിട്ട് ഇപ്പോൾ രണ്ട് മാസത്തോളമായി.'), ('V', 'V', 'നേഹ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുത്തോ, 60 ദിവസത്തിനുള്ളിൽ അത് ചെയ്യണ്ടേ?'), ('A', 'A', 'അതിന് പഞ്ചായത്ത് ലൈസൻസ് കിട്ടണ്ടേ, അത് കഴിഞ്ഞേ ഇത് പറ്റൂ എന്നല്ലേ?'), ('V', 'wide', 'അതെ, ആ ലൈസൻസ് കിട്ടിയാലുടൻ ഷോപ്സ് ആക്ട് ഓൺലൈനായി അപേക്ഷിക്കണം.')],
 'കട തുടങ്ങി 60 ദിവസത്തിനകം\nഷോപ്സ് ആക്ട് എടുക്കുക', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ബിസിനസ്സ് തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുത്തിരിക്കണം. തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കോപ്പി ഇതിനായി അറ്റാച്ച് ചെയ്യേണ്ടതുണ്ട്. കൂടുതൽ അറിയാൻ SHOPS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='You must register under the Shops Act within 60 days of starting your business. A copy of your local-body licence is required for this. Comment SHOPS to know more.',
 cap_mg='Business thudangi 60 divasathinnullil Shops Act registration edukkanam. Local body licence copy ithinaayi venam. Kooduthal ariyan SHOPS ennu comment cheyyu.')

duo('lcd108', 'home_office', 'A', 'rooftop', 'GST ഉണ്ടെങ്കിൽ പിന്നെ\nഷോപ്സ് ആക്ട്\nഎടുക്കണ്ടേ?', [('A', 'wide', 'ശ്യാമേ, എനിക്ക് GST രജിസ്ട്രേഷൻ ഉണ്ടല്ലോ, പിന്നെ എന്തിനാണ് ഷോപ്സ് ആക്ട്?'), ('V', 'V', 'ആര്യേ, GST എന്നത് ടാക്സ് കാര്യങ്ങൾക്കാണ്, ഷോപ്സ് ആക്ട് തൊഴിൽ നിയമമാണ്.'), ('A', 'A', 'അപ്പോൾ രണ്ടും വെവ്വേറെ എടുക്കണമെന്ന് അർത്ഥം?'), ('V', 'wide', 'അതെ, GST ഉണ്ടെങ്കിലും കേരളത്തിൽ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'GST ഉണ്ടെങ്കിലും\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='പലരും വിചാരിക്കുന്നത് GST ഉണ്ടെങ്കിൽ മറ്റ് ലൈസൻസുകൾ വേണ്ടെന്നാണ്. എന്നാൽ കേരളത്തിൽ ബിസിനസ്സ് ചെയ്യാൻ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പ്രത്യേകം തന്നെ എടുക്കണം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് ഗ്രൂപ്പുകളിൽ ഷെയർ ചെയ്യൂ.',
 cap_en='Many believe GST replaces other licences, but Shops Act registration is mandatory in Kerala regardless of GST status. Share this information in your business groups.',
 cap_mg='GST undenkilum Keralathil business cheyyan Shops Act registration prathyekam edukkenam. Ee vivaram ningalude business groupukalil share cheyyu.')

duo('lct109', 'town_business', 'B', 'gym', '3 കാര്യം:\nപുതിയ കടയുടെ\nലൈസൻസ് എടുക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയ കട തുടങ്ങുമ്പോൾ ആദ്യം ഏത് ലൈസൻസ് ആണ് എടുക്കേണ്ടത്?'), ('V', 'V', 'റിയാ, ആദ്യം പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് ആണ് എടുക്കേണ്ടത്.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ ഉടൻ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ചെയ്യണമോ?'), ('V', 'wide', 'അതെ, ആ ലൈസൻസ് കോപ്പി വെച്ച് ഓൺലൈനായി ഷോപ്സ് ആക്ട് എടുക്കണം.')],
 'ലൈസൻസ് ക്രമം\nതെറ്റിക്കാതെ ചെയ്യുക', topics.CTAS['kl'][1], theme='tip',
 cap_ml='പുതിയ കട തുടങ്ങുമ്പോൾ പാലിക്കേണ്ട 3 കാര്യങ്ങൾ: 1. ആദ്യം തദ്ദേശ സ്ഥാപന ലൈസൻസ് എടുക്കുക. 2. ടൗണുകളിൽ കെസ്മാർട്ട് ഉപയോഗിക്കുക. 3. 60 ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആക്ട് എടുക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 tips for new shop licences: 1. Get the local-body licence first. 2. Use K-SMART in towns. 3. Apply for Shops Act within 60 days. Comment your doubts.',
 cap_mg='Puthiya kada thudangumpol: 1. Aadyam local body licence edukka. 2. Townukalil KSMART upayogikka. 3. 60 divasathinnullil Shops Act edukka. Samshayangal comment cheyyu.')

