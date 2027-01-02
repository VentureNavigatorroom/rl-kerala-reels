# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd180', 'loan_dd', 'B', 'metro', 'ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്തു\nടാക്സ് ഫോൾഡർ റെഡിയാണോ?', [('A', 'wide', 'കിരണേ, ജിഎസ്ടി റിട്ടേൺ കൃത്യമായി ഫയൽ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, എന്നാൽ ടാക്സ് കംപ്ലയൻസ് രേഖകൾ ഡാറ്റ റൂമിൽ ഉണ്ടോ?'), ('A', 'A', 'പഴയ ജിഎസ്ടി ഫയലിംഗുകൾ ബാങ്ക് പരിശോധിക്കും.'), ('V', 'wide', 'എല്ലാ വർഷത്തെയും രേഖകൾ ഒപ്പമുണ്ടെന്ന് ഉറപ്പാക്കുക.')],
 'ടാക്സ് രേഖകൾ\nഎപ്പോഴും ഒപ്പമുണ്ടാകണം', topics.CTAS['dr'][1], theme='faq',
 cap_ml='ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യുന്നത് മാത്രം പോരാ, അതിന്റെ രേഖകൾ ഡാറ്റ റൂമിൽ സുരക്ഷിതമായി സൂക്ഷിക്കണം.',
 cap_en='Just filing GST returns is not enough; their records must be safely stored in the data room for verification.',
 cap_mg='GST return file cheyyunnathu mathram pora, athinte rekhakal data room-il surakshithamaayi sookshikkanam.')

desk('drk005', 'raising_first', 'A', 'ആദ്യ ഫണ്ടിംഗിന്\nഫയൽ ഫോൾഡർ എങ്ങനെ?', [('W', 'wide', 'ആദ്യ ഫണ്ടിംഗിന് ഇൻവെസ്റ്റർ ചോദിച്ച രേഖകളുടെ ഫോൾഡർ ശരിയാക്കുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അഞ്ജന ചെയ്തതുപോലെ രേഖകൾ കൃത്യമായി വെക്കണം.'), ('W', 'close', 'എല്ലാ രേഖകളും ഒരുമിച്ച് കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('K', 'panel:docs', 'ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റും രേഖകളും ആദ്യം വെക്കുക.'), ('K', 'panel:scale', 'പിന്നെ ക്യാപ് ടേബിളും ഷെയർ റെക്കോർഡുകളും കൃത്യമായി വേണം.'), ('W', 'think:laptop', 'സാമ്പത്തിക കണക്കുകളും പ്രൊജക്ഷനുകളും എവിടെ വെക്കണം?'), ('K', 'panel:bank', 'ബാങ്ക് സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനുകളും അടുത്ത ഫോൾഡറിൽ വെക്കുക.'), ('K', 'panel:certificate', 'ടാക്സ് ഫയലിംഗും കംപ്ലയൻസ് രേഖകളും ഒപ്പം ചേർക്കുക.'), ('W', 'gag:papers', 'ഇത്രയും രേഖകൾ വേഗത്തിൽ കണ്ടെത്താൻ ബുദ്ധിമുട്ടല്ലേ?'), ('K', 'react:laugh', 'രേഖകൾ ക്രമത്തിൽ വെച്ചാൽ ദൈവനാമം എളുപ്പമാകും.')],
 'ക്രമമായ രേഖകൾ\nധൈര്യം തരും', topics.CTAS['dr'][0], example='അഞ്ജന', theme='faq', opener='docs',
 cap_ml='ആദ്യ ഫണ്ടിംഗിനായി ഇൻവെസ്റ്റർ ചോദിക്കുന്ന രേഖകളുടെ ഫോൾഡർ എങ്ങനെ ഒരുക്കണം എന്ന് അഞ്ജനയുടെ ഉദാഹരണത്തിലൂടെ കാണാം. ഇൻകോർപ്പറേഷൻ രേഖകൾ, ക്യാപ് ടേബിൾ, സാമ്പത്തിക കണക്കുകൾ എന്നിവ ക്രമത്തിൽ വെക്കുന്നത് എളുപ്പമാക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ചെയ്യുന്നു?',
 cap_en="How to prepare the document folder an investor asks for in your first funding round, shown through Anjana's example. Keep incorporation papers, the cap table and financial statements in order. How do you organise your own documents?",
 cap_mg='How to prepare the document folder an investor asks for in a first funding round. Keep incorporation papers, the cap table and financial statements in order.')

