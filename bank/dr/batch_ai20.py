# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd135', 'raising_first', 'A', 'home', 'ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', [('A', 'wide', 'അരുണേ, പലരും ബിസിനസ് തുടങ്ങുന്നു, പക്ഷേ രേഖകൾ സൂക്ഷിക്കുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഫണ്ടിംഗിനോ ലോണിനോ ചോദിക്കുമ്പോൾ ആകെ കുഴപ്പമാകും.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ ഡാറ്റ റൂം ശരിയാക്കി വെക്കണം.'), ('V', 'wide', 'ഈ വിവരം കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ സഹായമാകും.')],
 'ഈ വിവരം കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['dr'][0], theme='new',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ. അവർക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Send this reel to a friend who is starting a business so they know how to keep their documents ready.',
 cap_mg='Puthiya business thudangunna koottukaranu ee reel ayachu kodukku.')

desk('drk002', 'messy_docs', 'A', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചു.\nരേഖകളിലെ തെറ്റുകൾ ഒഴിവാക്കൂ', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചു. എന്റെ രേഖകളിൽ തെറ്റുകൾ ഉണ്ടെങ്കിൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ രേഖകൾ കൃത്യമാക്കണം.'), ('W', 'close', 'എന്ത് രേഖകളാണ് പ്രധാനമായി വേണ്ടത്?'), ('K', 'panel:docs', 'റോയ് ഡാറ്റ റൂം ഉണ്ടാക്കി. ഇൻകോർപ്പറേഷൻ രേഖകൾ, ക്യാപ് ടേബിൾ എന്നിവ ചേർത്തുവെച്ചു.'), ('K', 'panel:tick', 'ജിഎസ്ടി റിട്ടേൺ, ടാക്സ് ഫയലിംഗ് എന്നിവയും കൃത്യമായി അപ്\u200cഡേറ്റ് ചെയ്തു.'), ('W', 'think:search', 'ഞാനും ഫയലുകൾ ഒക്കെ പെട്ടെന്ന് എടുത്തു വെക്കട്ടേ?'), ('K', 'panel:calendar', 'പഴയ ഫയലുകൾ ഒഴിവാക്കുക. ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനും ചേർക്കുക.'), ('K', 'panel:shield', 'ഐപി, പ്രധാന കസ്റ്റമർ കോൺട്രാക്ടുകൾ എന്നിവയും സുരക്ഷിതമായി സൂക്ഷിക്കുക.'), ('W', 'gag:papers', 'എന്റെ ഫയലുകൾ എല്ലാം ഇപ്പോൾ ചിതറിത്തെറിച്ചു പോയല്ലോ!'), ('K', 'react:laugh', 'ഭയപ്പെടേണ്ട. കൃത്യമായി ക്രമീകരിച്ചാൽ ഡാറ്റ റൂം സുരക്ഷിതമാക്കാം.'), ('W', 'close', 'ശരി, ഞാൻ ഫയലുകൾ എല്ലാം ഇപ്പോൾ തന്നെ റെഡിയാക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nവിശ്വാസം നേടൂ', topics.CTAS['dr'][1], example='റോയ്', theme='new', opener='warning',
 cap_ml='ഡാറ്റ റൂമിൽ ഇൻകോർപ്പറേഷൻ രേഖകൾ, ക്യാപ് ടേബിൾ, ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റുകൾ, ടാക്സ് ഫയലിംഗ് എന്നിവ കൃത്യമായി സൂക്ഷിക്കുക. റോയ് ഇത് ചെയ്തപ്പോൾ ഇൻവെസ്റ്ററുടെ പരിശോധന എളുപ്പമായി.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Keep incorporation documents, cap table, financial statements, and tax filings ready in the data room. Roy's organized approach made due diligence easy.\nWhat doubts do you have about this? Comment below and we will make a reel on it.",
 cap_mg='Data room-il incorporation documents, cap table, financial statements, tax filings correct aayi sookshikku. Roy idu cheythaappol investor due diligence easy aayi.\nningalku ithil enthu samshayam aanu? Comment cheyyu.')
