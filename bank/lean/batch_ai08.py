# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnt052', 'preorder_test', 'A', 'beach', '3 കാര്യം: ഐഡിയ തുടങ്ങും മുൻപ് ഇത്\nചെയ്യണം.', [('A', 'wide', 'നിഖിലേ, ഏറ്റവും വലിയ റിസ്ക് കണ്ടെത്തുക.'), ('V', 'V', 'ദിവ്യേ, ചെറിയ രീതിയിൽ ടെസ്റ്റ് ചെയ്യുക.'), ('A', 'A', 'യഥാർത്ഥ ഡാറ്റ ശേഖരിക്കുക.'), ('V', 'wide', 'തുടരണോ എന്ന് തീരുമാനിക്കുക.')],
 'ആദ്യം ടെസ്റ്റ്\nപിന്നെ വിജയം', topics.CTAS['lean'][0], theme='tip',
 cap_ml='ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who wants to start a business.',
 cap_mg='Business thudangan aagrahikkunna ningalude kootukaranu ee video ayachu kodukku.')
