# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd227', 'insta_only', 'B', 'library', '3 കാര്യം:\nവെബ്സൈറ്റ് ചെയ്യും മുമ്പ്\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'അനൂപേ, വെബ്സൈറ്റ് ഉണ്ടാക്കാൻ തയാറെടുക്കുകയാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തൊക്കെയാണ് ആദ്യം നോക്കേണ്ടത്?'), ('A', 'A', 'മൊബൈൽ ഫ്രെൻഡ്ലി ആണോ എന്ന് നോക്കണം.'), ('V', 'wide', 'ബിസിനസ് പേരിൽ തന്നെ ഡൊമെയ്ൻ വേണം.')],
 'വെബ്സൈറ്റ് പണിയും മുമ്പ്\nഈ മൂന്ന് കാര്യം നോക്കൂ', topics.CTAS['web'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മിക്കുന്നതിന് മുൻപ് എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം? മൊബൈൽ ഫ്രെൻഡ്ലി ആയിരിക്കേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the key things to check before building a website for your business? Drop your questions in the comments.',
 cap_mg='Website cheyyum munpu enthellam sradhikkanam? Mobile friendly aayirikkanathu enthukonda mukhyam? Ningalude doubts comment cheyyu.')

duo('wbd228', 'service_business', 'A', 'home', 'ആപ്പ് വേണോ\nഅതോ വെബ്സൈറ്റ്\nആദ്യം വേണ്ടത്?', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങുമ്പോൾ ആപ്പ് വേണമെന്നാണ് ആഗ്രഹം.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ആദ്യം ചെറിയ വെബ്സൈറ്റ് അല്ലെങ്കിൽ എംവിപി ചെയ്യാം.'), ('V', 'wide', 'ആവശ്യത്തിന് അനുസരിച്ച് ആപ്പിലേക്ക് മാറാം.')],
 'ചെറിയ രീതിയിൽ തുടങ്ങി\nവളർച്ചയിലേക്ക് നീങ്ങാം', topics.CTAS['web'][0], theme='crm',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യം ആപ്പ് വേണോ വെബ്സൈറ്റ് വേണോ? ഏറ്റവും ചെറിയ പതിപ്പിൽ എങ്ങനെ തുടങ്ങാം? വെബ്സൈറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Should you build an app or a website first when starting a business? Start small and scale up. Comment WEBSITE.',
 cap_mg='Business thudangumbol app ano website ano adhyam cheyyendathu? Cheriya alavil thudangi engane valartham? Comment WEBSITE.')
