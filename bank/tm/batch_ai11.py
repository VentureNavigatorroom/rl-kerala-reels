# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd068', 'd2c_brand', 'A', 'home', 'ഫയൽ ചെയ്ത ദിവസം മുതൽ ലേബലിൽ ആർ ചിഹ്നം?', [('A', 'wide', 'അരുണേ, ട്രേഡ്മാർക്ക് ഫൈൽ ചെയ്ത ഉടനെ ലേബലിൽ ആർ ചിഹ്നം വെച്ചു.'), ('V', 'V', 'സ്നേഹേ, അയ്യോ, ഫൈൽ ചെയ്ത ഉടനെ വെക്കാൻ പാടില്ലല്ലോ!'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് വെക്കാൻ പറ്റുക?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷം മാത്രം.')],
 'ഫൈൽ ചെയ്യുമ്പോൾ TM ചിഹ്നം\nരജിസ്ട്രേഷന് ശേഷം R ചിഹ്നം', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകിയ ഉടൻ R ചിഹ്നം ഉപയോഗിക്കാൻ പാടില്ല. രജിസ്ട്രേഷൻ ലഭിച്ച ശേഷം മാത്രമേ R ചിഹ്നം ഉപയോഗിക്കാവൂ. ഈ നിയമം ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='Do not use the R symbol immediately after filing a trademark. Wait until registration is complete. Did you know this rule?',
 cap_mg='Trademark abpeksha nalkiya udan R chihnam upayogikkan പാടില്ല. Registration labhicha sesham mathrame R chihnam upayogikkano. ee niyamam sraddhichirunno?')

duo('tmd069', 'salon_clinic', 'A', 'hospital', 'ഒബ്ജക്ഷൻ വന്നു. മറുപടിക്ക് എത്ര ദിവസം?', [('A', 'wide', 'ജോസഫേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ നോട്ടീസ് കിട്ടി, എപ്പോൾ മറുപടി നൽകണം?'), ('V', 'V', 'ലക്ഷ്മീ, കൃത്യമായി മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('A', 'A', 'അത് തെറ്റിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'അപേക്ഷ തള്ളിക്കളയാൻ സാധ്യതയുണ്ട്.')],
 'ഒബ്ജക്ഷൻ നോട്ടീസ് കിട്ടിയാൽ\nമുപ്പത് ദിവസത്തിനകം മറുപടി നൽകുക', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ നോട്ടീസ് ലഭിച്ചാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം. സമയം വൈകിയാൽ വലിയ പ്രത്യാഘാതം ഉണ്ടാകാം. ഈ വിവരം അറിയാമോ?',
 cap_en='You must reply to a trademark objection within thirty days of receiving the notice. Do you know this timeline?',
 cap_mg='Trademark objection notice labhichal muppathu divasathinakam marupadi nalkanam. Samayam vaikiyal valiya prathyagatham undakam. ee vivaram ariyamo?')
