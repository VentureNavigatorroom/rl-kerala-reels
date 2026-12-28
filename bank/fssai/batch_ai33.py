# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd191', 'packaged_food', 'A', 'metro', 'പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ\nആരുടെ നമ്പറാണ് വേണ്ടത്?', [('A', 'wide', 'കിരണേ, മറ്റൊരാൾ ഉണ്ടാക്കിയ ഉൽപ്പന്നം നമ്മുടെ ബ്രാൻഡിൽ വിൽക്കുമ്പോൾ?'), ('V', 'V', 'അഞ്ജലീ, ബ്രാൻഡ് ഉടമയുടെയും യഥാർത്ഥ നിർമ്മാതാവിന്റെയും നമ്പറുകൾ വേണം.'), ('A', 'A', 'ലേബലിൽ അലർജിയെക്കുറിച്ചുള്ള വിവരങ്ങളും ചേർക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, അലർജി വിവരങ്ങളും ചേരുവകളും കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'പാക്കറ്റ് ലേബലിൽ\nഎല്ലാ വിവരങ്ങളും.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങളിൽ ലേബലിംഗ് നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന വിവരങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='Pre-packaged food labels must clearly display both the brand owner and manufacturer details along with allergen warnings.',
 cap_mg='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ വിവരങ്ങൾ വേണം എന്ന് നോക്കാം.')

duo('fsd192', 'cloud_kitchen', 'B', 'hospital', 'പുതിയ ഉൽപ്പന്നങ്ങൾ കിച്ചണിൽ\nഉണ്ടാക്കുന്നതിന് മുമ്പ്?', [('A', 'wide', 'ജോസഫേ, മെനുവിൽ പുതിയൊരു ഐറ്റം കൂടി ചേർത്താൽ മതിയോ?'), ('V', 'V', 'ലക്ഷ്മീ, ലൈസൻസിൽ ആ ഉൽപ്പന്നം എൻഡോർസ് ചെയ്യേണ്ടതുണ്ടല്ലോ.'), ('A', 'A', 'അതിന് ഫോസ്കോസ് പോർട്ടലിൽ അപേക്ഷ നൽകണോ?'), ('V', 'wide', 'അതെ, മോഡിഫിക്കേഷൻ അപേക്ഷ നൽകി അംഗീകാരം നേടണം.')],
 'പുതിയ ഉൽപ്പന്നങ്ങൾ\nലൈസൻസിൽ ചേർക്കുക.', topics.CTAS['fssai'][0], theme='new',
 cap_ml='പുതിയ ഭക്ഷണ സാധനങ്ങൾ മെനുവിൽ ഉൾപ്പെടുത്തുന്നതിന് മുൻപ് ലൈസൻസിൽ വരുത്തേണ്ട മാറ്റങ്ങളെക്കുറിച്ച് അറിയുക.',
 cap_en='Always apply for a modification on FoSCoS to get new products endorsed on your licence before starting production.',
 cap_mg='പുതിയ ഉൽപ്പന്നങ്ങൾ കിച്ചണിൽ ഉണ്ടാക്കുന്നതിന് മുൻപ് ലൈസൻസിൽ എന്തൊക്കെ മാറ്റങ്ങൾ വരുത്തണം എന്ന് നോക്കാം.')

duo('fsd193', 'home_baker', 'A', 'home', 'പുതിയ നിയമപ്രകാരം\nലൈസൻസ് പുതുക്കൽ വേണ്ടേ?', [('A', 'wide', 'അരുണേ, ഈ വർഷം മുതൽ ലൈസൻസ് പുതുക്കേണ്ട ആവശ്യം ഇല്ലെന്നാണോ?'), ('V', 'V', 'സ്നേഹേ, ഏപ്രിൽ ഒന്നിന് ശേഷം എടുത്ത ലൈസൻസുകൾക്ക് ആജീവനാന്ത കാലാവധിയുണ്ട്.'), ('A', 'A', 'എന്നാൽ പഴയ ലൈസൻസുള്ളവർ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'അവർ എക്സ്പയറി തീയതി പോർട്ടലിൽ നോക്കി പരിശോധിക്കണം.')],
 'കാലാവധി പരിശോധിക്കുക\nസുരക്ഷിതമായി മുന്നോട്ട്.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ലൈസൻസ് പുതുക്കുന്നതുമായി ബന്ധപ്പെട്ട പുതിയ ഭേദഗതികൾ എന്തൊക്കെയാണെന്ന് വ്യക്തമായി മനസ്സിലാക്കുക.',
 cap_en='Licences issued on or after April 2026 have perpetual validity, but older licence holders must check their expiry dates.',
 cap_mg='പുതിയ നിയമപ്രകാരം ലൈസൻസ് പുതുക്കേണ്ടി വരുമോ എന്ന് നോക്കാം. കാലാവധി എപ്പോഴും പരിശോധിക്കുക.')

