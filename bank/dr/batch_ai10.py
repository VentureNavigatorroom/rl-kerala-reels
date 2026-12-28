# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd088', 'messy_docs', 'B', 'gym', 'ഷെയർഹോൾഡർ കരാർ: മെയിലിൽ മൂന്ന് വേർഷൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ഏത് വേർഷൻ ആണ് ഒപ്പിട്ടതെന്ന് ആർക്കും ഓർമ്മയില്ല.'), ('V', 'V', 'റിയാ, ഇത് ഡ്യൂ ഡിജിലൻസ് സമയത്ത് പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'തീർച്ചയായും, ഒപ്പിട്ട കൃത്യമായ രേഖ തന്നെ ഫോൾഡറിൽ വെക്കണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത രേഖകൾ പരിശോധനയെ വൈകിപ്പിക്കും.')],
 'കൃത്യമായ രേഖകൾ\nമാത്രം സൂക്ഷിക്കുക', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഷെയർഹോൾഡർ കരാറിലെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How to avoid confusion in shareholder agreements. Ask your questions below.',
 cap_mg='Shareholder agreementile confusion ozhivakkuka. Questions chodikku.')
