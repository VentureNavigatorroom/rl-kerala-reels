# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd248', 'new_company_acc', 'A', 'office', 'മുഴുവൻ ഓട്ടവും ഒന്നും ഇല്ല. അപ്പോ\nGST റിട്ടേൺ? 3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ\nപൂട്ടും', [('A', 'wide', 'രാഹുലേ, കമ്പനി തുടങ്ങി, ഓട്ടം ഒന്നും ഇല്ല. GST റിട്ടേൺ വേണ്ടേ?'), ('V', 'V', 'നേഹ, ആവശ്യമാണോ? അത് അറിയില്ല.'), ('A', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. 3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ തുറക്കില്ല.'), ('V', 'wide', 'ഒന്നും ഇല്ലെങ്കിലും റിട്ടേൺ കൊടുക്കണം.')],
 'ഒന്നും ഇല്ലെങ്കിലും\nറിട്ടേൺ കൊടുക്കണം', topics.CTAS['acc'][1], theme='new',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും GST നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. 3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ പൂട്ടും. നിങ്ങളുടെ കമ്പനി ഓട്ടം ഇല്ലെങ്കിലും റിട്ടേൺ കൊടുക്കുന്നുണ്ടോ?',
 cap_en='File GST nil returns even with no sales. Portal blocks after 3 years. Do you file returns even if no sales?',
 cap_mg='File GST nil returns even with no sales. Portal blocks after 3 years. Do you file returns even if no sales?')

duo('acd250', 'nil_filer', 'B', 'metro', 'ഒരു മാസം ഓട്ടമില്ല. അപ്പോ റിട്ടേൺ\nവേണ്ടേ? സെയിൽസ് ഇല്ലെങ്കിലും നിൽ\nറിട്ടേൺ ഫയൽ ചെയ്യണം', [('A', 'wide', 'കിരണേ, ഒരു മാസം ഓട്ടം ഒന്നും ഇല്ല. GST റിട്ടേൺ വേണ്ടേ?'), ('V', 'V', 'അഞ്ജലീ, ആവശ്യമാണോ? എനിക്ക് അറിയില്ല.'), ('A', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. ഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഒന്നും ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൊടുക്കണം.')],
 'ഒന്നും ഇല്ലെങ്കിലും\nനിൽ റിട്ടേൺ കൊടുക്കണം', topics.CTAS['acc'][1], theme='new',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും GST നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. ഇത് നിർബന്ധമാണ്. നിങ്ങളുടെ നിൽ റിട്ടേൺ ഫയൽ ചെയ്തുണ്ടോ?',
 cap_en='File GST nil returns even with no sales. It is mandatory. Have you filed nil returns?',
 cap_mg='File GST nil returns even with no sales. It is mandatory. Have you filed nil returns?')

