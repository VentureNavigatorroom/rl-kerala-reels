# deck: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dkd168', 'first_raise_deck', 'A', 'office', 'ആദ്യ നിക്ഷേപത്തിനായി ഡെക്ക്\nതയാറാക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ ഫണ്ടിംഗിന് ഡെക്ക് ഉണ്ടാക്കുന്നു.'), ('V', 'V', 'നേഹ, എത്ര സ്ലൈഡ് വേണം എന്ന് അറിയാമോ?'), ('A', 'A', 'പ്രശ്നം, പരിഹാരം, വിപണി ഉൾപ്പെടെ എട്ട് സ്ലൈഡ്.'), ('V', 'wide', 'വ്യക്തമായ കഥയാണ് നിക്ഷേപകർക്ക് ആവശ്യം.')],
 'കൃത്യമായ സ്ലൈഡുകൾ\nവിജയം ഉറപ്പില്ല', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ആദ്യമായി നിക്ഷേപകരെ കാണുമ്പോൾ ഡെക്ക് എങ്ങനെയരിക്കണം? പ്രധാന വിവരങ്ങൾ പങ്കുവെക്കുന്നു.',
 cap_en='Preparing your first investor pitch deck? Here is how to structure it right.',
 cap_mg='Aadyamayi nshepakare kanumbol deck engane ayirikkanam? Praadhaana vivarangal പങ്കുവെക്കുന്നു.')

duo('dkd172', 'bank_deck', 'B', 'home', 'ബാങ്ക് ലോണിനായി ഇൻവെസ്റ്റർ ഡെക്ക്\nമതിയോ?', [('A', 'wide', 'അരുണേ, ബാങ്കിൽ ലോണിനായി അപേക്ഷ സമർപ്പിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർ ഡെക്ക് കൊടുത്താൽ ബാങ്ക് അംഗീകരിക്കുമോ?'), ('A', 'A', 'ഇല്ല, ബാങ്കിന് തിരിച്ചടവ് ശേഷിയും കണക്കുകളും വേണം.'), ('V', 'wide', 'പ്രൊജക്ട് റിപ്പോർട്ടും സാമ്പത്തിക കണക്കുകളും നൽകുക.')],
 'ബാങ്കിന് ആവശ്യം\nവ്യക്തമായ കണക്കുകൾ', topics.CTAS['deck'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണുകൾക്ക് ഇൻവെസ്റ്റർ ഡെക്ക് പോരെന്ന് അറിയാമോ?',
 cap_en='Why an investor deck is not enough for bank loan applications.',
 cap_mg='Bank loanukalukku investor deck porenu ariyamo?')
