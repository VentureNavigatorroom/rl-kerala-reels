# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd086', 'proprietor', 'A', 'rooftop', 'കയ്യിൽ ക്യാഷ് ബഫർ ഉണ്ടോ നോക്കൂ', [('A', 'wide', 'ശ്യാമേ, പെട്ടെന്ന് പണം തീർന്നുപോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ആര്യേ, ചെറിയ ബിസിനസുകൾ എങ്ങനെയാണ് പിടിച്ചുനിൽക്കുന്നത്?'), ('A', 'A', 'ജെപി മോർഗൻ ചേസ് ഇൻസ്റ്റിറ്റ്യൂട്ട് പഠനം പറയുന്നു.'), ('V', 'wide', 'ഭക്ഷണശാലകൾക്ക് ശരാശരി പതിനാറ് ദിവസത്തെ ക്യാഷ് മാത്രമാണുള്ളത്.')],
 'കയ്യിൽ കരുതണം\nമതിയായ ക്യാഷ് ബഫർ', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ചെറിയ ബിസിനസുകൾക്ക് ആവശ്യമായ ക്യാഷ് ബഫർ വളരെ പ്രധാനമാണ്. ജെപി മോർഗൻ ചേസ് പഠനം ഇക്കാര്യം ചൂണ്ടിക്കാണിക്കുന്നു.',
 cap_en='Maintaining a healthy cash buffer is critical for small businesses to survive unexpected slow periods.',
 cap_mg='Cash buffer illathathu cheriya businessukalkku veezhcha undakkam. JP Morgan study ithu parayunnu.')

duo('hkd090', 'women_founder', 'B', 'home', 'എംഎസ്എംഇ നിയമപ്രകാരം പണം വൈകിയാൽ', [('A', 'wide', 'അരുണേ, ഉൽപ്പന്നങ്ങൾ നൽകിയിട്ടും പണം തരാൻ വൈകിയാലോ?'), ('V', 'V', 'സ്നേഹേ, ചെറുകിട സംരംഭകർക്ക് ഇതിൽ നിയമപരമായ പരിഹാരമുണ്ട്.'), ('A', 'A', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് ഈ നിയമം ബാധകമാണ്.'), ('V', 'wide', 'നിർദ്ദിഷ്ട ദിവസത്തിനകം പണം നൽകിയില്ലെങ്കിൽ പലിശ ലഭിക്കും.')],
 'നിയമപരമായ പരിഹാരം\nഉറപ്പായും തേടുക', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ എടുത്ത ചെറുകിട സംരംഭകർക്ക് പേയ്മെന്റ് വൈകിയാൽ നിയമപരമായ നടപടികൾ സ്വീകരിക്കാം.',
 cap_en='Udyam registered micro and small suppliers are protected against delayed payments under MSME laws.',
 cap_mg='Udyam registered suppliers-ku delayed payments-ethire niyamaparamaaya pariharam undu.')

duo('hkt091', 'proprietor', 'A', 'office', '3 കാര്യം: എൻക്വയറി മറുപടി വേഗത്തിൽ\nനൽകൂ', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ മെസ്സേജ് അയച്ചാൽ ഉടൻ മറുപടി നൽകാറുണ്ടോ?'), ('V', 'V', 'നേഹ, മണിക്കൂറുകൾ വൈകിയാൽ കസ്റ്റമർ നഷ്ടപ്പെടാം.'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം ഇത് തെളിയിക്കുന്നുണ്ട്.'), ('V', 'wide', 'ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ അവസരങ്ങൾ ഏഴ് മടങ്ങ് കൂടും.')],
 'വേഗത്തിലുള്ള മറുപടി\nവിജയം ഇരട്ടിയാക്കും', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='എൻക്വയറികൾക്ക് വേഗത്തിൽ മറുപടി നൽകുന്നത് വിൽപ്പന സാധ്യതകൾ വർദ്ധിപ്പിക്കും. ഹാർവാർഡ് പഠനം ഇത് വ്യക്തമാക്കുന്നു.',
 cap_en='Responding to customer enquiries within the hour dramatically increases your chances of converting them.',
 cap_mg='Enquiries-ku vegathil marupadi nalkuka. Harvard study ithu shari vakkunnu.')

desk('hkk007', 'proprietor', 'A', 'സ്റ്റോക്ക് വാങ്ങുന്നതിന് മുൻപ്\nആളുകളോട് ചോദിക്കാമോ?', [('W', 'wide', 'സ്റ്റോക്ക് വാങ്ങുന്നതിന് മുൻപ് ആളുകളോട് ചോദിക്കാതിരുന്നാൽ കട പൂട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നൗഫൽ ചെയ്തതുപോലെ നീ തന്നെ വിപണി അറിയണം.'), ('W', 'close', 'അത് എന്ത് വിപണി പഠനമാണ്? ഒന്ന് വിശദമായി പറ.'), ('K', 'panel:rejected', 'സ്റ്റാർട്ടപ്പ് പരാജയത്തിന്റെ പ്രധാന കാരണം ആവശ്യക്കാരില്ലായ്മ എന്ന് പഠനം പറയുന്നു.'), ('K', 'panel:shop', 'പലരും ആവശ്യക്കാർ ഉണ്ടോ എന്ന് നോക്കാതെയാണ് പുതിയ സാധനങ്ങൾ വാങ്ങുന്നത്.'), ('W', 'think:idea', 'ഞാൻ വാങ്ങിയ സ്റ്റോക്ക് ഒക്കെ ആളുകൾ ചോദിക്കുമോ?'), ('K', 'panel:tick', 'ഉൽപ്പന്നം ഉണ്ടാക്കും മുൻപ് യഥാർത്ഥ ഉപഭോക്താക്കളോട് സംസാരിക്കുക.'), ('K', 'panel:growth', 'വിപണിയിലെ ആവശ്യകത മനസ്സിലാക്കി മാത്രം സ്റ്റോക്ക് കൈവശം വെക്കുക.'), ('W', 'gag:papers', 'എന്റെ പഴയ സ്റ്റേറ്റ്\u200cമെന്റ് ഒക്കെ ഒന്ന് പരിശോധിക്കണം!'), ('K', 'react:laugh', 'ആളുകളുടെ ആവശ്യം അറിഞ്ഞു മാത്രം ബിസിനസ് ചെയ്യുക.'), ('W', 'close', 'ഇനി ഈ അബദ്ധം ഞാൻ വരുത്തില്ല.')],
 'ആളുകളോട് ചോദിക്കൂ\nസ്റ്റോക്ക് വാങ്ങൂ', topics.CTAS['hacks'][0], example='നൗഫൽ', theme='faq', opener='shop',
 cap_ml='ഉൽപ്പന്നം ഉണ്ടാക്കും മുൻപ് ആളുകളോട് ചോദിക്കൂ. വിപണിയിൽ ആവശ്യക്കാരില്ലാത്തതാണ് പ്രധാന പരാജയകാരണമെന്ന് ഒരു പഠനം പറയുന്നു.',
 cap_en='Talk to customers before stocking up. In a study of failed startups, no market need was the top reason cited.',
 cap_mg='സ്റ്റോക്ക് വാങ്ങും മുൻപ് ആളുകളോട് ചോദിക്കണം; ആവശ്യക്കാരില്ലായ്മയാണ് പ്രധാന പരാജയകാരണം.')

