# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd091', 'new_shop', 'A', 'office', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വൈകിയോ?', [('A', 'wide', 'രാഹുലേ, കട തുടങ്ങി അറുപത് ദിവസം കഴിഞ്ഞോ?'), ('V', 'V', 'നേഹ, ഇതുവരെ രജിസ്റ്റർ ചെയ്യാൻ പറ്റിയില്ലേ?'), ('A', 'A', 'വൈകിയെങ്കിലും ഉടൻ ഓൺലൈനായി അപേക്ഷിക്കൂ.'), ('V', 'wide', 'തുടക്കത്തിലെ നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.')],
 'വൈകിയാലും ചെയ്യാം\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കട തുടങ്ങുമ്പോൾ തന്നെ ആവശ്യമായ ലൈസൻസുകൾ എടുക്കാൻ ശ്രദ്ധിക്കുക. അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പൂർത്തിയാക്കണം. വൈകിയാണെങ്കിലും നടപടികൾ ഉടൻ ചെയ്യുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure to complete your shop registration within the given timeline. Do not delay compliance for your business. Share this important update with friends who are starting a shop.',
 cap_mg='കട തുടങ്ങുമ്പോൾ തന്നെ ആവശ്യമായ ലൈസൻസുകൾ എടുക്കുക. ഈ വിവരം ഒരു പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('lcd094', 'no_staff_shop', 'B', 'hospital', 'ആളുകൾ ആരും ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട്\nവേണോ?', [('A', 'wide', 'ജോസഫേ, കടയിൽ ജീവനക്കാർ ആരും ഇല്ലെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ലക്ഷ്മീ, ജീവനക്കാർ ഇല്ലെങ്കിലും ഈ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'ആരംഭിച്ച് അറുപത് ദിവസത്തിനകം ഇത് ചെയ്യണം.'), ('V', 'wide', 'എല്ലാ വാണിജ്യ സ്ഥാപനങ്ങൾക്കും ഇത് ബാധകമാണ്.')],
 'ജീവനക്കാർ ഇല്ലെങ്കിലും\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['kl'][1], theme='faq',
 cap_ml='കടയിൽ സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. എല്ലാ വാണിജ്യ സ്ഥാപനങ്ങളും ഇത് പാലിക്കേണ്ടതുണ്ട്. ഈ വിവരം ഒരു പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even if there are no employees, shop registration is required for commercial establishments. Share this useful information with a friend starting a shop.',
 cap_mg='ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണം. ഈ വിവരം ഒരു പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('lct095', 'salaried_staff_kl', 'B', 'metro', '3 കാര്യം: പ്രൊഫഷണൽ ടാക്സ്\nകണക്കാക്കുന്നത്', [('A', 'wide', 'കിരണേ, ശമ്പളത്തിൽ നിന്ന് പ്രൊഫഷണൽ ടാക്സ് പിടിക്കാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് തൊഴിലുടമയാണ് ശമ്പളത്തിൽ നിന്ന് തടഞ്ഞുവെക്കുന്നത്.'), ('A', 'A', 'പ്രാദേശിക ഭരണകൂടമാണ് ഈ തുക ശേഖരിക്കുന്നത്.'), ('V', 'wide', 'ഒരു വർഷം നിശ്ചിത പരിധിയിൽ താഴെയായിരിക്കും ഇത്.')],
 'ശമ്പളത്തിലെ പിടുത്തം\nകണക്കുകൾ നോക്കുക', topics.CTAS['kl'][0], theme='tip',
 cap_ml='പ്രൊഫഷണൽ ടാക്സ് സംബന്ധിച്ച പ്രധാന കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക. തൊഴിലുടമയാണ് ഇത് ശമ്പളത്തിൽ നിന്ന് ഈടാക്കുന്നത്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand how professional tax works and how employers deduct it from salaries. Send this helpful tip to a friend.',
 cap_mg='പ്രൊഫഷണൽ ടാക്സ് എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത് എന്ന് മനസ്സിലാക്കുക. ഈ വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
