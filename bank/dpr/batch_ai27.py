# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd311', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് ഒരൊറ്റ ഫ്രണ്ട്\u200cലി\nഫോർമാറ്റ് ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് പ്രൊജക്ട് റിപ്പോർട്ട് ഉണ്ടാക്കാൻ ഒരു ഫോർമാറ്റ് ഉണ്ടോ?'), ('V', 'V', 'നേഹ, എല്ലാ ബാങ്കിനും ഒരേ ഫോർമാറ്റ് ആണോ ഉള്ളത്?'), ('A', 'A', 'ആദ്യം ബാങ്കിന്റെ ചെക്ക്\u200cലിസ്റ്റും ടെംപ്ലേറ്റും വാങ്ങണം.'), ('V', 'wide', 'പ്രൊമോട്ടറും വിപണിയും സാമ്പത്തിക കണക്കുകളും അതിൽ വേണം.')],
 'കൃത്യമായ വിവരങ്ങൾ നൽകൂ\nലോൺ പ്രോസസ് വേഗത്തിലാക്കൂ', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് ഒരൊറ്റ ഫോർമാറ്റ് ഇല്ല. ബാങ്കിന്റെ ചെക്ക്\u200cലിസ്റ്റ് അനുസരിച്ച് പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുക. വിവരങ്ങൾ കൃത്യമാണെന്ന് ഉറപ്പാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='There is no single format for a bank project report. Always check the bank checklist first. What questions do you have about this? Comment below.',
 cap_mg='Bank loan-nu orotta format illa. Bank checklist noki project report undakuka. Ningalkku enthanu samshayam? Comment cheyyu.')

duo('dpd314', 'term_loan', 'B', 'library', 'ബാങ്ക് ഡിഎസ്സിആർ നോക്കുന്നത്\nഎന്തിനാണ്?', [('A', 'wide', 'അനൂപേ, ബാങ്ക് ലോൺ അടയ്ക്കാൻ കഴിയുമോ എന്ന് അറിയാൻ DSCR നോക്കുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്താണ് ഈ DSCR കൊണ്ട് ഉദ്ദേശിക്കുന്നത്?'), ('A', 'A', 'ബിസിനസ്സിലെ ലാഭം കൊണ്ട് ബാങ്ക് തിരിച്ചടവ് സാധ്യമാണോ എന്നാണ് നോക്കുന്നത്.'), ('V', 'wide', 'കൃത്യമായ ലാഭക്കണക്കുകൾ പ്രൊജക്ട് റിപ്പോർട്ടിൽ ഉണ്ടാകണം.')],
 'ഡിഎസ്സിആർ മനസ്സിലാക്കൂ\nലോൺ അപേക്ഷ ശരിയാക്കൂ', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='ബാങ്കുകൾ ലോൺ തിരിച്ചടവ് ശേഷി പരിശോധിക്കാൻ DSCR കണക്കാക്കുന്നു. പ്രൊജക്ട് റിപ്പോർട്ടിൽ കൃത്യമായ വിവരങ്ങൾ നൽകുന്നത് പ്രോസസ്സിംഗ് എളുപ്പമാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് PROJECTREPORT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Banks check DSCR to evaluate your loan repayment capacity. Ensure realistic figures in your project report. Comment PROJECTREPORT for details.',
 cap_mg='Bank loan thirichatavu sheshi nokkan DSCR use cheyyunnu. Realistic figures project report-il kodukku. PROJECTREPORT enn comment cheyyu.')
