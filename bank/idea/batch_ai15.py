# idea: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd284', 'side_project', 'A', 'office', 'ജോലി വിട്ടോ? ആദ്യം ഇത് ചെയ്യൂ', [('A', 'wide', 'രാഹുലേ, ജോലി വൈകുന്നേരം തന്നെ വിട്ട് ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ.'), ('V', 'V', 'നേഹ, അത്ര വേഗമല്ല. ആദ്യം ഇത് നോക്കണം.'), ('A', 'A', 'സൈഡ് പ്രൊജക്ട് ആക്കി വെക്കൂ. യഥാർത്ഥ ഓർഡർ കിട്ടിയോ അറിയാൻ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡർ വന്നിട്ട് മാത്രം തീരുമാനിക്കൂ.')],
 'സൈഡ് പ്രൊജക്റ്റ് ആക്കി\nടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ജോലി വിട്ട് ബിസിനസ് തുടങ്ങുന്നതിന് മുൻപ് ഒരു നിമിഷം ചിന്തിക്കൂ.\nസൈഡ് പ്രൊജക്ട് ആക്കി യഥാർത്ഥ ഓർഡർ കിട്ടിയോ അറിയാൻ പറ്റും.\nനിങ്ങളുടെ പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='Thinking of quitting your job to start a business? Pause.\nTest it as a side project to see if real orders come in.\nWhat is your plan?',
 cap_mg='Job quit karun business start cheyyan plan? Oru nimisham chintichu.\nSide project aakki real order kittiyu aniyun parrum.\nNingalude plan engane?')

duo('ivd286', 'build_first', 'A', 'rooftop', 'ആപ്പ് നിർമ്മിച്ചു. ഓർഡർ പൂജ്യം', [('A', 'wide', 'ശ്യാമേ, ആപ്പ് തയ്യാറായി. പക്ഷേ ഒരു ഓർഡർ പോലുമില്ല.'), ('V', 'V', 'ആര്യേ, എന്താണ് തെറ്റ്?'), ('A', 'A', 'ആദ്യം വാപ്പറും സെല്ലറും തനിനിവസ്സിൽ ബന്ധപ്പെടുത്തണം.'), ('V', 'wide', 'ആപ്പ് അല്ല, സ്കില്ലാണ് ആദ്യം വേണ്ടത്.')],
 'ആപ്പ് അല്ല,\nസ്കിൽ ആണ്', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ആപ്പ് ഉണ്ടാക്കി വെച്ചു. പക്ഷേ കുറച്ചും ഓർഡർ ഇല്ല.\nപ്രശ്നം ആപ്പിലല്ല. ആദ്യം കൈകൊണ്ട് ഓർഡർ എടുക്കണം.\nനിങ്ങളുടെ ആപ്പിന് ഓർഡർ കിട്ടിയോ?',
 cap_en='App is ready. But no orders.\nThe problem is not the app. You must take orders manually first.\nDid your app get orders?',
 cap_mg='App ready aayiddu. Pakshe kurachum order illa.\nPrashnam appilla. Adyanu kaikorndu order endukkanam.\nNingalude appil order kittiyu?')

duo('ivt287', 'side_project', 'B', 'gym', '3 കാര്യം: ആപ്പ് നിർമ്മിക്കും മുൻപ്', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് 3 കാര്യം ചെയ്യൂ.'), ('V', 'V', 'റിയാ, എന്തൊക്കെ?'), ('A', 'A', 'ഒരു നിഷ് മാത്രം. സോഷ്യൽ മീഡിയയിൽ ടെസ്റ്റ് ചെയ്യൂ. കൈകൊണ്ട് ഓർഡർ എടുക്കൂ.'), ('V', 'wide', 'ഓർഡർ കിട്ടിയതിനു ശേഷം മാത്രം ആപ്പ്.')],
 'ഓർഡർ കിട്ടിയതിനു ശേഷം\nമാത്രം ആപ്പ്', topics.CTAS['idea'][0], theme='tip',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഈ 3 കാര്യം ചെയ്യൂ.\nഒരു നിഷ്, സോഷ്യൽ മീഡിയ ടെസ്റ്റ്, കൈകൊണ്ട് ഓർഡർ.\nഓർഡർ കിട്ടിയതിനു ശേഷം മാത്രം ആപ്പ് ചെയ്യൂ.\nനിങ്ങൾ ഇപ്പോൾ ഏത് ഘട്ടത്തിലാണ്?',
 cap_en='Do these 3 things before building an app.\nOne niche, social media test, manual orders.\nBuild the app only after getting orders.\nWhich stage are you at now?',
 cap_mg='App nirminikkunna muppu idu 3 kariam cheyyu.\nOne niche, social media test, manual orders.\nOrder kittiyundu muppu matrom app cheyyu.\nNingal ippo ethai thathanil?')

