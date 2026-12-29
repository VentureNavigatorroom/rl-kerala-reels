# idea: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd283', 'occasion_products', 'A', 'home', 'ഗിഫ്റ്റ് ബിസിനസിൽ\nസ്ഥിരം കസ്റ്റമർ വരുമോ?', [('A', 'wide', 'അരുണേ, വിശേഷദിവസങ്ങളിൽ മാത്രം ഓർഡർ കിട്ടിയാൽ ബിസിനസ് മുന്നോട്ട് പോകുമോ?'), ('V', 'V', 'സ്നേഹേ, മറ്റുള്ളവർ ഇത് വീണ്ടും വാങ്ങുന്നുണ്ടോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'ഒരിക്കൽ വാങ്ങിയവർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കണം.'), ('V', 'wide', 'റിപ്പീറ്റ് കസ്റ്റമർ ഉണ്ടെങ്കിൽ മാത്രമേ ലാഭം ഉണ്ടാവൂ.')],
 'കസ്റ്റമർ വീണ്ടും വരണം\nഅതാണ് ബിസിനസ്', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് പോലുള്ളവയിൽ സ്ഥിരം കസ്റ്റമർമാരെ ലഭിക്കുന്നുണ്ടോ എന്ന് തുടക്കത്തിലേ ശ്രദ്ധിക്കണം. ഒരു തവണ വാങ്ങിയവർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് നോക്കി ബിസിനസ് പ്ലാൻ ചെയ്യാം. നിങ്ങളുടെ അനുഭവം കമന്റ് ചെയ്യൂ.',
 cap_en='In businesses like gifting, check early if you are getting repeat customers. Plan your business based on whether first-time buyers return. Share your experience in the comments.',
 cap_mg='Gift business polullavayil sthiram customer-mare labhikunnundo ennu thudakkathile sradhikkanam. Oru thavana vangiyavar veendum varunnundo ennu nokki business plan cheyyam. Ningalude anubhavam comment cheyyoo.')

