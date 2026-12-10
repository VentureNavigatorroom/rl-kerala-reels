# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd229', 'expansion', 'B', 'hospital', 'രണ്ടാമത്തെ ബ്രാഞ്ചിന് ലോൺ ചോദിച്ചപ്പോൾ', [('A', 'wide', 'ജോസഫേ, പുതിയ കടയ്ക്ക് പഴയ റിപ്പോർട്ട് കൊടുത്തു.'), ('V', 'V', 'ലക്ഷ്മീ, അതങ്ങനെ കൊടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'രണ്ടും തമ്മിൽ വ്യത്യാസമില്ലേ?'), ('V', 'wide', 'വിപുലീകരണത്തിന് പുതിയ കണക്കുകൾ വേണം.')],
 'പുതിയ ബ്രാഞ്ചിന്\nപുതിയ റിപ്പോർട്ട്', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നതും നിലവിലുള്ളത് വിപുലീകരിക്കുന്നതും തമ്മിൽ വ്യത്യാസമുണ്ട്. അതിനനുസരിച്ച് റിപ്പോർട്ടും മാറണം. നിങ്ങൾ എപ്പോഴാണ് വിപുലീകരണം ഉദ്ദേശിക്കുന്നത്?',
 cap_en='There is a difference between starting a new business and expanding an existing one. The report must change accordingly. When do you plan to expand?',
 cap_mg='Puthiya business thudangunathum nilavullathu vipuleekarikunnathum thammil vyathyasamund. Athinanusarichu reportum maranam. Ningal eppozhanu vipuleekaranam uddesikkunnathu?')

toon('dpx10', 'pmegp_dpr', 'B', {'A': 'ജോബി', 'B': 'അമ്മൂമ്മ'}, 'PMEGP സ്കീം വഴി\nലോൺ എടുക്കണോ?', [('A', 'അമ്മൂമ്മേ, PMEGP വഴി പുതിയ യൂണിറ്റ് തുടങ്ങാൻ ഉദ്ദേശിക്കുന്നു.'), ('B', 'മോനേ, PMEGP അപേക്ഷയ്ക്ക് പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണ്.'), ('A', 'ഈ റിപ്പോർട്ടിൽ എന്തൊക്കെയാണ് പ്രധാനമായി ഉൾപ്പെടുത്തേണ്ടത്?'), ('B', 'ബിസിനസ് വിവരങ്ങളും, പദ്ധതി ചെലവും, പ്രതീക്ഷിക്കുന്ന വിൽപ്പനയും കൃത്യമായി നൽകുക.')],
 {'title': 'PMEGP റിപ്പോർട്ട്', 'rows': [('പദ്ധതി', 'PMEGP ലോൺ'), ('നിർബന്ധം', 'പ്രോജക്ട് റിപ്പോർട്ട്'), ('വിവരങ്ങൾ', 'യഥാർത്ഥ കണക്കുകൾ')], 'total': ('ലക്ഷ്യം', 'അപേക്ഷ അംഗീകാരം')},
 ['PMEGP അപേക്ഷകൾക്ക് പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണ്.', 'കണക്കുകൾ യാഥാർത്ഥ്യബോധമുള്ളതായിരിക്കണം.'],
 'PMEGP അപേക്ഷയ്ക്കൊപ്പം\nകൃത്യമായ റിപ്പോർട്ട് നൽകുക.', topics.CTAS['dpr'][1], mentor='B', series='ജോബിയുടെ ലോൺ ഫയൽ', ep=10, next='ലോൺ ഫയലിലെ അടുത്ത വിവരങ്ങൾ', scene='shop', theme='faq',
 cap_ml='ജോബിയുടെ ലോൺ ഫയൽ, എപ്പിസോഡ് 10:\nPMEGP അപേക്ഷകൾക്ക് പ്രോജക്ട് റിപ്പോർട്ട് സമർപ്പിക്കേണ്ടത് വളരെ അത്യാവശ്യമാണ്. കണക്കുകൾ കൃത്യമായിരിക്കണം.\nPMEGP പദ്ധതിയെക്കുറിച്ച് അറിയാൻ താൽപ്പര്യമുണ്ടോ?\nഅടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Jobiyude Loan File, episode 10:\nSubmitting a project report is essential for PMEGP applications. Numbers must be accurate.\nWant to know more about PMEGP schemes?\nFollow so you don't miss the next episode.",
 cap_mg='Jobiyude Loan File, episode 10:\nPMEGP applications-inu project report samarpikkendathu romba athyavasyamanu. Numbers accurate ayirikkanam.\nPMEGP scheme-ne patti ariyan thalparyamundo?\nAthutha episode miss akkaririkkan follow cheyyoo.')

desk('dpk003', 'term_loan', 'A', 'ബാങ്ക് ലോൺ ചോദിച്ചപ്പോൾ\nഡി.പി.ആർ ചോദിച്ചോ?', [('W', 'wide', 'ബാങ്ക് ലോണിന് അപേക്ഷിക്കാൻ വെറുതെ ഒരു കത്ത് കൊടുത്താൽ പോരെ, ടീന?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ കാര്യം മനസ്സിലാക്കണം.'), ('W', 'close', 'എല്ലാ ബാങ്കുകൾക്കും ഒരേ ഫോർമാറ്റിൽ മതിയോ?'), ('K', 'panel:docs', 'അവൾ ആദ്യം ബാങ്കിന്റെ ചെക്ക്ലിസ്റ്റ് നോക്കി പ്രോജക്ട് റിപ്പോർട്ട് തയാറാക്കി.'), ('K', 'panel:bank', 'പ്രൊമോട്ടർ വിവരങ്ങളും, ബിസിനസ് പ്ലാനും അതിൽ വ്യക്തമായി ചേർത്തു.'), ('W', 'wide', 'നമ്മുടെ കൈവശമുള്ള തുകയൊക്കെ അതിൽ കണക്കാക്കുമോ?'), ('K', 'panel:scale', 'അതെ, മീൻസ് ഓഫ് ഫിനാൻസും സ്വന്തം മുതൽമുടക്കും കൃത്യമായി കാണിക്കണം.'), ('K', 'wide', 'വരുടക്കവും തിരിച്ചടവ് ശേഷിയായ ഡി.എസ്.സി.ആറും ബാങ്ക് പരിശോധിക്കും.'), ('W', 'gag:papers', 'കണക്കുകൾ തെറ്റിയാൽ പിന്നെ ചോദ്യങ്ങൾ വരും അല്ലേ!'), ('K', 'react:laugh', 'ശരിയായ കണക്കുകൾ നൽകിയാൽ ബാങ്കിന് കാര്യങ്ങൾ എളുപ്പമാകും.'), ('W', 'close', 'ഇനി മുതൽ കൃത്യമായി തയാറാക്കാം.')],
 'ഡി.പി.ആർ കൃത്യമായാൽ\nലോൺ നടപടികൾ എളുപ്പമാകും', topics.CTAS['dpr'][1], example='ടീന', theme='faq', opener='docs',
 cap_ml='ബാങ്ക് ലോണിനായി ഡി.പി.ആർ തയാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the key things to keep in mind while preparing a DPR for a bank loan?',
 cap_mg='ബാങ്ക് ലോൺ ശരിയാകാൻ പ്രോജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വേണം?')
