# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd271', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആർ വേണോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്കിൽ ലോൺ ചോദിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, അത് എന്തൊക്കെയാണ് അതിൽ ഉള്ളത്?'), ('A', 'A', 'ബിസിനസ് പ്ലാൻ, ചെലവ്, വിൽപ്പന എന്നിവയാണ് പ്രധാനം.'), ('V', 'wide', 'ബാങ്ക് പരിശോധിക്കുന്നത് തിരിച്ചടവ് ശേഷിയാണ്.')],
 'ഡി.പി.ആർ\nശരിയാക്കി നൽകുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ഡി.പി.ആർ എന്തുകൊണ്ട് ആവശ്യമാണെന്ന് നോക്കാം. പ്രൊജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വിവരങ്ങളാണ് ഉണ്ടാകേണ്ടത്? നിങ്ങളുടെ അടുത്ത സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Why is a DPR needed for a bank loan? What details should be included in the project report? Comment your questions below.',
 cap_mg='Bank loaninu DPR endukonda avashyamennu nokkam. Project reportil enthoke vivarangalanu undakendathu? Ningalude adutha samshayam comment cheyu.')

duo('dpd272', 'pmegp_dpr', 'A', 'library', 'PMEGP സ്കീമിൽ അപേക്ഷ തൽക്കാലം ഇല്ല', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ സ്വീകരിക്കുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് വേണ്ടാത്തതാണോ?'), ('A', 'A', 'ഇല്ല, റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.'), ('V', 'wide', 'മറ്റ് ലോണുകൾക്ക് ഇത് ഉപയോഗിക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nസൂക്ഷിച്ചു വെക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP സ്കീമിലെ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമാല്ല. ഈ സമയത്ത് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='New applications for PMEGP are currently unavailable. Learn how to prepare your project report during this time. Comment to know more.',
 cap_mg='PMEGP schemile puthiya abedakangal tharkalam labyamalla. Ee samayathu project report thayaraki vekkendathu enganeyennu ariyuka. Kooduthal ariyan comment cheyu.')
