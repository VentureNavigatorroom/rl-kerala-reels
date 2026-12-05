# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud081', 'tech_founder', 'B', 'office', 'ഡീപ് ടെക് കമ്പനിക്ക്\nആയുസ്സ് 20 വർഷം', [('A', 'wide', 'രാഹുലേ, പത്ത് വർഷം കഴിഞ്ഞാൽ സർട്ടിഫിക്കറ്റ് പോകുമോ?'), ('V', 'V', 'നേഹ, ഇൻകോർപ്പറേഷൻ കഴിഞ്ഞുള്ള കാലമാണ് നോക്കുന്നത്.'), ('A', 'A', 'ഡീപ് ടെക് ആണെങ്കിൽ അത് ഇരുപത് വർഷമാണ്.'), ('V', 'wide', 'കൃത്യമായ കാലപരിധി മനസ്സിലാക്കി മുന്നോട്ട് പോവുക.')],
 'കാലപരിധി അറിയുക\nപ്രവർത്തനം തുടരുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ആയുസ്സ് എത്രയെന്ന് അറിയാമോ? ഡീപ് ടെക് സംരംഭങ്ങൾക്ക് ഇരുപത് വർഷം വരെയാണ് കാലാവധി. നിങ്ങളുടെ സംരംഭം ഏത് വിഭാഗത്തിലാണ്?',
 cap_en='Did you know the age limit for recognition? For deep tech, it is twenty years. What category does your venture belong to?',
 cap_mg='Kampaniyude ayuss ethreyenn ariyamoo? Deep tech sanrambhangalk irupathu varsham vareyaanu kaalavadhi. Ningalude sanrambham ethu vibhaagathilaanu?')

duo('ut085', 'student_founder', 'B', 'office', '3 കാര്യം:\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, സംരംഭം തുടങ്ങുമ്പോൾ പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ.'), ('V', 'V', 'നേഹ, ഒന്ന്, ശരിയായ ബിസിനസ് ഘടന തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ട്, കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.'), ('V', 'wide', 'മൂന്ന്, നിയമപരമായ വ്യവസ്ഥകൾ പാലിക്കുക.')],
 'വിവരങ്ങൾ അറിയുക\nവിജയം നേടുക', topics.CTAS['sui'][0], theme='tip',
 cap_ml='സംരംഭം വിജയകരമായി മുന്നോട്ട് കൊണ്ടുപോകാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. എന്തൊക്കെയാണെന്ന് ഈ വീഡിയോയിലൂടെ മനസ്സിലാക്കാം.',
 cap_en='Note three important things to run your venture successfully. Let us understand what they are through this video.',
 cap_mg='Sanrambham vijayakaramaayi munnott kondupokaan moonnu pradhaana kaaryangal shraddhikkuka. Enthokkeayaanenn ee videyoode manassilaakaam.')

toon('ux14', 'grant_seeker', 'B', {'A': 'വാസു', 'B': 'അമ്മൂമ്മ', 'C': 'അമൽ'}, 'ടേൺഓവർ കുടുകൂടി.\nപരിധി കഴിഞ്ഞു.\nഡി.പി.ഐ.ഐ.ടി നിലനിൽക്കുമോ?', [('A', 'അമ്മൂമ്മേ, ഞങ്ങളുടെ വിറ്റുവരവ് ഇത്തവണ കൂടി.'), ('B', 'വാസു, ഏത് വർഷവും വിറ്റുവരവ് നിശ്ചിത പരിധി കടക്കാൻ പാടില്ല.'), ('A', 'പരിധി കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും?'), ('B', 'അംഗീകാരം റദ്ദാകാൻ സാധ്യതയുണ്ട്, കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 {'title': 'വിറ്റുവരവ് പരിധി', 'rows': [('പരിശോധന', 'ഓരോ വർഷവും'), ('കണക്കുകൾ', 'കൃത്യമായി വെക്കുക'), ('നിബന്ധന', 'പരിധി പാലിക്കുക')], 'total': ('വിറ്റുവരവ്', 'ശ്രദ്ധിക്കുക')},
 ['വിറ്റുവരവ് പരിധി പരിശോധിക്കുക.', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.'],
 'വിറ്റുവരവ് ശ്രദ്ധിക്കുക.\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['sui'][0], mentor='B', series='വാസുവിന്റെ കയർ മെഷീൻ', ep=14, next='അടുത്ത സീസൺ', scene='shop', theme='faq',
 cap_ml='വാസുവിന്റെ കയർ മെഷീൻ, എപ്പിസോഡ് 14: വിറ്റുവരവ് പരിധിയെക്കുറിച്ച് അമ്മൂമ്മ പറയുന്നു. ഇത് മനസ്സിലാക്കൂ.',
 cap_en='Vasuvinte Coir Machine, episode 14: Ammumma explains turnover limits. Understand this.',
 cap_mg='Vasuvinte Coir Machine, episode 14: Turnover limit parriyu ammumma parayunnu.')

