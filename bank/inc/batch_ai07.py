# inc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd058', 'incubator_offer', 'A', 'office', 'ഇൻകുബേറ്ററിൽ പോയാൽ\nഉടൻ ഫണ്ട് കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഇൻകുബേറ്ററിൽ കയറിയാൽ ഉടൻ പണം കിട്ടുമെന്ന് പലരും പറയുന്നു.'), ('V', 'V', 'നേഹ, ഇൻകുബേറ്റർ എന്നാൽ വെറും ഫണ്ട് തരുന്ന ഇടമാണോ?'), ('A', 'A', 'അല്ല, അവിടെ വർക്ക് സ്പേസ്, ലാബ്, മെന്റർ കണക്ഷൻ എന്നിവയാണ് പ്രധാനം.'), ('V', 'wide', 'ഫണ്ട് എന്നത് പല സ്കീമുകളുടെ ഭാഗമായി മാത്രം വരുന്നതാണ്.')],
 'ഇൻകുബേറ്റർ എന്നാൽ\nപണമല്ല, വളരാനുള്ള സൗകര്യമാണ്', topics.CTAS['inc'][0], theme='faq',
 cap_ml='ഇൻകുബേറ്ററിൽ ചേരുന്നത് പണത്തിന് വേണ്ടി മാത്രമാകരുത്. അവിടെ ലഭിക്കുന്ന ലാബ് സൗകര്യങ്ങളും ഇൻവെസ്റ്റർ കണക്ഷനുകളും നിങ്ങളുടെ ബിസിനസ് വളർത്താൻ സഹായിക്കും. ഇൻകുബേറ്റർ എങ്ങനെ തിരഞ്ഞെടുക്കണം?',
 cap_en="Joining an incubator isn't just about funding. The lab facilities and investor connects you get there are what truly scale your business. Do you know how to choose the right one?",
 cap_mg='Incubatoril cherunnath panathinu vendi mathram akruth. Avide lab facilities, investor connects ellam kittum. Ningalkk ithine kurichu enthu ariyam?')
