# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud245', 'tech_founder', 'B', 'office', 'DPIIT രജിസ്ട്രേഷന്\nപ്രൊപ്രൈറ്റർഷിപ്പ് പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കടയ്ക്ക് DPIIT അംഗീകാരം കിട്ടുമോ നോക്കണേ.'), ('V', 'V', 'നേഹ, പ്രൊപ്രൈറ്റർഷിപ്പിന് കിട്ടുമോ എന്നാണോ സംശയം?'), ('A', 'A', 'ഇല്ല, പ്രൊപ്രൈറ്റർഷിപ്പിന് ഈ അംഗീകാരം കിട്ടില്ല.'), ('V', 'wide', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം.')],
 'ശരിയായ ഘടന തിരഞ്ഞെടുക്കൂ\nതുടക്കം മുതൽ ശ്രദ്ധിക്കൂ', topics.CTAS['sui'][0], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പിന് DPIIT അംഗീകാരം കിട്ടുമോ? അറിയേണ്ട കാര്യങ്ങൾ നോക്കൂ.',
 cap_en='Can a proprietorship get DPIIT recognition? Find out what is allowed.',
 cap_mg='Proprietary-kku DPIIT recognition kittumo? Ariyendath manassilakkkuko.')

duo('ut248', 'tech_founder', 'A', 'office', '3 കാര്യം: DPIIT അംഗീകാരത്തിന്റെ\nപ്രധാന നേട്ടങ്ങൾ', [('A', 'wide', 'രാഹുലേ, അംഗീകാരം കിട്ടിയാൽ പ്രധാനമായും കിട്ടുന്നതെന്താണ്?'), ('V', 'V', 'നേഹ, ഫീസുകളിൽ ഇളവ് കിട്ടുമെന്നത് ശരിയല്ലേ?'), ('A', 'A', 'പേറ്റൻ്റ് ട്രേഡ്മാർക്ക് ഫീസിൽ വലിയ കുറവുണ്ടാകും.'), ('V', 'wide', 'ഒപ്പം സ്വയം സാക്ഷ്യപ്പെടുത്തലും സാധ്യമാണ്.')],
 'നേട്ടങ്ങൾ മനസ്സിലാക്കൂ\nശരിയായ വഴിയിലൂടെ നീങ്ങൂ', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT അംഗീകാരത്തിന്റെ പ്രധാന നേട്ടങ്ങൾ എന്തൊക്കെയാണ്? അറിഞ്ഞിരിക്കൂ.',
 cap_en='What are the main benefits of DPIIT recognition? Check them out.',
 cap_mg='DPIIT recognition-inte pradhana nettangal enthenkanu? Arinjiriku.')

duo('ud249', 'grant_seeker', 'A', 'home', 'സ്റ്റാർട്ടപ്പിന് DPIIT കിട്ടാൻ\nഎന്താണ് യോഗ്യത?', [('A', 'wide', 'അരുണേ, നമ്മുടെ പുതിയ സംരംഭത്തിന് ഈ അംഗീകാരം വേണം.'), ('V', 'V', 'സ്നേഹേ, ഇത് കിട്ടാൻ എന്തൊക്കെ കാര്യങ്ങൾ വേണം?'), ('A', 'A', 'നൂതനമായ ആശയവും ബിസിനസ് മോഡലും വേണം.'), ('V', 'wide', 'പത്ത് വർഷത്തിൽ താഴെ പ്രായമുള്ള കമ്പനത്തിയാകണം.')],
 'യോഗ്യതകൾ പരിശോധിക്കൂ\nകൂട്ടുകാരന് ഇത് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പിന് DPIIT കിട്ടാൻ എന്തൊക്കെ യോഗ്യതകൾ വേണം? സുഹൃത്തിന് അയച്ചു നൽകൂ.',
 cap_en='What qualifications are needed to get DPIIT recognition? Send this to a friend.',
 cap_mg='Startup-kku DPIIT kittan enthokke yogyathakal venam? Suhruthinu ayachu nalkoo.')
