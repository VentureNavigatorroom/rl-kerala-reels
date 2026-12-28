# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd078', 'loan_dd', 'B', 'rooftop', 'ഗ്രാന്റിനായി ഡാറ്റ റൂം\nചോദിക്കുമ്പോൾ\nശ്രദ്ധിക്കുക.', [('A', 'wide', 'ശ്യാമേ, വലിയ ഗ്രാന്റുകൾക്കും ഇൻകുബേറ്റർ ഡ്യൂ ഡിലിജൻസിറുകൾക്കും രേഖകൾ നൽകണം.'), ('V', 'V', 'ആര്യേ, ഇതിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുത്തേണ്ടത്?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്ട്രേഷൻ രേഖകളും പ്രൊജക്റ്റും അതിൽ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'കൃത്യമായ ഫോൾഡർ ഘടന ഉണ്ടെങ്കിൽ പരിശോധന വേഗത്തിലാകും.')],
 'ഗ്രാന്റ് പരിശോധനയ്ക്ക്\nരേഖകൾ വേണം', topics.CTAS['dr'][0], theme='new',
 cap_ml='വലിയ ഗ്രാന്റുകൾക്കും ഇൻകുബേറ്ററുകൾക്കും ഡാറ്റ റൂം എങ്ങനെ തയ്യാറാക്കണം? പ്രധാന വിവരങ്ങൾ അറിയാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='How to structure your data room for large grants and incubator due diligence. Keep your folders ready.',
 cap_mg='Grantsinu vendi data room engane set cheyyanam? Folder structure engane aayirikkanam?')

duo('drt080', 'unregistered_dr', 'A', 'home', '3 കാര്യം:\nഡാറ്റ റൂം റെഡിയാക്കാൻ\nശ്രദ്ധിക്കുക', [('A', 'wide', 'അരുണേ, ഡാറ്റ റൂം ഉണ്ടാക്കുമ്പോൾ പലരും ചില കാര്യങ്ങൾ മറക്കാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഏതൊക്കെയാണ് ആ പ്രധാന മൂന്ന് കാര്യങ്ങൾ?'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖകളും ക്യാപ് ടേബിളും പ്രൊജക്ഷനുകളും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'രേഖകൾ മുടങ്ങിയാൽ പരിശോധനയിൽ തടസ്സങ്ങൾ ഉണ്ടാകാം.')],
 'ഡാറ്റ റൂം തയ്യാറാക്കാൻ\nഈ മൂന്ന് വഴികൾ', topics.CTAS['dr'][0], theme='tip',
 cap_ml='ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to keep in mind while building your data room. Check incorporation and projections.',
 cap_mg='3 karyangal: data room ready aakkumbol sradhikkendathu enthellam anennu nokku.')

duo('drd082', 'raising_first', 'B', 'gym', 'ഈ വീഡിയോ കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ\nസഹായമാകും.', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾ പലപ്പോഴും രേഖകളെക്കുറിച്ച് ആശങ്കപ്പെടാറുണ്ട്.'), ('V', 'V', 'റിയാ, അവർക്ക് ഡാറ്റ റൂം എന്താണെന്ന് അറിയാമോ?'), ('A', 'A', 'സുരക്ഷിതമായ ഓൺലൈൻ ഫോൾഡറിൽ എല്ലാ രേഖകളും സൂക്ഷിക്കുന്നത് ഫണ്ടിംഗിന് സഹായിക്കും.'), ('V', 'wide', 'ഈ വിവരം ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'ഈ റീൽ കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. ഡാറ്റ റൂമിനെക്കുറിച്ചുള്ള വിവരങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Send this reel to a friend who is starting a business and needs to know about data rooms.',
 cap_mg='Ee reel business thudangunna koottukaranu ayachu kodukkuka. Data room aavashyamulla frindinu share cheyyuka.')

