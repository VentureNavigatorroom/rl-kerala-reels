# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd070', 'investor_pitch', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു: പ്രൊജക്ഷൻ എവിടെ?', [('A', 'wide', 'രാഹുലേ, മൂന്ന് വർഷത്തെ കണക്കുകൾ ചോദിച്ചു.'), ('V', 'V', 'നേഹ, ആദ്യ വർഷം മാസം തോറും വേണമത്രേ.'), ('A', 'A', 'കസ്റ്റമേഴ്സ് വളർച്ചയും ചെലവും വെക്കണം.'), ('V', 'wide', 'ലക്ഷ്യങ്ങൾ വ്യക്തമായി എഴുതി വെക്കണം.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nവിശ്വാസ്യത കൂടും', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? സാമ്പത്തിക പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ മാസടിസ്ഥാനത്തിലുള്ള വളർച്ച കാണിക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='What do investors look for in financial projections? Here is how to structure your 3-year plan month by month for the first year.',
 cap_mg='Invester munnil kanakkukal avatharipikkumbol enthokke shradhikkanam? financial projection thayarakkumbol month by month valarchu kanikkendathu enganeyennu ariyam.')

duo('fpd072', 'grant_application', 'A', 'library', 'ഗ്രാന്റ് ഫോമിൽ പ്രൊജക്ഷൻ കോളമുണ്ട്', [('A', 'wide', 'അനൂപേ, വരുമാനവും ചെലവും എഴുതണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, യഥാർത്ഥ കണക്കുകൾ നൽകണം.'), ('A', 'A', 'അമിത പ്രതീക്ഷകൾ നൽകരുത്.'), ('V', 'wide', 'വളർച്ച ട്രാക്ഷനുമായി ഒക്കണം.')],
 'വ്യാജ കണക്കുകൾ\nനൽകിയാൽ തള്ളും', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റ് അപേക്ഷകളിൽ സാമ്പത്തിക പ്രൊജക്ഷൻ നൽകേണ്ടി വരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='How to fill out financial projections correctly in grant application forms without inflating numbers.',
 cap_mg='Grant abarthukalil sambadhika projection nalkendi varumbol shradhikkenda karyangal enthokkeyanu?')

duo('fpd074', 'pre_revenue', 'B', 'beach', 'ബ്രേക്ക് ഈവൻ കണക്കാക്കാൻ വിഷമമാണോ?', [('A', 'wide', 'നിഖിലേ, എപ്പോഴാണ് ലാഭം വരിക?'), ('V', 'V', 'ദിവ്യേ, ചെലവുകൾ കൃത്യമായി കൂട്ടണം.'), ('A', 'A', 'മാസം തോറുമുള്ള വരവ് നോക്കണം.'), ('V', 'wide', 'ക്യാഷ് ഫ്ലോ പരിശോധിക്കണം.')],
 'ബാലൻസ് ഷീറ്റ്\nവ്യക്തമായി അറിയാം', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ബിസിനസിൽ എപ്പോഴാണ് ലാഭം വന്നുതുടങ്ങുക എന്ന് ബ്രേക്ക് ഈവൻ അനാലിസിസ് വഴി എങ്ങനെ കണക്കാക്കാം?',
 cap_en='How to calculate break-even point and understand your cash flow and P&L statements.',
 cap_mg='Businessil eppozhanu labham vannuthodanguka ennu break even analysis vazhi enganeyu kanakakkam?')

duo('fpd075', 'investor_pitch', 'B', 'home', 'ഇൻവെസ്റ്റർമാർക്ക് വേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'അരുണേ, ലിഖിത അനുമാനങ്ങൾ വേണം.'), ('V', 'V', 'സ്നേഹേ, വരുമാന ഡ്രൈവേഴ്സ് കാണിക്കണം.'), ('A', 'A', 'വിലയും വളർച്ചയും വ്യക്തമാക്കണം.'), ('V', 'wide', 'റിപ്പോർട്ട് കൃത്യമായിരിക്കണം.')],
 'വ്യക്തമായ കണക്കുകൾ\nവിശ്വാസം ഉണ്ടാക്കും', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ അവതരിപ്പിക്കുന്ന പ്രൊജക്ഷനുകളിൽ എന്തൊക്കെ എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങൾ ഉൾപ്പെടുത്തണം?',
 cap_en='What written assumptions must be included in your financial projections for investors?',
 cap_mg='Investermarude munnil avatharipikkunna projectionukalil enthokke ezhuthi thayarakiya anumanangal ulppeduthanam?')

duo('fpt076', 'bank_loan', 'B', 'office', '3 കാര്യം: ലോൺ പ്രൊജക്ഷൻ ശരിയാക്കാൻ', [('A', 'wide', 'രാഹുലേ, മൂന്ന് വർഷത്തെ പ്ലാൻ വേണം.'), ('V', 'V', 'നേഹ, ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്ക്.'), ('A', 'A', 'യഥാർത്ഥ ട്രാക്ഷനുമായി ബന്ധപ്പെടുത്തുക.'), ('V', 'wide', 'പ്രോജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കുക.')],
 'ഈ കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['fp'][0], theme='tip',
 cap_ml='ബാങ്ക് ലോണിനും ഫണ്ടിംഗിനും വേണ്ടി സാമ്പത്തിക പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to keep in mind while building financial projections for loans and grants. Send this to a friend starting a business.',
 cap_mg='Bank loaninum fundingum വേണ്ടി sambadhika projection thayarakkumbol arinjirikkenda moondru pradhaana karyangal. Business thudangan thayarakkunna kuttukaranu ithu ayachu kodukku.')

