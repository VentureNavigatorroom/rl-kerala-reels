# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied301', 'spice_trade', 'A', 'home', 'കുരുമുളക് കയറ്റുമതി ചെയ്യാൻ ഐഇസി കോഡ്', [('A', 'wide', 'അരുണേ, യൂറോപ്പിലേക്ക് സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റി അയക്കണം.'), ('V', 'V', 'സ്നേഹേ, ഒരു ബിസിനസിന് എത്ര കോഡുകൾ ആവശ്യമുണ്ട്?'), ('A', 'A', 'ഒരു പാൻ കാർഡിന് ഒരു കോഡ് മാത്രമാണ് ലഭിക്കുക.'), ('V', 'wide', 'ബാങ്ക് ഇടപാടുകൾക്കും കസ്റ്റംസിനും ഇത് ഉപയോഗിക്കാം.')],
 'ഒരു പാൻ കാർഡിന്\nഒരു കോഡ് മാത്രം', topics.CTAS['iec'][1], theme='faq',
 cap_ml='സുഗന്ധവ്യഞ്ജനങ്ങൾ വിദേശത്തേക്ക് അയക്കുമ്പോൾ ഒരു ബിസിനസിന് എത്ര കോഡുകൾ ആവശ്യമാണെന്ന് അറിയാമോ?',
 cap_en="How many codes can a business have for exporting spices? Let's check the rules.",
 cap_mg='സുഗന്ധവ്യഞ്ജനങ്ങൾ കയറ്റി അയക്കാൻ ഒരു പാൻ കാർഡിന് എത്ര കോഡ് കിട്ടും?')

duo('ied302', 'handicraft_export', 'A', 'metro', 'ഈ വർഷം കയറ്റുമതി ഇല്ലാതിരുന്നാൽ കോഡ്', [('A', 'wide', 'കിരണേ, ഈ വർഷം വിദേശത്തേക്ക് ഒരു ഷിപ്പ്മെന്റും ചെയ്തില്ല.'), ('V', 'V', 'അഞ്ജലീ, കൈവശമുള്ള കോഡ് റദ്ദാക്കപ്പെടുമോ?'), ('A', 'A', 'ഇല്ല, എങ്കിലും വർഷത്തിൽ ഒരിക്കൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഏപ്രിൽ മുതൽ ജൂൺ മാസത്തിനുള്ളിൽ പോർട്ടലിൽ ചെയ്യണം.')],
 'വർഷത്തിൽ ഒരിക്കൽ\nകോഡ് അപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['iec'][0], theme='crm',
 cap_ml='ഈ വർഷം കയറ്റുമതി ഒന്നും ചെയ്തില്ലെങ്കിൽ കൈവശമുള്ള കോഡ് എന്ത് ചെയ്യണം? അപ്ഡേറ്റ് ചെയ്യേണ്ട സമയമാണിത്.',
 cap_en='Did not have any shipments this year? Here is what you need to do with your active code.',
 cap_mg='ഈ വർഷം ഷിപ്പ്മെന്റുകൾ ഒന്നും ഇല്ലെങ്കിൽ കോഡ് അപ്ഡേറ്റ് ചെയ്യേണ്ടത് എപ്പോഴാണ്?')
