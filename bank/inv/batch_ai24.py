# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('vk007', 'founder_raising', 'A', 'ഇക്വിറ്റി നിക്ഷേപം\nഎടുക്കാമോ?', [('W', 'wide', 'ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ എന്ത് വേണം?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം.'), ('W', 'close', 'മറ്റുള്ളവയ്ക്ക് പറ്റില്ലേ?'), ('K', 'panel:docs', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം സാധ്യമാകൂ.'), ('K', 'panel:bank', 'റിയ തന്റെ ബിസിനസ്സ് മാറ്റി ഫണ്ട് എടുത്തു.'), ('W', 'think:laptop', 'സുഹൃത്തുക്കളിൽ നിന്നും ഇത് വേണോ?'), ('K', 'panel:signature', 'സുഹൃത്തുക്കളിൽ നിന്നാണെങ്കിലും ഷെയറും അഗ്രീമെന്റും വേണം.'), ('K', 'panel:tick', 'ഫയലിംഗുകൾ കൃത്യമായി പാലിക്കുകയും വേണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണം അല്ലേ.'), ('K', 'react:laugh', 'നിയമങ്ങൾ അറിഞ്ഞ് മുന്നോട്ട് പോകൂ.')],
 'നിയമങ്ങൾ പാലിക്കുക\nവിജയം നേടുക', topics.CTAS['inv'][0], example='റിയ', theme='new', opener='rejected',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയൂ. ഫ്രണ്ട്സിൽ നിന്ന് പണം വാങ്ങുമ്പോഴും കൃത്യമായ രേഖകൾ ആവശ്യമാണ്.',
 cap_en='Only a private limited company can take equity investment. Documentation is needed even for funds from friends.',
 cap_mg='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി നിക്ഷേപം')
