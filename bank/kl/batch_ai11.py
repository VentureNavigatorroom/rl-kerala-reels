# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd061', 'home_office', 'A', 'home', 'ഓഫീസ് വീടിന്റെ ഭാഗമായാലും ലൈസൻസ് വേണം', [('A', 'wide', 'അരുണേ, ഞാൻ വീട്ടിലിരുന്നാണ് ഓഫീസ് നടത്തിയത്.'), ('V', 'V', 'സ്നേഹേ, അതിനും ലോക്കൽ ബോഡി ലൈസൻസ് വേണോ?'), ('A', 'A', 'വീട്ടിലായാലും ബിസിനസ് ചെയ്യുന്ന സ്ഥലത്തിന് ലൈസൻസ് വേണം.'), ('V', 'wide', 'പഞ്ചായത്ത് അല്ലെങ്കിൽ കോർപ്പറേഷൻ അനുമതി തേടുക.')],
 'വീട്ടിലെ ഓഫീസിനും\nലോക്കൽ ബോഡി ലൈസൻസ്', topics.CTAS['kl'][0], theme='new',
 cap_ml='വീട്ടിൽ ഓഫീസ് തുടങ്ങിയാലും ലോക്കൽ ബോഡി ലൈസൻസ് നിർബന്ധമാണ്. പഞ്ചായത്ത് അല്ലെങ്കിൽ കോർപ്പറേഷനിൽ നിന്ന് അനുമതി വാങ്ങണം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Even for a home office, a local body license is mandatory. You must get permission from the panchayat or corporation. Share this with others too.',
 cap_mg='Veettil office thudangiyalum local body license nirbandham aanu. Panchayat allengil corporation-il ninnu anumati vanganam. Indhu mattullavarikku share cheyyoo.')

duo('lcd062', 'no_staff_shop', 'B', 'rooftop', 'കട തുടങ്ങി അറുപത് ദിവസം കഴിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ കട തുറന്നിട്ട് രണ്ട് മാസം കഴിഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കാൻ വൈകിയോ?'), ('A', 'A', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'ഇനി വൈകാതെ ഓൺലൈൻ വഴി അപേക്ഷിക്കുക.')],
 'അറുപത് ദിവസത്തിനകം\nഷോപ്സ് ആക്ട് എടുക്കണം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുത്തിരിക്കണം. എൽസിഎഎസ് പോർട്ടൽ വഴി ഓൺലൈനായി ഇത് ചെയ്യാം. പുതിയതായി കട തുടങ്ങിയ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='You must get Shops Act registration within sixty days of starting a shop. This can be done online through the LCAS portal. Send this to a friend who started a new shop.',
 cap_mg='Kada thudangi arupathe divasathinakam Shops Act registration eduthirikanam. LCAS portal vazhi online-ayi idhu cheyyam. Puthiyayi kada thudangiya friend-nnu idhu ayachu kodukku.')
