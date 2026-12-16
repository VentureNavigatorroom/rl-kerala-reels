# deck: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dkd140', 'first_raise_deck', 'B', 'office', 'ഇൻവെസ്റ്റർ ഡെക്കിൽ 40 സ്ലൈഡ് കൊടുത്തു,\nപക്ഷേ ഒരാളും തിരിച്ചു വിളിച്ചില്ല.', [('A', 'wide', 'രാഹുലേ, എന്റെ ഐഡിയ ഒക്കെ ആ സ്ലൈഡുകളിൽ ഉണ്ടായിരുന്നു.'), ('V', 'V', 'നേഹ, എല്ലാ വിശദാംശങ്ങളും വായിച്ചു നോക്കാൻ അവർക്ക് സമയമുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പ്രധാനപ്പെട്ട വിവരങ്ങൾ ചുരുങ്ങിയ സ്ലൈഡുകളിൽ വേണം.'), ('V', 'wide', 'വ്യക്തമായ കഥ പറയുന്ന ചുരുക്കം സ്ലൈഡുകളാണ് ശ്രദ്ധ നേടുന്നത്.')],
 'ചുരുക്കം സ്ലൈഡുകൾ;\nശ്രദ്ധ നേടുന്ന കഥ.', topics.CTAS['deck'][1], theme='crm',
 cap_ml='വളരെ നീളമുള്ള അവതരണങ്ങൾ കാണുമ്പോൾ പലരും മടിക്കാറുണ്ട്. ചുരുങ്ങിയ സ്ലൈഡുകളിൽ കാര്യം വ്യക്തമാക്കുകയാണ് പ്രധാനം.',
 cap_en='Long presentations often lose reader attention. Keeping it concise and clear is essential for early traction.',
 cap_mg='Valiya presentation kandu alukal madikum. Churungi karyam paranjal manasilakum.')

duo('dkd141', 'demo_day', 'B', 'classroom', 'ഡെമോ ഡേയിൽ സംസാരിക്കാൻ\nകിട്ടുന്നത് കുറഞ്ഞ മിനിറ്റുകൾ മാത്രം.', [('A', 'wide', 'ആദർശേ, അപ്പോൾ പിന്നെ വലിയൊരു സ്ലൈഡ് ഡെക്ക് എങ്ങനെ കാട്ടും?'), ('V', 'V', 'നിമ്മീ, അതുകൊണ്ടാണ് കുറഞ്ഞ സ്ലൈഡുകൾ മാത്രം തയ്യാറാക്കേണ്ടത്.'), ('A', 'A', 'വേഗത്തിൽ കാര്യം മനസ്സിലാകുന്ന സ്ലൈഡുകൾ വേണം അവിടെ.'), ('V', 'wide', 'സമയം കുറയുമ്പോൾ കൃത്യമായ വാക്കുകളാണ് ആവശ്യം.')],
 'കുറഞ്ഞ സമയം;\nകൃത്യമായ വിവരങ്ങൾ.', topics.CTAS['deck'][1], theme='faq',
 cap_ml='ചുരുങ്ങിയ സമയത്തിനുള്ളിൽ ആശയം അവതരിപ്പിക്കാൻ പ്രത്യേക സ്ലൈഡുകൾ വേണം.',
 cap_en='Pitching in timed events needs a focused slide deck with minimal pages.',
 cap_mg='Time kuranju samayathu nalla presentation venam.')

duo('dkd142', 'first_raise_deck', 'A', 'home', 'ഡെക്കിലെ നമ്പറുകളും കണക്കുകളും\nതമ്മിൽ വ്യത്യാസം വന്നാൽ?', [('A', 'wide', 'അരുണേ, പ്രൊജക്ഷനിലെ കണക്കുകൾ വേറെയായിരുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർ ഡെക്കിലെ നമ്പറുകൾ വേറെയും.'), ('A', 'A', 'ഇത് ഡാറ്റാ റൂമിലെ രേഖകളുമായി ഒത്തുപോകണം.'), ('V', 'wide', 'വ്യത്യാസങ്ങൾ വന്നാൽ വിശ്വാസ്യത നഷ്ടപ്പെടും.')],
 'ശരിയായ കണക്കുകൾ;\nവിശ്വാസ്യത.', topics.CTAS['deck'][1], theme='new',
 cap_ml='അവതരണത്തിലെയും പ്രൊജക്ഷനിലെയും കണക്കുകൾ ഒരേപോലെ ആയിരിക്കാൻ ശ്രദ്ധിക്കുക.',
 cap_en='Numbers across your deck, financial projections, and data room must always match.',
 cap_mg='Deckile numbersum projectionsum orupole ayirikanam.')

duo('dkd143', 'sales_deck', 'A', 'beach', 'സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ ഈ വിവരങ്ങൾ.', [('A', 'wide', 'നിഖിലേ, ശരിയായ ഡെക്ക് തയ്യാറാക്കാൻ പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ആളുകൾക്ക് മനസ്സിലാകുന്ന രീതിയിൽ എങ്ങനെ ഇത് ഉണ്ടാക്കാം?'), ('A', 'A', 'ആവശ്യക്കാർക്ക് ഇത് വളരെ ഉപകാരപ്പെടും.'), ('V', 'wide', 'ഒപ്പമുള്ള കൂട്ടുകാരന് ഉടൻ ഷെയർ ചെയ്യൂ.')],
 'ശരിയായ ഡെക്ക്;\nകൂട്ടുകാർക്ക് അയക്കൂ.', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ബിസിനസ് അവതരണങ്ങൾ തയ്യാറാക്കാൻ ബുദ്ധിമുട്ടുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this with a friend who is working on their business presentation.',
 cap_mg='Ith oru friendinu share cheythu kodukku.')

