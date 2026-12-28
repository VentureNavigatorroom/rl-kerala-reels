# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd075', 'selling_business', 'B', 'hospital', 'ബിസിനസ് വിൽക്കാൻ ആലോചിക്കുമ്പോൾ\nആദ്യം ചോദിക്കുന്നത്', [('A', 'wide', 'ജോസഫേ, കമ്പനിയോ ഓഹരിയോ വിൽക്കാൻ വെക്കുമ്പോൾ വാങ്ങുന്നയാൾ ചോദിക്കുന്നത്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത്രയും കാലത്തെ കണക്കുകളും നിയമപരമായ രേഖകളും എവിടെ?'), ('A', 'A', 'കോർപ്പറേറ്റ് രേഖകളും പ്രൊജക്ഷനുകളും കൃത്യമായി കാണിക്കണം.'), ('V', 'wide', 'വ്യക്തമായ ഡാറ്റ റൂം ഉണ്ടെങ്കിൽ ബിസിനസ് കൈമാറ്റം നടക്കും.')],
 'കണക്കുകൾ വ്യക്തമാക്കുക\nബിസിനസ് എളുപ്പത്തിൽ വിൽക്കുക', topics.CTAS['dr'][0], theme='new',
 cap_ml='ബിസിനസ് വിൽക്കാൻ തീരുമാനിക്കുമ്പോൾ വാങ്ങുന്നയാൾ എല്ലാ രേഖകളും പരിശോധിക്കും. കൃത്യമായ ഡാറ്റ റൂം ഉണ്ടെങ്കിൽ ഇടപാടുകൾ വേഗത്തിലാക്കാം. ഈ വിവരം കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='When planning to sell a business, buyers will inspect all documents. A clear data room speeds up the deal. Share this with your friends.',
 cap_mg='Business vilkan തീരുമാനikkumbol vangunnayal ella rekakalum paris പരിശോധikkum. Krityamaya data room undenkil edapadukal vegatilakkam. Ee vivaram koottukarkku pankuvekku.')
