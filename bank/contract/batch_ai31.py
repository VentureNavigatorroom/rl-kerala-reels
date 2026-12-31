# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd179', 'vendor_deal', 'B', 'library', 'സപ്ലയറുമായുള്ള കരാറിൽ എന്തൊക്കെ\nതീരുമാനിക്കണം', [('A', 'wide', 'അനൂപേ, സാധനങ്ങൾ എപ്പോൾ കിട്ടും എന്ന് നോക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഗുണനിലവാരം കുറഞ്ഞാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'വിലയും നൽകേണ്ട തീയതിയും കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'വ്യക്തമായ വ്യവസ്ഥകൾ നഷ്ടം ഒഴിവാക്കും.')],
 'സപ്ലയർ കരാർ സൂക്ഷിക്കുക\nനഷ്ടം ഒഴിവാക്കാൻ', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയർ കരാറിൽ ഡെലിവറി സമയവും വിലയും വ്യക്തമായി എഴുതണം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Supplier agreements must have clear delivery terms and prices. Send this to a business friend.',
 cap_mg='Supplier kararin delivery timeum vilayum ezhuthanam. Send this to your business partner.')

duo('kcd180', 'staff_contract', 'A', 'rooftop', 'ജീവനക്കാരെ നിയമിക്കുമ്പോൾ\nകരാർ വേണം', [('A', 'wide', 'ശ്യാമേ, ജോലിയുടെ ഉത്തരവാദിത്തങ്ങൾ എന്തൊക്കെ?'), ('V', 'V', 'ആര്യേ, ശമ്പളവും മറ്റ് ആനുകൂല്യങ്ങളും എന്ത്?'), ('A', 'A', 'രഹസ്യസ്വഭാവം സൂക്ഷിക്കാൻ വ്യവസ്ഥകൾ വേണം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വിവരങ്ങൾ സുരക്ഷിതമായിരിക്കും.')],
 'നിയമനങ്ങൾ കൃത്യമാക്കുക\nവ്യക്തമായ കരാറിലൂടെ', topics.CTAS['contract'][0], theme='new',
 cap_ml='സ്റ്റാഫ് നിയമനത്തിന് കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അത്യാവശ്യമാണ്. ഈ റീൽ പുതിയ സംരംഭകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Proper employment agreements protect your business. Share this with someone hiring staff.',
 cap_mg='Staff appointment letter is very important. Send this reel to someone hiring people.')

duo('kcd181', 'vendor_deal', 'B', 'office', 'സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാത്ത\nകരാർ സാധുവാണോ', [('A', 'wide', 'രാഹുലേ, കേരള സ്റ്റാമ്പ് ആക്ട് നിയമങ്ങൾ അറിയാമോ?'), ('V', 'V', 'നേഹ, ശരിയായ സ്റ്റാമ്പ് ഡ്യൂട്ടി നൽകണം.'), ('A', 'A', 'ഇല്ലാത്ത പക്ഷം തെളിവായി സ്വീകരിക്കില്ല.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പാലിക്കുക.')],
 'സ്റ്റാമ്പ് ഡ്യൂട്ടി പ്രധാനം\nകരാറുകൾക്ക്', topics.CTAS['contract'][1], theme='new',
 cap_ml='സ്റ്റാമ്പ് പേപ്പർ നിയമങ്ങൾ പാലിച്ചില്ലെങ്കിൽ കരാർ കോടതിയിൽ സ്വീകരിക്കില്ല. ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='Unstamped agreements face legal issues. Send this to someone who signs contracts.',
 cap_mg='Stamp paper rules must be followed. Send this reel to a business owner.')

