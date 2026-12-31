# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd149', 'investor_asked', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചു. എവിടെ\nതുടങ്ങും?', [('A', 'wide', 'ശ്യാമേ, പെട്ടെന്ന് ചോദിക്കുമ്പോൾ എന്ത് ചെയ്യണം എന്നറിയാം.'), ('V', 'V', 'ആര്യേ, ആദ്യം ആവശ്യമായ ഫയലുകൾ എല്ലാം ഒന്നിച്ച് ചേർക്കണം.'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖകളും ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും വേണം.'), ('V', 'wide', 'കൃത്യമായ ഫോൾഡർ സ്ട്രക്ചർ ഉണ്ടാക്കുക.')],
 'കൃത്യമായ ക്രമം\nആത്മവിശ്വാസം തരും', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ആവശ്യപ്പെട്ടാൽ എന്തൊക്കെയാണ് ആദ്യം ചെയ്യേണ്ടത്? അറിയാൻ DILIGENCE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What should you do first if an investor asks for a data room? Comment DILIGENCE to know.',
 cap_mg='Investor data room ആവശ്യപ്പെട്ടാൽ enthokkeyanu aadyam cheyyേണ്ടത്? Ariyaan DILIGENCE enn comment cheyoo.')
