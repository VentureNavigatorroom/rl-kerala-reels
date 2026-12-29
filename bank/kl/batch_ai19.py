# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd097', 'new_shop', 'A', 'metro', 'പുതിയ കടയുടെ\nലൈസൻസ് ക്രമം\nതെറ്റിയാൽ പണി കിട്ടും', [('A', 'wide', 'കിരണേ, ആദ്യം ഏത് ലൈസൻസ് ആണ് എടുക്കേണ്ടതെന്ന് പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഫുഡ് ലൈസൻസോ ജിഎസ്ടിയോ ആണോ ആദ്യം എടുക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യം തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിന്റെ ലൈസൻസ് ആണ് എടുക്കേണ്ടത്.'), ('V', 'wide', 'അതിന് ശേഷമാണ് ഷോപ്സ് ആക്ട് അടക്കമുള്ളവ ചെയ്യേണ്ടത്.')],
 'ശരിയായ ക്രമത്തിൽ\nലൈസൻസ് എടുക്കുക', topics.CTAS['kl'][1], theme='crm',
 cap_ml='പുതിയ കട തുടങ്ങുമ്പോൾ ലൈസൻസുകൾ എടുക്കേണ്ട ക്രമം തെറ്റിക്കരുത്. ആദ്യം പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് എടുക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Do not get the order of licenses wrong when starting a new shop. Get the local body license first. Share this information with others.',
 cap_mg='Puthiya kada thudangumbol licencukal edukkenda kramam thettikkarathu. Aadyam panchayath allenkil municipality license edukka.')

duo('lct099', 'no_staff_shop', 'B', 'library', '3 കാര്യം:\nകടയുടെ ലൈസൻസ്\nപുതുക്കുമ്പോൾ അറിയാൻ', [('A', 'wide', 'അനൂപേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് എപ്പോഴാണ് പുതുക്കേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, കാലാവധി കഴിയുന്നതിന് മുമ്പ് തന്നെ അപേക്ഷ നൽകണം.'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനുള്ളിൽ ഓൺലൈൻ വഴി അപേക്ഷ നൽകാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'കൃത്യസമയത്ത് പുതുക്കിയാൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'കാലാവധി നോക്കി\nകൃത്യമായി പുതുക്കുക', topics.CTAS['kl'][1], theme='tip',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് മുമ്പ് ഓൺലൈൻ വഴി പുതുക്കാൻ അപേക്ഷിക്കണം. ഈ പ്രയോജനപ്രദമായ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Apply to renew the Shops Act certificate online before its validity expires. Send this useful information to your friends.',
 cap_mg='Shops Act certificate kalavadhi theerunnathu munpu online vazhi puthukkan apekshikkanam. Ee prayojanakara vivaram kootukarkku ayachu kodukku.')

duo('lcd101', 'town_business', 'A', 'gym', 'ജിഎസ്ടി ഉണ്ടെങ്കിൽ\nപിന്നെയും വേണോ\nമറ്റു ലൈസൻസുകൾ?', [('A', 'wide', 'ജസ്റ്റിനേ, ജിഎസ്ടി എടുത്ത സ്ഥിതിക്ക് മറ്റ് ലൈസൻസുകൾ ആവശ്യമില്ലേ?'), ('V', 'V', 'റിയാ, ജിഎസ്ടി നമ്പർ ഉണ്ടെങ്കിൽ പിന്നെ ലോക്കൽ ലൈസൻസ് വേണ്ടാ എന്ന് കരുതുന്നു.'), ('A', 'A', 'ജിഎസ്ടി ടാക്സ് രജിസ്ട്രേഷൻ മാത്രമാണ്, ലൈസൻസ് അല്ല.'), ('V', 'wide', 'തദ്ദേശ സ്ഥാപന ലൈസൻസും ഷോപ്സ് ആക്ടും പ്രത്യേകം വേണം.')],
 'രണ്ടും രണ്ടാണെന്ന്\nതിരിച്ചറിയുക', topics.CTAS['kl'][1], theme='faq',
 cap_ml='ജിഎസ്ടി എടുത്തതുകൊണ്ട് തദ്ദേശ സ്ഥാപന ലൈസൻസോ ഷോപ്സ് ആക്ടോ ഒഴിവാകില്ല. ഈ കാര്യം അറിയേണ്ട സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Taking GST does not exempt you from local body license or Shops Act. Send this to friends who need to know this.',
 cap_mg='GST eduthathukondu thadadesha sthapana licenseo shops acto ozhivakilla. Ee karyam ariyenda suhruthukalkku ithu ayachu kodukku.')

duo('lcd102', 'new_shop', 'B', 'hospital', 'ഏത് തദ്ദേശ സ്ഥാപനത്തിൽ\nനിന്നാണ് ലൈസൻസ്\nഎടുക്കേണ്ടത്?', [('A', 'wide', 'ജോസഫേ, കട സ്ഥിതി ചെയ്യുന്ന സ്ഥലമാണോ അതോ വീട് ഇരിക്കുന്ന സ്ഥലമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, സ്വന്തം വീടിരിക്കുന്ന പഞ്ചായത്തിലാണോ ലൈസൻസിന് അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'കട പ്രവർത്തിക്കുന്ന സ്ഥലത്തിന്റെ പരിധിയിലുള്ള ഓഫീസിനെയാണ് സമീപിക്കേണ്ടത്.'), ('V', 'wide', 'സ്ഥാപനം നിൽക്കുന്ന പ്രദേശത്തെ ഓഫീസിലാണ് അനുമതി തേടേണ്ടത്.')],
 'കട സ്ഥിതി ചെയ്യുന്ന\nസ്ഥലത്തുനിന്ന് അനുമതി', topics.CTAS['kl'][0], theme='new',
 cap_ml='കട തുടങ്ങുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപനത്തിൽ നിന്നാണ് ലൈസൻസ് എടുക്കേണ്ടത്. ഈ വിവരം പുതിയ സംരംഭകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='The license must be obtained from the local body where the shop is located. Send this information to new entrepreneurs.',
 cap_mg='Kada thudangunna sthalathe thadesha sthapanathil ninnu theernnu license edukkanam. Ee vivaram puthiya samrambhakarkku ayachu kodukku.')

