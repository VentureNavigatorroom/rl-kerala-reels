# nda: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd095', 'founder_pitching', 'B', 'office', 'പിച്ചിൽ NDA ഒപ്പിടില്ലേ?', [('A', 'wide', 'രാഹുലേ, പിച്ചിൽ നിക്ഷേപകോട് NDA ഒപ്പിടാൻ വിസമ്മതിച്ചു.'), ('V', 'V', 'നേഹ, എന്തുകൊണ്ട്? അവൻ അത് ആവശ്യമെന്ന് കരുതുന്നില്ലേ?'), ('A', 'A', 'വാസ്തവം: പല നിക്ഷേപകർ പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിടില്ല.'), ('V', 'wide', 'പിച്ച്\u200cക്ക് ശേഷം മാത്രം രഹസ്യം ഉറപ്പാക്കാം.')],
 'പിച്ച്\u200cക്ക് ശേഷം NDA എടുത്തു\nഅവസരം നഷ്ടമാക്കരുത്', topics.CTAS['nda'][0], theme='crm',
 cap_ml='പിച്ചിൽ NDA ഒപ്പിടാൻ നിക്ഷേപകനെ സമ്മതിപ്പിക്കാൻ പ്രയാസം ഉണ്ടോ? പലരും ഇത് ചെയ്യില്ല, പക്ഷേ നിങ്ങളുടെ ആശയത്തെ സംരക്ഷിക്കാൻ ഇത് സഹായിക്കുന്നു. നിങ്ങൾക്ക് NDA വേണ്ടോ?',
 cap_en='Is getting an investor to sign an NDA at pitch tough? Many skip it, but it protects your idea. Do you need an NDA?',
 cap_mg='Pitch-il investor-ine NDA sign cheyyan kashtam? Many skip it, but it protects your idea. NDA vendiyano?')

duo('ndd096', 'freelancer_nda', 'B', 'rooftop', 'ഫ്രീലാൻസർ NDA എന്തിന്?', [('A', 'wide', 'ശ്യാമേ, പുതിയ പ്രോജക്റ്റിൽ ക്ലയന്റ് NDA ആവശ്യപ്പെട്ടു.'), ('V', 'V', 'ആര്യേ, എന്താണ് ഇതിന്റെ പ്രാധാന്യം?'), ('A', 'A', 'NDA രഹസ്യ വിവരങ്ങൾ സംരക്ഷിക്കുകയും, ലംഘനത്തിൽ ഇൻജങ്ഷൻ നൽകുകയും ചെയ്യുന്നു.'), ('V', 'wide', 'ഒപ്പിട്ടാൽ നിങ്ങളുടെ ഐഡിയ സുരക്ഷിതം.')],
 'ഐഡിയ സംരക്ഷിക്കൂ\nNDA ഒപ്പിടൂ', topics.CTAS['nda'][0], theme='new',
 cap_ml='ഫ്രീലാൻസർക്ക് NDA ആവശ്യപ്പെടുമ്പോൾ എന്താണ് ലക്ഷ്യം? ഇത് രഹസ്യ വിവരങ്ങളും ലംഘനത്തിൽ പരിഹാരവും നൽകുന്നു. നിങ്ങൾക്ക് NDA വേണമോ?',
 cap_en="When a client asks a freelancer for an NDA, what's the goal? It protects secrets and offers injunctions. Do you need one?",
 cap_mg='Client freelancer-ine NDA venam, goal entha? It protects secrets and gives injunctions. NDA venamo?')

