# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd193', 'vendor_deal', 'B', 'rooftop', 'വെണ്ടർ കരാർ ഇല്ലാതെ\nസാധനം വാങ്ങാമോ?', [('A', 'wide', 'ശ്യാമേ, ബില്ലും കരാറും ഇല്ലാതെ വെണ്ടറുമായി ഇടപാട് നടത്താറുണ്ടോ?'), ('V', 'V', 'ആര്യേ, വാക്കാലുള്ള ഡീൽ പിന്നീട് പണിയാകുമോ?'), ('A', 'A', 'ഡെലിവറി തീയതിയും ഗുണനിലവാരവും കരാറിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ കരാറാണ് ഏറ്റവും സുരക്ഷിതം.')],
 'വെണ്ടർ കരാർ\nഎഴുതി വെക്കുക', topics.CTAS['contract'][1], theme='new',
 cap_ml='വെണ്ടറുമായുള്ള കരാറിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം എന്ന് അറിയുക.\nവ്യാപാരികൾക്കായി ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Know what to include in your vendor and supplier agreements.\nSend this to a friend starting a shop.',
 cap_mg='Vendor agreementsil enthellam details add cheyyanam.\nOru shop thudangunna friendinu idthu send cheyyu.')
