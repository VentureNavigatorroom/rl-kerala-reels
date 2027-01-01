# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd334', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് ഡി.പി.ആറിലെ മീൻസ് ഓഫ്\nഫിനാൻസ്', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് ആവശ്യമാണ്.'), ('V', 'V', 'നേഹ, അതിൽ എന്തൊക്കെയാണ് പ്രധാനമായി ഉൾപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'സ്വന്തം മുതൽ മുടക്കും ലോണും ചേർന്നുള്ള മീൻസ് ഓഫ് ഫിനാൻസ്.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ ബാങ്കിന്റെ സംശയങ്ങൾ ഒഴിവാക്കാം.')],
 'കണക്കുകൾ കൃത്യം\nലോൺ നടപടികൾ എളുപ്പം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ മീൻസ് ഓഫ് ഫിനാൻസ് എങ്ങനെ നൽകണം എന്ന് നോക്കാം. സ്വന്തം മുതൽ മുടക്കും ബാങ്ക് ലോണും കൃത്യമായി രേഖപ്പെടുത്തുക. ഈ വീഡിയോ സഹായകരമായി തോന്നിയോ?',
 cap_en='Understand how means of finance works in your project report for bank loans. Ensure your own contribution and loan figures match properly. Found this helpful?',
 cap_mg='Bank loan-നായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ means of finance എങ്ങനെ കൊടുക്കണം എന്ന് നോക്കാം. സ്വന്തം മുതൽ മുടക്കും ലോണും കൃത്യമായി ചേർക്കുക. ഈ വീഡിയോ ഉപകാരപ്പെട്ടോ?')

duo('dpd335', 'pmegp_dpr', 'A', 'library', 'PMEGP പ്രൊജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'അനൂപേ, പി.എം.ഇ.ജി.പി പദ്ധതിക്ക് അപേക്ഷിക്കാൻ പ്രൊജക്ട് റിപ്പോർട്ട് വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ഇപ്പോൾ പുതിയ അപേക്ഷകൾ സ്വീകരിക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഇപ്പോൾ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല.'), ('V', 'wide', 'എങ്കിലും റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കുകളിൽ അന്വേഷിക്കാം.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കുക\nമുദ്ര ലോണുകൾ നോക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പി.എം.ഇ.ജി.പി പദ്ധതി വഴി പുതിയ യൂണിറ്റ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക. നിലവിൽ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Prepare your project report if you plan to start a unit through PMEGP. Fresh application submission is presently unavailable. Share this with someone who needs it.',
 cap_mg='PMEGP വഴി യൂണിറ്റ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നവർ പ്രൊജക്ട് റിപ്പോർട്ട് റെഡിയാക്കി വെക്കുക. നിലവിൽ പുതിയ അപേക്ഷകൾ തൽക്കാലം ലഭ്യമല്ല. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')
