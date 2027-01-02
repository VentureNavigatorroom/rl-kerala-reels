# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('drd196', 'investor_asked', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റാ റൂം\nചോദിച്ചു ലിങ്ക് അയച്ചു', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ലിങ്ക് ചോദിച്ചപ്പോൾ തുറന്ന ഫോൾഡറിൽ ഒന്നുമില്ല.'), ('V', 'V', 'ആര്യേ, അത് വലിയ വീഴ്ചയല്ലേ?'), ('A', 'A', 'പഴയ പ്രൊജക്ഷനും തീരാത്ത ഫയലുകളും മാത്രമാണ് അവിടെയുണ്ടായിരുന്നത്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'പഴയ രേഖകൾ\nഒഴിവാക്കുക', topics.CTAS['dr'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റാ റൂം ചോദിക്കുമ്പോൾ പഴയ രേഖകൾ നൽകിയാൽ പണിയാകും. ഡാറ്റാ റൂം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Giving old records when an investor asks for a data room is risky. Comment DATAROOM.',
 cap_mg='Investor data room chodikkumbol pazhaya rekhakal nalkiyaal paniyakum. Data room ennu comment cheyoo.')

duo('drd198', 'selling_business', 'A', 'metro', 'ബിസിനസ് വിൽക്കുമ്പോൾ\nഡാറ്റാ റൂം ആവശ്യമുണ്ടോ?', [('A', 'wide', 'കിരണേ, ബിസിനസ് വിൽക്കാൻ ആലോചിച്ചപ്പോൾ വാങ്ങുന്നയാൾ എല്ലാ രേഖകളും ചോദിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, എന്നിട്ട് എന്ത് ചെയ്തു?'), ('A', 'A', 'കയ്യിൽ ഒരു വിവരവും കൃത്യമായി ഉണ്ടായിരുന്നില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വിൽപനയ്ക്ക് മുമ്പ്\nരേഖകൾ ശരിയാക്കുക', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബിസിനസ് കൈമാറാൻ നോക്കുമ്പോൾ രേഖകൾ കൃത്യമായി സൂക്ഷിക്കണം. ഡിലിജൻസ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Records must be kept right when planning to transfer a business. Comment DILIGENCE.',
 cap_mg='Business kaimaran nokkumbol rekhakal krithyamay sookshikkanam. Diligence ennu comment cheyoo.')

screen('drs001', 'raising_first', 'A', 'ഇൻവെസ്റ്റർ ചോദിച്ച\nരേഖകൾ കയ്യിലുണ്ടോ?', [({'t': 'chat', 'name': 'Rahul T. (Investor)', 'msgs': [[0, 'Good pitch! Please share the data room link.'], [1, 'Sure, will send it by evening.'], [0, 'Great, looking forward to the projections.']]}, 'ഇൻവെസ്റ്റർ ഡേറ്റ ചോദിക്കുമ്പോൾ പെട്ടെന്ന് അയച്ചു കൊടുക്കാൻ നമുക്ക് സാധിക്കണം.'), ({'t': 'docs', 'title': 'Startup Folder', 'items': ['Pitch_Final.pdf', 'GST_Old.pdf'], 'who': ['Founder', 'Founder'], 'q': 'Where is the SHA?'}, 'രേഖകൾ പലയിടത്തായി ചിതറിക്കിടക്കുന്നത് ഇൻവെസ്റ്റർക്ക് മോശം ഇംപ്രഷൻ നൽകും.'), ({'t': 'sheet', 'title': 'Cap Table v1', 'cols': ['Name', 'Shares', 'Type'], 'rows': [['Founder A', '5000', 'Equity'], ['Founder B', '5000', 'Equity'], ['Unknown', '1000', '???']], 'mark': 2}, 'ക്യാപ് ടേബിളിലെ പൊരുത്തക്കേടുകൾ ഫണ്ടിംഗ് വൈകാൻ കാരണമാകും.'), ({'t': 'title', 'text': 'ഇത് നിങ്ങൾ\nനേരിട്ടിട്ടുണ്ടോ?'}, 'നിങ്ങളുടെ ബിസിനസ്സിലും ഇത്തരം സാഹചര്യങ്ങൾ ഉണ്ടായിട്ടുണ്ടോ?'), ({'t': 'title', 'text': 'ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്'}, 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ രേഖകൾ ചോദിച്ചാൽ ഉടൻ നൽകാൻ തയ്യാറാണോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Are you ready when an investor asks for documents? We have a solution for this. Call or WhatsApp us.',
 cap_mg='Investor rekha chodhichal udan nalkan thayyaraano? Ithinu njangade kayyil pariharamundu. Call or WhatsApp us.')

