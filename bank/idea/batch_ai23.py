# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd323', 'side_project', 'A', 'rooftop', 'സൈഡ് പ്രൊജക്റ്റിൽ നിന്ന്\nലഭിക്കുന്നത് എന്ത്?', [('A', 'wide', 'ശ്യാമേ, പകൽ ജോലിക്ക് ശേഷം ചെറിയ രീതിയിൽ ബിസിനസ് തുടങ്ങാമോ?'), ('V', 'V', 'ആര്യേ, ഇങ്ങനെ സൈഡ് പ്രൊജക്റ്റ് ചെയ്യുന്നത് കൊണ്ട് എന്താണ് ഗുണം?'), ('A', 'A', 'റിസ്ക് കുറച്ച് കസ്റ്റമർ ഡിമാൻഡ് നേരിട്ട് മനസ്സിലാക്കാം.'), ('V', 'wide', 'വിജയം ഉറപ്പായാൽ മാത്രം മുഴുവൻ സമയവും ഇതിലേക്ക് ഇറങ്ങുക.')],
 'റിസ്ക് കുറയ്ക്കാം\nസൈഡ് പ്രൊജക്റ്റ് ബെസ്റ്റ്', topics.CTAS['idea'][0], theme='new',
 cap_ml='സൈഡ് പ്രൊജക്റ്റിലൂടെ ബിസിനസ് പരീക്ഷിച്ചു നോക്കാം. റിസ്ക് ഒഴിവാക്കി മുന്നേറാൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Test your business as a side project to reduce risk. Share this with others.',
 cap_mg='Side project aayi business thudanguka. Risk kurachukondu munneruka. Share cheyyuka.')
