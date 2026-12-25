# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd059', 'proprietor', 'B', 'rooftop', 'ഉൽപ്പന്നം ഉണ്ടാക്കും മുൻപ് ആളുകളോട്\nചോദിക്കൂ', [('A', 'wide', 'ശ്യാമേ, കോഴിക്കോട്ടെ പുതിയ കട ഉടമ വലിയ സ്റ്റോക്ക് വാങ്ങി വെച്ചു.'), ('V', 'V', 'ആര്യേ, ആളുകൾ ആരും വാങ്ങാൻ വരാതെ സ്റ്റോക്ക് കെട്ടിക്കിടക്കുന്നു.'), ('A', 'A', 'സി ബി ഇൻസൈറ്റ്സ് പഠനം പറയുന്നത് വിപണി ആവശ്യം ഇല്ലാതാവുന്നതാണ് കാരണം.'), ('V', 'wide', 'ആദ്യം ആവശ്യക്കാരുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക.')],
 'ആളുകളോട് ചോദിക്കൂ\nവിപണി കണ്ടെത്തൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='സ്റ്റോക്ക് വാങ്ങും മുൻപ് വിപണിയിൽ ആവശ്യമുണ്ടോ എന്ന് പരിശോധിക്കണം. സി ബി ഇൻസൈറ്റ്സ് പഠനം ഇത് വ്യക്തമാക്കുന്നു. ടിപ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check market need before stocking up, as startup failure studies show. Comment TIPS.',
 cap_mg='Stock vangum munpu marketil avashyamundo ennu parishodhikkuka. Comment TIPS.')

duo('hkd061', 'returnee', 'B', 'metro', 'എംഎസ്എംഇ നിയമപ്രകാരം പണം വൈകിയാൽ\nചെയ്യേണ്ടത്', [('A', 'wide', 'കിരണേ, ഗൾഫിൽ നിന്നും മടങ്ങി വന്നയാൾ ചെറിയ ഉൽപ്പാദന യൂണിറ്റ് തുടങ്ങി.'), ('V', 'V', 'അഞ്ജലീ, കസ്റ്റമർ പണം തരാൻ മാസങ്ങളോളം വൈകിപ്പിക്കുന്നു.'), ('A', 'A', 'എംഎസ്എംഇ നിയമപ്രകാരം നിശ്ചിത ദിവസത്തിനുള്ളിൽ പണം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ പോർട്ടലിൽ പരാതി നൽകാം.')],
 'പണം സമയത്ത് വാങ്ങൂ\nനിയമം അറിയൂ', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ഉദ്യോഗ് രജിസ്ട്രേഷൻ ഉള്ള ചെറുകിട സ്ഥാപനങ്ങൾക്ക് കൃത്യസമയത്ത് പണം ലഭിക്കാൻ നിയമപരമായ മാർഗങ്ങളുണ്ട്. ടിപ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Registered small businesses have legal protection for timely payments under MSME rules. Comment TIPS.',
 cap_mg='Udyam registration ulla stapanangalkku kruthyasayathu panam labhikkunnu. Comment TIPS.')

duo('hkd062', 'proprietor', 'A', 'office', 'വ്യത്യസ്ത ബിസിനസ് അക്കൗണ്ട് വേണമോ?', [('A', 'wide', 'രാഹുലേ, സ്വന്തം അക്കൗണ്ടിലൂടെയാണ് സംരംഭകൻ ബിസിനസ് പണം ഇടപാടുകൾ നടത്തുന്നത്.'), ('V', 'V', 'നേഹ, കണക്കുകൾ പരിശോധിക്കുമ്പോൾ ഇത് വലിയ ആശയക്കുഴപ്പം ഉണ്ടാക്കുന്നു.'), ('A', 'A', 'ബാങ്കുകളും വിദഗ്ധരും സെപ്പറേറ്റ് അക്കൗണ്ട് നിർദ്ദേശിക്കുന്നു.'), ('V', 'wide', 'വ്യക്തിഗത പണവും ബിസിനസ് പണവും എപ്പോഴും മാറ്റി വെക്കുക.')],
 'അക്കൗണ്ട് മാറ്റൂ\nകണക്കുകൾ സൂക്ഷിക്കൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ബിസിനസ് അക്കൗണ്ടും പേഴ്സണൽ അക്കൗണ്ടും വെവ്വേറെ സൂക്ഷിക്കുന്നത് ടാക്സ് കണക്കുകൾ എളുപ്പമാക്കും. ടിപ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keeping business and personal accounts separate makes tax filing easier. Comment TIPS.',
 cap_mg='Business accountum personal accountum vevvere sookshikkuka. Comment TIPS.')

