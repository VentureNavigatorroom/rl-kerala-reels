# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd037', 'job_seeker', 'A', 'office', 'ജോലിക്ക് ചേരുമ്പോൾ ആദ്യ ദിവസം തന്നെ\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ കയ്യിൽ\nകിട്ടിയോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ജോലിക്ക് കയറി, തുക മാത്രം പറഞ്ഞു.'), ('V', 'V', 'നേഹ, കൈയിൽ ഔദ്യോഗിക കത്ത് ഒന്നും തന്നില്ലേ?'), ('A', 'A', 'തൊഴിൽ നിയമപ്രകാരം ജോലി, ശമ്പളം, സമയം\nഎല്ലാം എഴുതി നൽകേണ്ടതാണ്.'), ('V', 'wide', 'നിയമപരമായ രേഖ ഇല്ലാതെ ജോലി തുടരരുത്.')],
 'കൃത്യമായ രേഖകൾ\nതൊഴിൽ സുരക്ഷിതത്വം', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='പുതിയ ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വാങ്ങാൻ മറക്കരുത്. നിയമപരമായ വിവരങ്ങൾ അതിൽ ഉണ്ടാകണം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Always get your appointment letter on day one of your new job. Ensure it has all legal details included.',
 cap_mg='Puthiya joliyil praveshikkumbol appointment letter vangikkan marakkaruth. Niyamaparamaaya vivarangal athil undakkanam.')

duo('jsd038', 'fresher_offer', 'B', 'library', 'ഓഫർ ലെറ്ററിൽ വലിയൊരു സംഖ്യ? പക്ഷേ\nബേസിക് ശമ്പളം എത്രയെന്ന് നോക്കിയോ?', [('A', 'wide', 'അനൂപേ, മൊത്തം തുക കണ്ട് ഓഫർ സ്വീകരിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, കയ്യിൽ കിട്ടുന്ന തുക അതിലും കുറവാണോ?'), ('A', 'A', 'അലവൻസുകൾ മാറ്റി കണക്കാക്കുമ്പോൾ\nബേസിക് ശമ്പളം നിയമപരമായി നോക്കണം.'), ('V', 'wide', 'ശമ്പള ഘടന കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ശമ്പള ഘടന\nകൃത്യമായി അറിയുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ഓഫർ ലെറ്ററിലെ മൊത്തം തുകയും കയ്യിൽ കിട്ടുന്ന തുകയും വ്യത്യാസപ്പെടാം. ബേസിക് ശമ്പളം എത്രയെന്ന് പരിശോധിക്കൂ.',
 cap_en='Check your basic salary split in the offer letter instead of looking at the total CTC amount.',
 cap_mg='Offer letterile motham thukayum kayyil kittunna thukayum vyathyasappedaam. Basic sambalam ethrayennu parisodhikkoo.')

duo('jsd040', 'bond_clause', 'A', 'classroom', 'ജോലി വിട്ടുപോയാൽ വലിയ ബോണ്ട് തുക\nമുഴുവൻ നൽകേണ്ടി വരുമോ?', [('A', 'wide', 'ആദർശേ, കമ്പനിയിൽ നിന്നും പരിശീലനം നേടി.'), ('V', 'V', 'നിമ്മീ, പെട്ടെന്ന് ജോലി വിട്ടപ്പോൾ വലിയ തുക ചോദിക്കുന്നു.'), ('A', 'A', 'യഥാർത്ഥ പരിശീലന ചെലവുമായി ബന്ധപ്പെട്ടതാകണം ബോണ്ട്.'), ('V', 'wide', 'അതൊരു ശിക്ഷാ തുകയായി മാറ്റാൻ നിയമമില്ല.')],
 'നിയമപരമായ ബോണ്ട്\nതുക മാത്രം', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='പരിശീലന ബോണ്ട് തുക യഥാർത്ഥ ചെലവിനെ അടിസ്ഥാനമാക്കിയുള്ളതായിരിക്കണം. ഇത് സംബന്ധിച്ച നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Training bonds should be tied to real training costs, not used as arbitrary penalties.',
 cap_mg='Payasheeleena bond thuka yathartha chelavine adisthanamakkiyalullathayirikkanam.')

duo('jsd041', 'employer_fix', 'A', 'office', 'തൊഴിൽ നിയമങ്ങൾ പാലിക്കാൻ\nഎല്ലാ സ്ഥാപനങ്ങളും ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, പുതിയ ലേബർ കോഡ് നിയമങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'V', 'നേഹ, ജോലി സമയവും ശമ്പള കണക്കും മാറുന്നുണ്ടോ?'), ('A', 'A', 'എല്ലാ ജീവനക്കാർക്കും രേഖാമൂലം നിയമനം നൽകണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സ്ഥാപനത്തെ സുരക്ഷിതമാക്കും.')],
 'നിയമങ്ങൾ പാലിക്കുക\nബിസിനസ് വളർത്തുക', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='പുതിയ തൊഴിൽ നിയമങ്ങൾ അനുസരിച്ച് സ്ഥാപനത്തിന്റെ രേഖകൾ കൃത്യമാക്കുക. ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Keep your business compliant with the latest labour code rules and documentation.',
 cap_mg='Puthiya thozhil niyamangal anusarichu stapanathile രേഖകൾ khrithyamakkuka.')
