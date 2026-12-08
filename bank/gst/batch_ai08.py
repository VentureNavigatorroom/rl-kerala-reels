# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd147', 'trader', 'B', 'office', 'റിട്ടേൺ നൽകിയില്ലേ? ദിവസവും വരും ആ പിഴ', [('A', 'wide', 'രാഹുലേ, ഈ മാസം കച്ചവടമൊന്നും നടന്നിട്ടില്ല. എങ്കിലും റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'നേഹ, തീർച്ചയായും, ഒരു വിൽപ്പനയും ഇല്ലെങ്കിലും GSTR-3B റിട്ടേൺ കൊടുക്കണം.'), ('A', 'A', 'വൈകുന്ന ഓരോ ദിവസത്തിനും പിഴ വരും. 500 രൂപ വരെയായി അത് പരിമിതപ്പെടുത്തിയിട്ടുണ്ട്.'), ('V', 'wide', 'കച്ചവടം ഇല്ലെങ്കിലും കൃത്യസമയത്ത് നീൽ റിട്ടേൺ സമർപ്പിക്കുക.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ ഫയൽ ചെയ്യണം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കച്ചവടം നടക്കാത്ത മാസങ്ങളിലും GST റിട്ടേൺ സമർപ്പിക്കേണ്ടത് നിർബന്ധമാണ്. നീൽ റിട്ടേൺ വൈകിയാൽ ദിവസേന പിഴ ഈടാക്കുന്നതാണ്. നിങ്ങളുടെ റിട്ടേൺ സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='Even if there are no sales in a month, filing GSTR-3B return is mandatory. Delaying nil returns attracts a daily late fee up to a set cap. Do you have questions about GST returns?',
 cap_mg='Kachavadam nadakkatha masangalilum GST return file cheyyunnathu nirbandhamanu. Nil return vaikiyaal per day late fee varum. Ningalude returns doubt comment cheyyoo?')
