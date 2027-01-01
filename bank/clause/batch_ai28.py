# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld154', 'about_to_sign', 'A', 'office', 'കരാർ ഒപ്പിടും മുൻപ്\nആ മൂന്ന് വരികൾ\nനിങ്ങൾ നോക്കിയോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ കരാറിൽ ഒപ്പിടുന്നതിന് മുൻപ് ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'നേഹ, എല്ലാ കരാറുകളും ഒരേ പോലെയാണോ വരുന്നത്?'), ('A', 'A', 'ഇല്ല, പല കരാറുകളിലും പണമിടപാടുകളും ഡെഡ്\u200cലൈനും വ്യക്തമാകില്ല.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത വ്യവസ്ഥകൾ പിന്നീട് വലിയ പ്രശ്നമാകും.')],
 'കരാർ വായിച്ചു നോക്കൂ\nവ്യക്തത ഉറപ്പാക്കൂ', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കരാറുകൾ ഒപ്പിടും മുൻപ് അതിലെ വ്യവസ്ഥകൾ കൃത്യമായി പരിശോധിക്കുന്നത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.\nനിങ്ങൾ ഒപ്പിടുന്ന കരാറുകളിൽ എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കാറുള്ളത്?',
 cap_en='Always check agreement terms carefully before signing to avoid future disputes.\nWhat do you mainly check in your agreements?',
 cap_mg='Kararugal oppidum munp athile vyavasthakal krithyamayi parishodhikkathu bhaviyile tharkhangal ozhivakkan sahajikkum.\nNingal oppidunna kararukalil enthokkeyanu pradhanamayi nokkarullathu?')

duo('cld156', 'about_to_sign', 'B', 'hospital', 'സ്റ്റാമ്പ് പേപ്പർ\nഇല്ലാതെ ഒപ്പിട്ടാൽ\nകരാർ തെറ്റോ?', [('A', 'wide', 'ജോസഫേ, പലരും സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ സാധാരണ പേപ്പറുകളിൽ കരാർ ഒപ്പിടാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത്തരം കരാറുകൾക്ക് നിയമപരമായ സാധുത ഉണ്ടോ?'), ('A', 'A', 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ ഉടൻ അസാധുവാകില്ലെങ്കിലും കോടതിയിൽ തടസ്സങ്ങൾ വരാം.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള സ്റ്റാമ്പ് ഡ്യൂട്ടി നൽകി കരാർ തയ്യാറാക്കണം.')],
 'സ്റ്റാമ്പ് ഡ്യൂട്ടി\nകൃത്യമായി പാലിക്കൂ', topics.CTAS['clause'][1], theme='new',
 cap_ml='സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ കരാർ ഉണ്ടാക്കുമ്പോൾ കോടതികളിൽ അത് തെളിവായി സ്വീകരിക്കുന്നതിൽ ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകാം.\nഈ വിവരം ബിസിനസ് ചെയ്യുന്ന ഒരാൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Creating agreements without stamp paper can cause difficulties in courts.\nSend this to someone doing business.',
 cap_mg='Stamp paper illathe karar undakkumbol kodathikalil athu thelivayi sweekarikkunna thil budhimuttukal undakam.\nEe vivaram business cheyyunna oralukku ayachu kodukku.')
