# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd114', 'app_founder', 'B', 'office', 'TM ചിഹ്നം കിട്ടി.\nഎപ്പോഴാണ് R കിട്ടുക?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തു. ഇനി ലേബലിൽ ഉടനെ R ചിഹ്നം ഇടാമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, ഫയൽ ചെയ്ത് കഴിഞ്ഞാൽ TM ചിഹ്നം മാത്രമേ ഉപയോഗിക്കാൻ പാടുള്ളൂ.'), ('A', 'A', 'എപ്പോഴാണ് ആ സർക്കിളിനുള്ളിലെ R ഉപയോഗിക്കാൻ അനുവാദം കിട്ടുന്നത്?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ നടപടികൾ പൂർത്തിയായി സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രമേ R ഉപയോഗിക്കാവൂ.')],
 'ഫയൽ ചെയ്താൽ TM\nരജിസ്റ്റർ ചെയ്താൽ R', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ഉടനെ R ചിഹ്നം ഉപയോഗിക്കുന്നത് നിയമവിരുദ്ധമാണ്. രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടുന്നത് വരെ TM എന്ന് മാത്രമേ ഉപയോഗിക്കാവൂ. നിങ്ങളുടെ ബ്രാൻഡിൽ ഏത് ചിഹ്നമാണ് ഉള്ളത്?',
 cap_en='Using the R symbol right after filing is illegal. Use the TM symbol until you receive the registration certificate. Which symbol are you using on your brand?',
 cap_mg='Trademark file cheytha udane R symbol upayogikkunnathu niyamavirudham aanu. Registration certificate kittunnathu vare TM ennu mathrame upayogikkavoo. Ningalude brandil ethu symbol aanu ullathu?')

duo('tmd115', 'copied_brand', 'A', 'metro', 'ഒബ്ജക്ഷൻ ലെറ്റർ വന്നു.\nബ്രാൻഡ് പേര് മാറുമോ?', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തിട്ട് കുറച്ചു ദിവസമായി. ഇപ്പോൾ ഒബ്ജക്ഷൻ എന്ന് കാണിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അത് പേടിക്കേണ്ട കാര്യമില്ല. മുപ്പത് ദിവസത്തിനുള്ളിൽ കൃത്യമായ മറുപടി നൽകണം.'), ('A', 'A', 'മറുപടി നൽകിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും? ബ്രാൻഡ് പോകുമോ?'), ('V', 'wide', 'മറുപടി നൽകിയില്ലെങ്കിൽ അപേക്ഷ റദ്ദാകും. കൃത്യസമയത്ത് ഒബ്ജക്ഷൻ റിപ്ലൈ നൽകണം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിനുള്ളിൽ മറുപടി', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ പേടിക്കേണ്ടതില്ല. 30 ദിവസത്തിനുള്ളിൽ കൃത്യമായ മറുപടി നൽകിയാൽ മതിയാകും. നിങ്ങളുടെ ട്രേഡ്മാർക്ക് സ്റ്റാറ്റസ് ചെക്ക് ചെയ്തിരുന്നോ?',
 cap_en="Don't panic if you get a trademark objection. You just need to file a reply within 30 days. Have you checked your trademark status lately?",
 cap_mg='Trademark objection vannal pedikkendathilla. 30 divasathinullil krithyamaya marupadi nalkiyal mathiyakum. Ningalude trademark status check cheythirunno?')

duo('tmd116', 'salon_clinic', 'B', 'beach', 'ബ്രാൻഡ് പേര് ജേണലിൽ വന്നു.\nഇനി 4 മാസം കാത്തിരിക്കണം!', [('A', 'wide', 'നിഖിലേ, എന്റെ ബ്രാൻഡ് പേര് ഗവൺമെന്റ് ജേണലിൽ പബ്ലിഷ് ചെയ്തു. ഇനി സർട്ടിഫിക്കറ്റ് കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, ഇനി നാല് മാസം ഓപ്പോസിഷൻ പിരിയഡ് ആണ്. ആരെങ്കിലും എതിർക്കുന്നുണ്ടോ എന്ന് നോക്കും.'), ('A', 'A', 'ആരെങ്കിലും എതിർത്താൽ എന്ത് ചെയ്യും? രജിസ്ട്രേഷൻ തടയുമോ?'), ('V', 'wide', 'അതെ, ആരെങ്കിലും ഓപ്പോസിഷൻ ഫയൽ ചെയ്താൽ അത് നിയമപരമായി നേരിടേണ്ടി വരും.')],
 'ജേണലിൽ വന്നാൽ\n4 മാസം കാത്തിരിക്കണം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പബ്ലിഷ് ചെയ്താൽ 4 മാസത്തെ ഓപ്പോസിഷൻ പിരിയഡ് ഉണ്ട്. ഈ സമയത്ത് ആരും എതിർപ്പൊന്നും അറിയിച്ചില്ലെങ്കിൽ സർട്ടിഫിക്കറ്റ് ലഭിക്കും. നിങ്ങളുടെ അപേക്ഷ ഏത് സ്റ്റേജിലാണ്?',
 cap_en='Once published in the journal, there is a 4-month opposition period. If no one opposes, you get the certificate. What stage is your application at?',
 cap_mg='Trademark journalil publish cheythal 4 masathe opposition period undu. Ee samayathu aarum ethirpponnum ariyichillengil certificate labhikkum. Ningalude apeksha ethu stagilaanu?')

duo('tmd117', 'd2c_brand', 'B', 'rooftop', 'ട്രേഡ്മാർക്ക് എടുത്തു.\nഅത് ആയുഷ്കാലത്തേക്കുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഒരിക്കൽ ട്രേഡ്മാർക്ക് എടുത്താൽ പിന്നെ എന്നും അത് എന്റേതല്ലേ?'), ('V', 'V', 'ആര്യേ, അല്ല, ഒരു ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് പത്ത് വർഷം മാത്രമേ കാലാവധിയുള്ളൂ.'), ('A', 'A', 'പത്ത് വർഷം കഴിഞ്ഞാൽ ഈ പേര് എനിക്ക് നഷ്ടപ്പെടുമോ?'), ('V', 'wide', 'ഇല്ല, പത്ത് വർഷം കൂടുമ്പോൾ ഇത് റിന്യൂ ചെയ്യണം. എങ്കിൽ മാത്രമേ അവകാശം തുടരൂ.')],
 'ട്രേഡ്മാർക്ക് കാലാവധി\n10 വർഷം മാത്രം', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ പത്ത് വർഷത്തേക്ക് മാത്രമേ സാധുതയുള്ളൂ. ഇത് കൃത്യസമയത്ത് റിന്യൂ ചെയ്ത് മുന്നോട്ട് കൊണ്ടുപോകണം. നിങ്ങളുടെ ബ്രാൻഡിന് എത്ര വർഷത്തെ പഴക്കമുണ്ട്?',
 cap_en='Trademark registration is valid for 10 years only. You must renew it periodically to keep the rights. How old is your brand?',
 cap_mg='Trademark registration pathu varshathekku mathrame sadhuthayulloo. Ithu krithyamaya samayathu renew cheythu munnottu kondupokanam. Ningalude brandinu ethra varshathe pazhakkamundu?')
