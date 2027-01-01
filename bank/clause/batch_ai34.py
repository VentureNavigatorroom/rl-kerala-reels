# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('clt187', 'dev_contract', 'B', 'beach', '3 കാര്യം: സോഫ്റ്റ്വെയർ വർക്ക്\nഡെലിവറി വൈകുന്നു', [('A', 'wide', 'നിഖിലേ, ആപ്പ് പണിഞ്ഞ് കൊടുത്തു, സോഴ്സ് കോഡ് ആരാണ്?'), ('V', 'V', 'ദിവ്യേ, പണം കൊടുത്താൽ കോഡ് കിട്ടുമെന്നാണ് വിചാരം.'), ('A', 'A', 'പൂർണ്ണമായി പണം നൽകുമ്പോൾ കോഡ് കിട്ടണം.'), ('V', 'wide', 'ഇത് കരാറിൽ കൃത്യമായി എഴുതി വെക്കണം.')],
 'സോഴ്സ് കോഡ് ആരുടെ കയ്യിൽ\nഎന്ന് കരാറിൽ വേണം.', topics.CTAS['clause'][0], theme='tip',
 cap_ml='സോഫ്റ്റ്വെയർ നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കയ്യിലായിരിക്കുമെന്ന് കരാറിൽ വ്യക്തമാക്കണം.',
 cap_en='Ensure software source code ownership is clearly stated in the development contract.',
 cap_mg='Software code ownership agreement-il clear aayi parayanam.')
