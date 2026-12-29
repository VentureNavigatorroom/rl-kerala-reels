# idea: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd288', 'build_first', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കി. കസ്റ്റമർ പൂജ്യം.\nഇത് നോക്കൂ.', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ഐഡിയ ഫോണിലെ ആപ്പ് ആക്കി മാറ്റി.'), ('V', 'V', 'നേഹ, പണം ചെലവാക്കി, പക്ഷേ ആരും ഉപയോഗിക്കുന്നില്ല.'), ('A', 'A', 'ആദ്യം ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യണം. സോഷ്യൽ മീഡിയയിൽ യഥാർത്ഥ കസ്റ്റമർ കണ്ടെത്തണം.'), ('V', 'wide', 'ആപ്പ് വേണ്ട. ആദ്യം ഓർഡർ വേണം.')],
 'ഓർഡർ വന്നാൽ\nആപ്പ് നിർമ്മിക്കൂ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='പലരും ആദ്യം ആപ്പ് ഉണ്ടാക്കിയാണ് തുടങ്ങുന്നത്. അത് വലിയ തെറ്റാണ്. യഥാർത്ഥ കസ്റ്റമർ ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്തേ തീരൂ. നിങ്ങളുടെ ബിസിനസ് ഐഡിയ എങ്ങനെയാണ്?',
 cap_en='Many start by building an app first. That is a big mistake. You must test real customer demand. How is your business idea?',
 cap_mg='Palam aap uundakki aan thudangunnu. Athu valiya thettan. Yatharthak customer demand test cheyyanthey thirru. Ningen business idea enngane?')

desk('ivk002', 'build_first', 'A', 'ആപ്പ് പണിയും മുമ്പ്\nഇത് ചെയ്യണം', [('W', 'wide', 'ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുമ്പ് കസ്റ്റമർ കിട്ടുമോ? ഞാൻ എവിടെ തുടങ്ങണം?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നൗഫൽ ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുമ്പ് യഥാർത്ഥ ഓർഡറുകൾ എടുത്തു.'), ('W', 'close', 'ആദ്യം തന്നെ വലിയ പ്ലാറ്റ്\u200cഫോം ഉണ്ടാക്കണ്ടേ?'), ('K', 'panel:phone', 'അവൻ സോഷ്യൽ മീഡിയ വഴി ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യുകയാണ് ചെയ്തത്.'), ('K', 'panel:handshake', 'ബയറെയും സെല്ലറെയും സ്വയം കണക്ട് ചെയ്ത് ആദ്യ ഓർഡറുകൾ മാനുവൽ ആയി ചെയ്തു.'), ('W', 'think:scale', 'ലാഭം കിട്ടുന്നുണ്ടെന്ന് എങ്ങനെ മനസ്സിലാക്കാം?'), ('K', 'panel:growth', 'ഓരോ കസ്റ്റമറെയും നേടാനുള്ള ചെലവും ഓർഡർ വരുമാനവും താരതമ്യം ചെയ്യുക.'), ('K', 'panel:shield', 'തുടക്കത്തിൽ ഫ്രീ ഉദ്യം രജിസ്ട്രേഷനൊപ്പം സോളോ പ്രൊപ്റൈറ്റർഷിപ്പ് മതിയാകും.'), ('W', 'gag:shake', 'ആപ്പ് പണിതു തുടങ്ങും മുമ്പ് ഇത് അറിയണമായിരുന്നു!'), ('K', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ തീരുമാനിക്കട്ടെ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകണോ എന്ന്.'), ('W', 'close', 'വളരെ നന്ദി, വലിയൊരു നഷ്ടം ഒഴിവാക്കിക്കിട്ടി.')],
 'ആപ്പ് വേണ്ട\nഓർഡർ നോക്കൂ', topics.CTAS['idea'][1], example='നൗഫൽ', theme='faq', opener='idea',
 cap_ml='ആപ്പ് നിർമ്മിക്കും മുമ്പ് ഐഡിയ വാലിഡേറ്റ് ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? നൗഫൽ ചെയ്തത് കാണൂ. IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Validate your business idea before building an app. Comment IDEA to learn how.',
 cap_mg='Validate your business idea before building an app.')

