# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd047', 'returnee', 'A', 'metro', 'വ്യക്തിഗത അക്കൗണ്ടിലാണോ ബിസിനസ് പണം?', [('A', 'wide', 'കിരണേ, ബിസിനസിനായി എപ്പോഴും പ്രത്യേകം അക്കൗണ്ട് വേണം.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ടാക്സ് സമയത്ത് കണക്കുകൾ സൂക്ഷിക്കാൻ സഹായിക്കും.'), ('A', 'A', 'വ്യക്തിഗത പണവും ബിസിനസ് പണവും കൂട്ടരുത്.'), ('V', 'wide', 'ബാങ്കുകളും ഈ രീതിയാണ് നിർദ്ദേശിക്കുന്നത്.')],
 'അക്കൗണ്ട് മാറ്റൂ\nകണക്കുകൾ സൂക്ഷിക്കൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ബിസിനസ് ഇടപാടുകൾക്കായി പ്രത്യേകം ബാങ്ക് അക്കൗണ്ട് ഉപയോഗിക്കുന്നുണ്ടോ? ടാക്സ് സമയത്തും ലോണുകൾക്കും ഇത് വളരെ പ്രധാനമാണെന്ന് ബാങ്കുകൾ വ്യക്തമാക്കുന്നു. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you use a separate bank account for your business? Banks recommend this to keep records clean for tax and loans. Send this reel to your friend starting a shop.',
 cap_mg='Business edapadukalkayi separate bank account undoo? Tax samayathum loans-num ithu romba mukhyamanennu banks parayunnu. Send this reel to a friend starting a shop.')

duo('hkt048', 'idea_stage', 'B', 'office', 'പിഎംഇജിപി ലോൺ ഇപ്പോൾ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ അപേക്ഷകൾ നൽകുന്നത് തൽക്കാലം മാറ്റി വെച്ചിരിക്കുകയാണ്.'), ('V', 'V', 'നേഹ, പദ്ധതിയുടെ പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ ഉടൻ വരുന്നതായിരിക്കും.'), ('A', 'A', 'അതുകൊണ്ട് പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.'), ('V', 'wide', 'മറ്റുള്ള ലോൺ സാധ്യതകളെക്കുറിച്ച് ബാങ്കുമായി സംസാരിക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കൂ\nബാങ്കുമായി സംസാരിക്കൂ', topics.CTAS['hacks'][0], theme='tip',
 cap_ml='പിഎംഇജിപി വഴി പുതിയ ലോണിന് അപേക്ഷിക്കാൻ നോക്കുകയാണോ? പോർട്ടലിലെ പുതിയ അറിയിപ്പ് അനുസരിച്ച് പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to apply for a PMEGP loan right now? Fresh applications are temporarily paused on the portal until guidelines update. Send this reel to your friend starting a shop.',
 cap_mg='PMEGP loan-nu abeshikkan nokkuv ANO? Portal-il puthiya apekshakal thalkalam labhyamalla ennu ariyikkunnu. Send this reel to a friend starting a shop.')

