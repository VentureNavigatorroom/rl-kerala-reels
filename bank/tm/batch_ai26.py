# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd145', 'food_brand', 'B', 'rooftop', 'ഫുഡ് ബ്രാൻഡ് തുടങ്ങി,\nലോഹോയിൽ TM ഇട്ടാലോ?', [('A', 'wide', 'ശ്യാമേ, പാക്കറ്റിൽ TM ചിഹ്നം അടിച്ചാൽ പിന്നെ പേര് സേഫ് അല്ലേ?'), ('V', 'V', 'ആര്യേ, ഫയൽ ചെയ്ത ഉടൻ R ചിഹ്നം ഇടാമോ എന്നാണു ചോദിക്കുന്നത്?'), ('A', 'A', 'രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രമേ R ചിഹ്നം ഇടാവൂ.'), ('V', 'wide', 'ഫയലിംഗ് ഘട്ടത്തിൽ TM മാത്രമെ ഉപയോഗിക്കാൻ പാടൊള്ളൂ.')],
 'R ചിഹ്നം ഇടാൻ\nസർട്ടിഫിക്കറ്റ് വേണം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ഉടൻ പാക്കറ്റിൽ R ചിഹ്നം ഉപയോഗിക്കാൻ പറ്റില്ല. സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷം മാത്രമേ അത് ചെയ്യാൻ പാടൊള്ളൂ.\n\nഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='You cannot use the R symbol immediately after filing a trademark. Wait for the certificate. Share this with your business friends.',
 cap_mg='Trademark file cheytha udan packetil R symbol use cheyykaan pattilla. Certificate kittiya sesham mathram cheyyuka. Share cheyyu.')

duo('tmd146', 'salon_clinic', 'B', 'hospital', 'ക്ലിനിക്കിന് പേര് ഇട്ടു,\nട്രേഡ്മാർക്ക് വേണോ?', [('A', 'wide', 'ജോസഫേ, ഞങ്ങളുടെ ക്ലിനിക്കിന്റെ പേര് വേറെ ആരും എടുക്കില്ലല്ലോ.'), ('V', 'V', 'ലക്ഷ്മീ, പിന്നെ എന്തിനാണ് ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ചെയ്യുന്നത്?'), ('A', 'A', 'നാളെ വേറെ ഒരാൾ അതേ പേരിൽ വേറെ സ്ഥലത്ത് തുടങ്ങിയാലോ?'), ('V', 'wide', 'ബിസിനസ് വളരുമ്പോൾ പേര് സംരക്ഷിക്കാൻ ഇത് വേണം.')],
 'പേര് നഷ്ടപ്പെടാതിരിക്കാൻ\nബ്രാൻഡ് രജിസ്റ്റർ ചെയ്യൂ', topics.CTAS['tm'][1], theme='new',
 cap_ml='ക്ലിനിക് അല്ലെങ്കിൽ സലൂൺ ആയാലും പേര് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്ക് ആവശ്യമാണ്. ഇല്ലെങ്കിൽ മറ്റുള്ളവർ അത് ഉപയോഗിച്ചേക്കാം.\n\nഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even for clinics and salons, trademark registration is crucial to protect your name. Share this with your business friends.',
 cap_mg='Clinic allengil salon aayaalum peru samrakshikkan trademark avasyamanu. Share cheyyu.')

duo('tmd147', 'app_founder', 'A', 'metro', 'ആപ്പ് ലോഞ്ച് ചെയ്തു,\nട്രേഡ്മാർക്ക് എന്തിന്?', [('A', 'wide', 'കിരണേ, പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഉണ്ട്, പിന്നെ എന്ത് ട്രേഡ്മാർക്ക്?'), ('V', 'V', 'അഞ്ജലീ, പ്ലേ സ്റ്റോർ നെയിം അല്ലേ നമ്മുടെ ബ്രാൻഡ്?'), ('A', 'A', 'അതല്ല, ആപ്പ് നെയിമും ലോഗോയും ട്രേഡ്മാർക്ക് വഴി രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'ഡിജിറ്റൽ ലോകത്ത് ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ഇത് നിർബന്ധമാണ്.')],
 'ഡിജിറ്റൽ ബ്രാൻഡിനും\nവേണം ട്രേഡ്മാർക്ക്', topics.CTAS['tm'][1], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഉണ്ടെങ്കിലും ബ്രാൻഡ് നെയിം സുരക്ഷിതമാക്കാൻ ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ആവശ്യമാണ്.\n\nഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even if your app is on the Play Store, trademark registration is needed to secure your brand. Share this with your friends.',
 cap_mg='Play store-il app undengilum brand name secure cheykaan trademark avasyamanu. Share cheyyu.')

duo('tmt150', 'food_brand', 'B', 'classroom', '3 കാര്യം:\nട്രേഡ്മാർക്ക് അപേക്ഷ', [('A', 'wide', 'ആദർശേ, ട്രേഡ്മാർക്ക് അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ കാര്യങ്ങളാണ് നമ്മൾ പ്രധാനമായി നോക്കേണ്ടത്?'), ('A', 'A', 'ശരിയായ ക്ലാസ്സ് തിരഞ്ഞെടുക്കൽ, ലോഗോ പരിശോധന, ഒബ്ജക്ഷൻ നിരീക്ഷണം.'), ('V', 'wide', 'ഇവ മൂന്നും കൃത്യമായാൽ ബ്രാൻഡ് സുരക്ഷിതമാക്കാം.')],
 'ശരിയായ ക്ലാസ്സിൽ\nട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യൂ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുമ്പോൾ ശരിയായ ക്ലാസ്സുകൾ തിരഞ്ഞെടുക്കാനും, ലോഗോ പരിശോധിക്കാനും പ്രത്യേകം ശ്രദ്ധിക്കുക.\n\nഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Choose the right classes and check your logo carefully while filing a trademark. Share this with your friends.',
 cap_mg='Trademark file cheyyumbol sariyaaya class theranjedukka. Share cheyyu.')

