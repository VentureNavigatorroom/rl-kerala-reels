# deck: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('dkd134', 'sales_deck', 'A', 'library', 'ക്ലയന്റിന് നൽകേണ്ടത് സെയിൽസ് ഡെക്ക്.', [('A', 'wide', 'അനൂപേ, ക്ലയന്റുകൾക്ക് വേണ്ടത് സെയിൽസ് ഡെക്ക് ആണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അവരുടെ പ്രശ്നവും നിങ്ങളുടെ പരിഹാരവും.'), ('A', 'A', 'പ്രൂഫും പ്രൊസസും കൃത്യമായി കാണിക്കണം.'), ('V', 'wide', 'വ്യക്തതയാണ് ഡെക്കിന്റെ വിജയം.')],
 'പ്രശ്നവും പരിഹാരവും.\nക്ലയന്റ് ഹാപ്പി.', topics.CTAS['deck'][0], theme='crm',
 cap_ml='ക്ലയന്റുകൾക്കായി സെയിൽസ് ഡെക്ക് ഉപയോഗിക്കുക. അവരുടെ പ്രശ്നവും നിങ്ങളുടെ പരിഹാരവും അതിൽ വേണം. കൂടുതൽ അറിയാൻ PITCHDECK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Use a sales deck for clients. Show their problem and your solution clearly. Comment PITCHDECK to learn more.',
 cap_mg='Clientskayi sales deck upayogikkuka. Avarude prashnavum ningalude pariharavum athil venam. Kooduthal ariyan PITCHDECK ennu comment cheyoo.')

duo('dkd136', 'grant_deck', 'B', 'classroom', 'ഗ്രാന്റ് ഡെക്കിൽ പണം എന്തിന് വേണം?', [('A', 'wide', 'ആദർശേ, ഗ്രാന്റ് ഡെക്കിൽ ആശയം വ്യക്തമാകണം.'), ('V', 'V', 'നിമ്മീ, സ്റ്റേജും ടീമും പണം എന്തിന് എന്ന് പറയണം.'), ('A', 'A', 'KSUM പോലുള്ള പ്രോഗ്രാമുകൾ ഇത് നോക്കും.'), ('V', 'wide', 'പണത്തിന്റെ ഉപയോഗം കൃത്യമായി എഴുതുക.')],
 'ആശയവും സ്റ്റേജും.\nപണം എന്തിന് എന്ന് പറയുക.', topics.CTAS['deck'][0], theme='crm',
 cap_ml='ഗ്രാന്റ് ഡെക്കിൽ നിങ്ങളുടെ ആശയം, സ്റ്റേജ്, ടീം, പണം എന്തിന് ഉപയോഗിക്കുന്നു എന്ന് വ്യക്തമാക്കണം. ഗ്രാന്റുകളെക്കുറിച്ച് അറിയാൻ PITCHDECK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='In a grant deck, explain your idea, stage, team, and fund usage clearly. Comment PITCHDECK to learn more about grants.',
 cap_mg='Grant deckil ningalude ashayam, stage, team, panam enthinu upayogikkunnu ennu vyakthamakkanam. Grantukalepparichu ariyan PITCHDECK ennu comment cheyoo.')

duo('dkd137', 'demo_day', 'A', 'metro', 'ഡെമോ ഡേ ഡെക്കിൽ എത്ര സ്ലൈഡ് വേണം?', [('A', 'wide', 'കിരണേ, ഡെമോ ഡേയിൽ സമയം വളരെ കുറവാണ്.'), ('V', 'V', 'അഞ്ജലീ, കുറഞ്ഞ സ്ലൈഡുകളിൽ കാര്യം പറയണം.'), ('A', 'A', 'ടൈംഡ് പിച്ച് ആണ് അവിടെ പ്രധാനം.'), ('V', 'wide', 'ചുരുങ്ങിയ സ്ലൈഡുകൾ വേഗത്തിൽ മനസ്സിലാകും.')],
 'കുറഞ്ഞ സ്ലൈഡ്.\nവേഗത്തിലുള്ള പിച്ച്.', topics.CTAS['deck'][0], theme='faq',
 cap_ml='ഡെമോ ഡേയിൽ കുറഞ്ഞ സ്ലൈഡുകളും ടൈംഡ് പിച്ചും ആണ് വേണ്ടത്. അതിനെക്കുറിച്ച് അറിയാൻ PITCHDECK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A demo day deck needs fewer slides for a timed pitch. Comment PITCHDECK to learn more.',
 cap_mg='Demo dayil kuranja slaidukalum timed pitchum anu vendathu. Athinekkurichu ariyan PITCHDECK ennu comment cheyoo.')

duo('dkd138', 'first_raise_deck', 'B', 'beach', 'ഇൻവെസ്റ്റർ ഡെക്കിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർ ഡെക്കിൽ പ്രധാന സ്ലൈഡുകൾ വേണം.'), ('V', 'V', 'ദിവ്യേ, പ്രശ്നവും പരിഹാരവും വിപണിയും പറയുക.'), ('A', 'A', 'ട്രാക്ഷനും മോഡലും ടീമും കാണിക്കണം.'), ('V', 'wide', 'ആസ്ക് സ്ലൈഡിൽ തുകയും ഉപയോഗവും പറയുക.')],
 'പ്രശ്നം മുതൽ ഫണ്ട് വരെ.\nഎല്ലാം സ്ലൈഡിൽ വേണം.', topics.CTAS['deck'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർ ഡെക്കിൽ പ്രശ്നം, പരിഹാരം, വിപണി, ട്രാക്ഷൻ, ടീം, ഫണ്ടിന്റെ ഉപയോഗം എന്നിവ ഉൾപ്പെടുത്തണം. വിവരങ്ങൾക്ക് PITCHDECK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='An investor deck needs the problem, solution, market, traction, team, and fund use. Comment PITCHDECK for details.',
 cap_mg='Investor deckil prashnam, pariharam, vipani, traction, team, fundinte upayogam enniva ulppaduthanam. Vivarangalkku PITCHDECK ennu comment cheyoo.')

duo('dkt139', 'first_raise_deck', 'A', 'office', '3 കാര്യം: മികച്ച ഡെക്കിന് വേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ഡെക്കിലെ നമ്പറുകൾ പ്രൊജക്ഷനുമായി ഒക്കണം.'), ('V', 'V', 'നേഹ, ഡാറ്റാ റൂമിലെ വിവരങ്ങളും ഒരേപോലെ വേണം.'), ('A', 'A', 'കൂടുതൽ ഊതിപ്പെരുപ്പിച്ച കണക്കുകൾ വേണ്ട.'), ('V', 'wide', 'വ്യക്തതയും സത്യസന്ധതയുമാണ് പ്രധാനം.')],
 'കണക്കുകൾ ഒക്കണം.\nവിശ്വാസ്യതയാണ് പ്രധാനം.', topics.CTAS['deck'][0], theme='tip',
 cap_ml='ഡെക്കിലെ നമ്പറുകൾ പ്രൊജക്ഷനും ഡാറ്റാ റൂമുമായി ഒത്തുപോകണം. സത്യസന്ധതയാണ് ഇൻവെസ്റ്റർമാരുടെ വിശ്വാസം നേടുന്നത്. അറിയാൻ PITCHDECK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Deck numbers must match your projections and data room. Honesty builds investor trust. Comment PITCHDECK to know more.',
 cap_mg='Deckile numbarukal projectionum data roomumayi othupokanam. Sathyasandhathayanu investormarude viswasam nedunathu. Ariyan PITCHDECK ennu comment cheyoo.')
