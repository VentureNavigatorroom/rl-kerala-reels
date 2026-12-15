# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud174', 'traditional_innovator', 'B', 'library', 'പത്ത് വർഷം കഴിഞ്ഞാൽ\nDPIIT അംഗീകാരം\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'അനൂപേ, കമ്പനിക്ക് പത്ത് വർഷം കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ഈ അംഗീകാരം ഉണ്ടാകുമോ?'), ('A', 'A', 'കാലാവധി തീർന്നാൽ പിന്നെ ആനുകൂല്യം കിട്ടില്ല.'), ('V', 'wide', 'തുടക്കക്കാർ മാത്രം ശ്രദ്ധിക്കുക.')],
 'കാലാവധി നോക്കുക\nതുടർ നടപടികൾ അറിയുക', topics.CTAS['sui'][0], theme='crm',
 cap_ml='രജിസ്ട്രേഷൻ കഴിഞ്ഞ് പത്ത് വർഷം കഴിഞ്ഞാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം അവസാനിക്കും. നിങ്ങളുടെ കമ്പനിക്ക് ഇപ്പോൾ എത്ര പ്രായമായി?',
 cap_en='Startup recognition expires after ten years from incorporation. How old is your company right now?',
 cap_mg='Registration kazhinju 10 years aayal startup recognition andavasanikkum. Ningalude companykku ippol ethra varsham ayi?')

duo('ud175', 'investor_ready', 'A', 'metro', 'ടേൺഓവർ കൂടിയാൽ\nDPIIT സ്റ്റാറ്റസ്\nപോകുമോ?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ വിറ്റുവരവ് ഒരുപാട് കൂടി.'), ('V', 'V', 'അഞ്ജലീ, ഇനി സ്റ്റാർട്ടപ്പ് പദവി നഷ്ടപ്പെടുമോ?'), ('A', 'A', 'പരിധി കടന്നാൽ അംഗീകാരം പോകാം.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'പരിധി പാലിക്കുക\nകണക്കുകൾ സൂക്ഷിക്കുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ വിറ്റുവരവ് നിശ്ചിത പരിധി കടന്നാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം നിലനിൽക്കില്ല. നിങ്ങളുടെ ബിസിനസ്സ് വളർച്ച എങ്ങനെയുണ്ട്?',
 cap_en="If your company's turnover exceeds the specified limit, startup recognition will not apply. How is your business growth?",
 cap_mg='Company-ude turnover limit kaddannal startup recognition nil നിൽക്കില്ല. Ningalude business growth engane undu?')

duo('ud176', 'tech_founder', 'B', 'office', 'എന്താണ് DPIIT\nഅംഗീകാരത്തിന്റെ\nപ്രധാന നേട്ടം?', [('A', 'wide', 'രാഹുലേ, ഈ സർട്ടിഫിക്കറ്റ് കൊണ്ട് എന്താ പ്രയോജനം?'), ('V', 'V', 'നേഹ, പല സർക്കാർ സ്കീമുകളും എളുപ്പമാകും.'), ('A', 'A', 'സ്വയം സാക്ഷ്യപ്പെടുത്തലും സാധ്യമാണ്.'), ('V', 'wide', 'ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം.')],
 'നേട്ടങ്ങൾ അറിയുക\nശരിയായ വഴി തേടുക', topics.CTAS['sui'][1], theme='new',
 cap_ml='കേന്ദ്ര സർക്കാരിന്റെ സ്റ്റാർട്ടപ്പ് അംഗീകാരം ഉണ്ടെങ്കിൽ പല പദ്ധതികളിലും എളുപ്പത്തിൽ പങ്കെടുക്കാം. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന് ഇത് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='Startup recognition makes it easier to access various government schemes and tenders. Does your startup have this?',
 cap_mg='Startup recognition undengil government schemes-il easy aayi participate cheyyam. Ningalude startup-ku ithu kittiyundo?')

duo('ud177', 'grant_seeker', 'A', 'home', 'ആർക്കൊക്കെയാണ്\nഈ വീഡിയോ\nഅയച്ചു നൽകേണ്ടത്?', [('A', 'wide', 'അരുണേ, പുതിയ കമ്പനി തുടങ്ങാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, നിയമങ്ങൾ ഒന്നും അറിഞ്ഞുകൂട.'), ('A', 'A', 'ഇക്കാര്യങ്ങൾ കൂട്ടുകാരോട് പറയൂ.'), ('V', 'wide', 'അവർക്ക് ഇത് ഉപകാരപ്പെടും.')],
 'കൂട്ടുകാരന് അയച്ചു നൽകുക\nസംരംഭകൻ ആയ സുഹൃത്ത്', topics.CTAS['sui'][0], theme='crm',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന്.',
 cap_en='Send this video to your friends who are planning to start a new business. Share it with your entrepreneur friend.',
 cap_mg='Puthiyതായി business thudangan agrahikkunna friends-inu ee video ayachu kodukku. Startup thudangunna frind-inu.')

desk('uk006', 'grant_seeker', 'A', 'സ്റ്റാർട്ടപ്പ് ഇന്ത്യ\nഡി.പി.ഐ.ഐ.ടി.\nരജിസ്ട്രേഷൻ വേണോ?', [('W', 'wide', 'ഡി.പി.ഐ.ഐ.ടി. രജിസ്ട്രേഷൻ ഇല്ലാതെ സ്റ്റാർട്ടപ്പ് ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പുതിയ ഉൽപ്പന്നമോ സേവനമോ മെച്ചപ്പെടുത്തലോ നീ തന്നെ തെളിയിക്കണം.'), ('W', 'close', 'പ്രൊപ്രൈറ്റർഷിപ്പിന് ഇത് കിട്ടുമോ?'), ('K', 'panel:docs', 'കാവ്യ ചെയ്തത് പോലെ പ്രൊപ്രൈറ്റർഷിപ്പിന് ഡി.പി.ഐ.ഐ.ടി. അംഗീകാരം കിട്ടില്ല.'), ('K', 'panel:clock', 'സംരംഭം തുടങ്ങി പത്ത് വർഷത്തിന് താഴെയായിരിക്കണം.'), ('W', 'think:scale', 'ടേൺഓവർ പരിധി എത്രയാണ്?'), ('K', 'panel:cross', 'ഏതെങ്കിലും വർഷം ടേൺഓവർ ഇരൂനൂറ് കോടി കവിയാൻ പാടില്ല.'), ('K', 'panel:tick', 'പേറ്റൻ്റ് ഫയലിംഗിൽ എൺപത് ശതമാനം ഇളവ് ലഭിക്കും.'), ('W', 'gag:papers', 'ഈ പേപ്പർ വർക്കുകൾ കണ്ട് തല പെരുത്തു!'), ('K', 'react:laugh', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞാൽ ടെൻഷൻ കുറയ്ക്കാം.')],
 'ഡി.പി.ഐ.ഐ.ടി. അംഗീകാരം\nശരിയായ വഴിക്ക് നേടാം', topics.CTAS['sui'][1], example='കാവ്യ', theme='faq', opener='certificate',
 cap_ml='ഡി.പി.ഐ.ഐ.ടി. അംഗീകാരത്തിന് എന്തൊക്കെ മാനദണ്ഡങ്ങളാണെന്ന് നോക്കാം. പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ലെങ്കിൽ എൽ.എൽ.പി. കമ്പനികൾക്ക് ഇത് ലഭിക്കും. ടേൺഓവർ പരിധിയും മറ്റ് നിബന്ധനകളും അറിഞ്ഞിരിക്കുക.',
 cap_en='Understand the criteria for DPIIT recognition under Startup India. Private limited companies, LLPs, and registered partnerships are eligible with proper innovation focus.',
 cap_mg='startup recognition requirements')

