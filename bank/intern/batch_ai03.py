# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd035', 'intern_ip', 'B', 'metro', 'ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ കമ്പനിയുടേതാണോ?', [('A', 'wide', 'കിരണേ, വർക്ക് ചെയ്ത പ്രൊജക്റ്റിന്റെ അവകാശം ആരുടെതാണ്?'), ('V', 'V', 'അഞ്ജലീ, അവൻ സ്വന്തം പോർട്ട്ഫോളിയോയിൽ ഇത് ഇടാമോ?'), ('A', 'A', 'ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ഉടമസ്ഥത വ്യക്തമായി പറയണം.'), ('V', 'wide', 'പണിയുടെ അവകാശം സ്ഥാപനത്തിന് തന്നെയായിരിക്കണം.')],
 'ഐപി അവകാശം\nകരാറിൽ വ്യക്തമാക്കാം', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ഇന്റേണുകൾ ചെയ്യുന്ന പ്രൊജക്റ്റുകളുടെയും ഡിസൈനുകളുടെയും ഉടമസ്ഥത ആർക്കാണ്? കരാറിൽ ഇക്കാര്യം വ്യക്തമായി എഴുതേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='Who owns the IP and designs created by interns? Ensure ownership is clearly stated in the agreement.',
 cap_mg='Internukal cheyyunna projectsinte udamstha arkkanu? Kararil ikkaryam vyaktamayi ezhuthuka.')
