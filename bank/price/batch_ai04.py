# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd039', 'service_pricing', 'B', 'library', 'സേവനങ്ങൾക്ക് വിലയിടാൻ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'അനൂപേ, സേവനങ്ങൾക്ക് നിരക്ക് നിശ്ചയിക്കാൻ പലർക്കും ആശയക്കുഴപ്പമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, മണിക്കൂറിന് കണക്കാക്കണോ അതോ പൂർണ്ണമായ ജോലിക്കാണോ?'), ('A', 'A', 'കസ്റ്റമർക്ക് കിട്ടുന്ന മൂല്യം നോക്കിയാണ് വിലയിടേണ്ടത്.'), ('V', 'wide', 'മത്സര വില ഒരു പരിശോധന മാത്രമാണ്, ഉത്തരമല്ല.')],
 'മൂല്യം മനസ്സിലാക്കൂ\nവില നിശ്ചയിക്കൂ', topics.CTAS['price'][1], theme='faq',
 cap_ml='സേവനങ്ങൾക്ക് നിരക്ക് നിശ്ചയിക്കുമ്പോൾ മണിക്കൂർ കൂലി മാത്രമല്ല കസ്റ്റമർക്ക് ലഭിക്കുന്ന മൂല്യം കൂടി നോക്കണം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന ഒരു സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='When pricing services, look at the value delivered to the customer, not just hours. Send this to a friend who runs a business.',
 cap_mg='Sevanangalkku vilayidumbol customer-ku kittunna mulyam nokki cheyyuka. Send this to a friend who needs it.')

duo('pzd042', 'price_raise', 'B', 'classroom', 'വില കൂട്ടാൻ പേടിയാണോ?', [('A', 'wide', 'ആദർശേ, ചെലവുകൾ കൂടിയതുകൊണ്ട് ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടേണ്ടി വരാറുണ്ട്.'), ('V', 'V', 'നിമ്മീ, പെട്ടെന്ന് വില കൂട്ടിയാൽ കസ്റ്റമർമാർ പോകുമോ?'), ('A', 'A', 'കാര്യങ്ങൾ വ്യക്തമാക്കി ഒരു മാസം മുമ്പ് നോട്ടിസ് നൽകുക.'), ('V', 'wide', 'കാരണത്തോടൊപ്പം അറിയിച്ചാൽ കസ്റ്റമർമാർ സഹകരിക്കും.')],
 'കാരണങ്ങൾ പറയൂ\nവില മാറ്റങ്ങൾ വരുത്തൂ', topics.CTAS['price'][1], theme='faq',
 cap_ml='ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടേണ്ടി വരുമ്പോൾ കൃത്യമായ കാരണവും മുൻകൂട്ടിയുള്ള നോട്ടിസും നൽകുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Give proper notice and reasons when raising prices. Send this to a friend who runs a business.',
 cap_mg='Vila kootendi varumbol munkoottiyulla noticeum kaaranavum nalkuka. Send this to a friend who runs a business.')
