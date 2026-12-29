# val: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd113', 'nri_share_issue', 'B', 'library', 'വിദേശ നിക്ഷേപത്തിന് ഫെയർ വാല്യു\nവേണോ?', [('A', 'wide', 'അനൂപേ, പ്രവാസി സുഹൃത്ത് ഫണ്ട് തരുമ്പോൾ ഷെയർ വാല്യുവേഷൻ വേണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഏതെങ്കിലും തുകയ്ക്ക് ഷെയർ നൽകാൻ പറ്റില്ലേ?'), ('A', 'A', 'വിദേശ നിക്ഷേപത്തിൽ ഫെയർ വാല്യുവിന് താഴെ ഷെയർ നൽകാൻ കഴിയില്ല.'), ('V', 'wide', 'CA നൽകുന്ന വാല്യുവേഷൻ സർട്ടിഫിക്കറ്റ് ഇതിന് നിർബന്ധമാണ്.')],
 'NRI നിക്ഷേപത്തിന് വാല്യുവേഷൻ\nസർട്ടിഫിക്കറ്റ് വേണം', topics.CTAS['val'][0], theme='new',
 cap_ml='NRI അല്ലെങ്കിൽ വിദേശ നിക്ഷേപങ്ങൾ സ്വീകരിക്കുമ്പോൾ ഫെയർ മാർക്കറ്റ് വാല്യുവിന് താഴെ ഷെയറുകൾ ഇഷ്യൂ ചെയ്യാൻ പാടില്ല. ഇതിനായി ഒരു CA അല്ലെങ്കിൽ ചാട്ടേർഡ് അക്കൗണ്ടന്റിന്റെ റിപ്പോർട്ട് വേണം. ഗൾഫിലുള്ള പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='When receiving foreign or NRI investments, shares cannot be issued below the fair market value certified by a CA. Send this to a friend in the Gulf who is planning to invest.',
 cap_mg='NRI investment swekarikkumpol fair market value-u thazhe share kodukkan pattilla. CA report nirbandham aanu. Gulf-il ulla friends-nu ithu ayachu kodukkoo.')

duo('qvd114', 'raising_round', 'B', 'gym', 'വാല്യുവേഷൻ റിപ്പോർട്ട് എന്നെന്നും\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പഴയ വാല്യുവേഷൻ റിപ്പോർട്ട് വെച്ച് പുതിയ ഫണ്ടിംഗ് നടത്താമോ?'), ('V', 'V', 'റിയാ, ഒരു റിപ്പോർട്ടിന് എത്ര നാൾ കാലാവധി ഉണ്ടാകും?'), ('A', 'A', 'സാധാരണയായി ചില മാസങ്ങൾ മാത്രമേ ഒരു റിപ്പോർട്ട് നിലനിൽക്കൂ.'), ('V', 'wide', 'ബിസിനസ്സ് മാറുമ്പോൾ പുതിയ വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കണം.')],
 'പുതിയ ആവശ്യങ്ങൾക്ക്\nപുതിയ വാല്യുവേഷൻ എടുക്കൂ', topics.CTAS['val'][1], theme='crm',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ ഒരു പ്രത്യേക തീയതിയിലേക്കും ആവശ്യത്തിലേക്കും മാത്രമുള്ളതാണ്. ബിസിനസ്സിൽ മാറ്റങ്ങൾ വരുമ്പോൾ പുതിയ റിപ്പോർട്ട് തയ്യാറാക്കേണ്ടി വരും. മുൻപ് ചെയ്ത വാല്യുവേഷനെക്കുറിച്ച് സംശയങ്ങളുണ്ടോ?',
 cap_en='A valuation report is valid for a specific purpose and date, usually just for a few months. As your business grows, you need an updated report. Do you have doubts about updating your valuation?',
 cap_mg='Valuation report-u kurachu masangal maathrame kaalavadhi ullu. Business valarumpol puthiya report edukkanam. Ningalkku ithil samshayam undo?')

duo('qvt115', 'raising_round', 'B', 'home', '3 കാര്യം: വാല്യുവേഷൻ ചെയ്യുമ്പോൾ\nഓർത്തുവെക്കാൻ', [('A', 'wide', 'അരുണേ, കമ്പനി വാല്യുവേഷൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, പെട്ടെന്ന് റിപ്പോർട്ട് ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഉദ്ദേശം, കൃത്യമായ തീയതി, ശരിയായ രീതി എന്നിവ നിർബന്ധമാണ്.'), ('V', 'wide', 'ശരിയായ വാല്യുവേഷൻ ഇൻവെസ്റ്റർമാർക്കിടയിൽ വിശ്വാസ്യത കൂട്ടും.')],
 'ശരിയായ കണക്കുകൾ\nബിസിനസ്സ് മൂല്യം കൂട്ടും', topics.CTAS['val'][0], theme='tip',
 cap_ml='കമ്പനി വാല്യുവേഷൻ ചെയ്യുമ്പോൾ വാല്യുവേഷൻ ഉദ്ദേശം, തീയതി, അനുയോജ്യമായ രീതി എന്നിവ ശ്രദ്ധിക്കുക. ശരിയായ സാമ്പത്തിക വിവരങ്ങൾ നൽകുന്നത് വാല്യുവേഷൻ കൃത്യമാക്കും. ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കൂ.',
 cap_en='Three key aspects for valuation: purpose, specific date, and the right valuation method. Accurate financial data builds trust with investors. Send this to a friend starting a business.',
 cap_mg='Company valuation cheyyumpol purpose, date, correct method enniva nokkanam. Ithu investor trust koottum. Business thudangan agrahikkunna koottukarukku ithu ayachu kodukkoo.')

