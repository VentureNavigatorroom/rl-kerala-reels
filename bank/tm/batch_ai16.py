# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd091', 'd2c_brand', 'A', 'home', 'ട്രേഡ്മാർക്ക് ഫൈൽ ചെയ്തു, തീർന്നു.', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ ബ്രാൻഡ് നാമം ട്രേഡ്മാർക്കിൽ ഫൈൽ ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, ഇനി ഉടനെ ലേബലിൽ ആർ ചിഹ്നം ഇടാമോ?'), ('A', 'A', 'ഇല്ല, രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രമേ ആർ ചിഹ്നം ഇടാവൂ.'), ('V', 'wide', 'അതിന് മുമ്പ് ടിഎം ചിഹ്നം മാത്രമാണ് ഉപയോഗിക്കേണ്ടത്.')],
 'സർട്ടിഫിക്കറ്റ് കിട്ടും വരെ;\nആർ ചിഹ്നം ഇടരുത്.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടും മുമ്പ് ലേബലിൽ ആർ ചിഹ്നം ഉപയോഗിക്കുന്നത് തെറ്റാണ്. ഫൈൽ ചെയ്ത ഉടനെ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം. ഈ നിയമം ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='Using the R symbol before getting the registration certificate is wrong. You can use the TM symbol after filing. Did you know this rule?',
 cap_mg='രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടും മുമ്പ് ലേബലിൽ ആർ ചിഹ്നം ഉപയോഗിക്കുന്നത് തെറ്റാണ്. ഫൈൽ ചെയ്ത ഉടനെ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം. ഈ നിയമം ശ്രദ്ധിച്ചിരുന്നോ?')

duo('tmd094', 'copied_brand', 'A', 'metro', 'ജേണലിൽ വന്ന പരസ്യം കണ്ടുപിടിക്കുക.', [('A', 'wide', 'കിരണേ, നമ്മുടെ ബ്രാൻഡ് പേര് വേറെ ഒരാൾ ജേണലിൽ കൊടുത്തു.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനെതിരെ എതിർപ്പ് അറിയിക്കാൻ എത്ര സമയമുണ്ട്?'), ('A', 'A', 'ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച് നാല് മാസത്തിനകം എതിർക്കാം.'), ('V', 'wide', 'ഈ സമയം കഴിഞ്ഞാൽ പിന്നെ അവകാശവാദം ബുദ്ധിമുട്ടാകും.')],
 'ജേണൽ വന്നാൽ;\nനാല് മാസം സമയം.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച തീയതി മുതൽ നാല് മാസത്തിനകം എതിർപ്പ് അഥവാ ഓപ്പോസിഷൻ ഫൈൽ ചെയ്യാം. ഈ സമയം വളരെ പ്രധാനമാണ്. ഇതുവരെ ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='You can file an opposition within four months of journal publication. This timeline is crucial. Have you been tracking this?',
 cap_mg='ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച തീയതി മുതൽ നാല് മാസത്തിനകം എതിർപ്പ് അഥവാ ഓപ്പോസിഷൻ ഫൈൽ ചെയ്യാം. ഈ സമയം വളരെ പ്രധാനമാണ്. ഇതുവരെ ശ്രദ്ധിച്ചിരുന്നോ?')
