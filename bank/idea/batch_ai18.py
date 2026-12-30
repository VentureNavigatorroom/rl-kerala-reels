# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd295', 'marketplace_idea', 'B', 'home', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആപ്പ്\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ ആപ്പ് നിർമ്മിക്കാൻ ലക്ഷങ്ങൾ ചെലവാക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ആപ്പ് പണിത ശേഷം കസ്റ്റമേഴ്സ് ആരും വന്നില്ലെങ്കിലോ?'), ('A', 'A', 'ആദ്യം ആപ്പ് വേണ്ട, ഒരു ഫേസ്ബുക്ക് പോസ്റ്റ് മതി.'), ('V', 'wide', 'കൈകൊണ്ട് ഓർഡറുകൾ എടുത്തു നോക്കൂ.')],
 'ആപ്പ് പണിയും മുൻപ്\nകൈകൊണ്ട് ടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആദ്യം ആപ്പ് നിർമ്മിക്കേണ്ടതില്ല. ആദ്യ ഓർഡറുകൾ നേരിട്ട് കൈകൊണ്ട് കണക്ട് ചെയ്തു നോക്കൂ. പുതിയ ഐഡിയകൾ ചിന്തിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="You don't need an app first for a marketplace idea. Handle the first orders by hand. Send this to friends who are building new ideas.",
 cap_mg='Marketplace ideakku aadyam app nirmikkendathilla. First orders nerittu kaykondu connect cheythu nokku. Send this to friends who are building new ideas.')

duo('ivd297', 'career_switch', 'B', 'classroom', 'ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം മതിയോ?', [('A', 'wide', 'ആദർശേ, ബിസിനസ് തുടങ്ങാൻ ആദ്യം ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം.'), ('V', 'V', 'നിമ്മീ, ഇത് തികച്ചും സൗജന്യമായ സർക്കാർ പോർട്ടലാണ്.'), ('A', 'A', 'എന്നാൽ ഇതിന് പ്രത്യേക നിയമപരമായ വ്യക്തിത്വമില്ല.'), ('V', 'wide', 'വ്യക്തിഗത ഉത്തരവാദിത്തം ഇതിൽ കൂടെയുണ്ടാകും.')],
 'ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കൂ\nഉത്തരവാദിത്തം അറിയുക', topics.CTAS['idea'][1], theme='new',
 cap_ml='സൗജന്യമായ ഉദ്യം രജിസ്ട്രേഷൻ ഉപയോഗിച്ച് ബിസിനസ് തുടങ്ങാം. എന്നാൽ നിയമപരമായ ഉത്തരവാദിത്തങ്ങൾ അറിഞ്ഞിരിക്കണം. ഈ വിവരം പുതിയ സംരംഭകരുമായി പങ്കുവെക്കൂ.',
 cap_en='You can start a business with free Udyam registration, but know your legal liability. Share this with new entrepreneurs.',
 cap_mg='Soujanyamaya Udyam registration upayogichu business thudangam. Ennal niyamaparamaaya uthavarathithangal arinjirikkanam. Share this with new entrepreneurs.')

